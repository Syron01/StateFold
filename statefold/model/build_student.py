"""
Phase 3: Gemma-4 E4B (42L, 2560H, 262K vocab) -> StateFold Nano (~270M, 12L, 1280H, 16K vocab).
Preserves Gemma4ForCausalLM architecture for native llama.cpp GGUF conversion.
"""
import argparse
import glob
import json
import sys
from pathlib import Path

import torch
from safetensors import safe_open
from safetensors.torch import save_file

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    BASE_MODEL_DIR as TEACHER_BASE_DIR,
    PRUNE_HIDDEN_SIZE,
    PRUNE_INTERMEDIATE_SIZE,
    PRUNE_NUM_HEADS,
    PRUNE_NUM_KV_HEADS,
    PRUNE_PLE_SIZE,
    PRUNE_TARGET_LAYERS,
    STUDENT_RAW_DIR as STUDENT_INIT_DIR,
    TOKENIZER_16K_DIR as TOKENIZER_DIR,
    VOCAB_TARGET,
)

# 12 layers selected across 42L preserving early/mid/late + sliding/full cadence
# In E4B (42L), every 6th layer (5, 11, 17, 23, 29, 35, 41) is full_attention.
DEFAULT_KEPT_LAYERS = [0, 3, 5, 8, 11, 14, 17, 21, 23, 29, 35, 41]


def _load_all_tensors_index(src_dir: Path) -> dict[str, Path]:
    key_to_file: dict[str, Path] = {}
    for sf in sorted(glob.glob(str(src_dir / "*.safetensors"))):
        p = Path(sf)
        with safe_open(str(p), framework="pt", device="cpu") as f:
            for k in f.keys():
                key_to_file[k] = p
    return key_to_file


def _get_tensor(key: str, key_to_file: dict[str, Path], cache: dict[Path, object]) -> torch.Tensor:
    p = key_to_file[key]
    if p not in cache:
        cache[p] = safe_open(str(p), framework="pt", device="cpu")
    return cache[p].get_tensor(key)


def build_student_model(
    src_dir: Path = TEACHER_BASE_DIR,
    tok_dir: Path = TOKENIZER_DIR,
    out_dir: Path = STUDENT_INIT_DIR,
    kept_layers: list[int] = DEFAULT_KEPT_LAYERS,
) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(kept_layers) == PRUNE_TARGET_LAYERS

    src_cfg = json.loads((src_dir / "config.json").read_text(encoding="utf-8"))
    tok_map = json.loads((tok_dir / "token_id_map.json").read_text(encoding="utf-8"))
    new_to_old = torch.tensor(tok_map["new_to_old_id"], dtype=torch.long)
    vocab_size = len(new_to_old)
    assert vocab_size == VOCAB_TARGET

    H_new = PRUNE_HIDDEN_SIZE          # 1280
    FFN_new = PRUNE_INTERMEDIATE_SIZE  # 3584
    NH_new = PRUNE_NUM_HEADS           # 4
    NKV_new = PRUNE_NUM_KV_HEADS       # 2
    PLE_new = PRUNE_PLE_SIZE           # 128

    L_old = src_cfg["num_hidden_layers"]       # 42
    PLE_old = src_cfg["hidden_size_per_layer_input"]  # 256
    src_layer_types = src_cfg["layer_types"]
    new_layer_types = [src_layer_types[i] for i in kept_layers]

    key_to_file = _load_all_tensors_index(src_dir)
    sf_cache: dict[Path, object] = {}
    out_tensors: dict[str, torch.Tensor] = {}

    # 1. Global embeddings & norms
    emb = _get_tensor("model.embed_tokens.weight", key_to_file, sf_cache)
    out_tensors["model.embed_tokens.weight"] = emb[new_to_old, :H_new].contiguous()

    emb_ple = _get_tensor("model.embed_tokens_per_layer.weight", key_to_file, sf_cache)
    # (vocab_old, L_old * PLE_old) -> select vocab -> (vocab_new, L_old, PLE_old)
    emb_ple_sub = emb_ple[new_to_old].view(vocab_size, L_old, PLE_old)
    out_tensors["model.embed_tokens_per_layer.weight"] = (
        emb_ple_sub[:, kept_layers, :PLE_new].reshape(vocab_size, len(kept_layers) * PLE_new).contiguous()
    )

    pl_proj = _get_tensor("model.per_layer_model_projection.weight", key_to_file, sf_cache)
    out_tensors["model.per_layer_model_projection.weight"] = (
        pl_proj.view(L_old, PLE_old, -1)[kept_layers, :PLE_new, :H_new]
        .reshape(len(kept_layers) * PLE_new, H_new)
        .contiguous()
    )

    out_tensors["model.per_layer_projection_norm.weight"] = (
        _get_tensor("model.per_layer_projection_norm.weight", key_to_file, sf_cache)[:PLE_new].contiguous()
    )
    out_tensors["model.norm.weight"] = (
        _get_tensor("model.norm.weight", key_to_file, sf_cache)[:H_new].contiguous()
    )

    # 2. Layer-by-layer width & depth slicing
    for new_idx, old_idx in enumerate(kept_layers):
        ltype = src_layer_types[old_idx]
        hdim = src_cfg["global_head_dim"] if ltype == "full_attention" else src_cfg["head_dim"]
        q_out = NH_new * hdim
        kv_out = NKV_new * hdim

        # KV donor if old_idx was KV-shared (>=24 in E4B)
        kv_donor = old_idx
        if f"model.layers.{old_idx}.self_attn.k_proj.weight" not in key_to_file:
            kv_donor = 23 if ltype == "full_attention" else 22

        def g(suffix: str, layer: int = old_idx) -> torch.Tensor:
            return _get_tensor(f"model.layers.{layer}.{suffix}", key_to_file, sf_cache)

        p_new = f"model.layers.{new_idx}"
        for norm_name in (
            "input_layernorm.weight",
            "post_attention_layernorm.weight",
            "pre_feedforward_layernorm.weight",
            "post_feedforward_layernorm.weight",
            "post_per_layer_input_norm.weight",
        ):
            out_tensors[f"{p_new}.{norm_name}"] = g(norm_name)[:H_new].contiguous()

        out_tensors[f"{p_new}.layer_scalar"] = g("layer_scalar").contiguous()
        out_tensors[f"{p_new}.per_layer_input_gate.weight"] = g("per_layer_input_gate.weight")[:PLE_new, :H_new].contiguous()
        out_tensors[f"{p_new}.per_layer_projection.weight"] = g("per_layer_projection.weight")[:H_new, :PLE_new].contiguous()

        out_tensors[f"{p_new}.self_attn.q_proj.weight"] = g("self_attn.q_proj.weight")[:q_out, :H_new].contiguous()
        out_tensors[f"{p_new}.self_attn.o_proj.weight"] = g("self_attn.o_proj.weight")[:H_new, :q_out].contiguous()
        out_tensors[f"{p_new}.self_attn.q_norm.weight"] = g("self_attn.q_norm.weight")[:hdim].contiguous()

        out_tensors[f"{p_new}.self_attn.k_proj.weight"] = g("self_attn.k_proj.weight", kv_donor)[:kv_out, :H_new].contiguous().clone()
        out_tensors[f"{p_new}.self_attn.v_proj.weight"] = g("self_attn.v_proj.weight", kv_donor)[:kv_out, :H_new].contiguous().clone()
        out_tensors[f"{p_new}.self_attn.k_norm.weight"] = g("self_attn.k_norm.weight", kv_donor)[:hdim].contiguous().clone()

        out_tensors[f"{p_new}.mlp.gate_proj.weight"] = g("mlp.gate_proj.weight")[:FFN_new, :H_new].contiguous()
        out_tensors[f"{p_new}.mlp.up_proj.weight"] = g("mlp.up_proj.weight")[:FFN_new, :H_new].contiguous()
        out_tensors[f"{p_new}.mlp.down_proj.weight"] = g("mlp.down_proj.weight")[:H_new, :FFN_new].contiguous()

    save_file(out_tensors, str(out_dir / "model.safetensors"))

    # 3. Update config.json
    new_cfg = dict(src_cfg)
    new_cfg.update({
        "hidden_size": H_new,
        "intermediate_size": FFN_new,
        "num_hidden_layers": len(kept_layers),
        "num_attention_heads": NH_new,
        "num_key_value_heads": NKV_new,
        "num_kv_shared_layers": 0,
        "hidden_size_per_layer_input": PLE_new,
        "vocab_size": vocab_size,
        "vocab_size_per_layer_input": vocab_size,
        "layer_types": new_layer_types,
    })
    (out_dir / "config.json").write_text(json.dumps(new_cfg, indent=2), encoding="utf-8")

    # Copy generation_config & tokenizer files
    gen_cfg = src_dir / "generation_config.json"
    if gen_cfg.exists():
        (out_dir / "generation_config.json").write_text(gen_cfg.read_text(encoding="utf-8"), encoding="utf-8")
    for fname in ("tokenizer.json", "tokenizer_config.json", "chat_template.jinja"):
        tf = tok_dir / fname
        if tf.exists():
            (out_dir / fname).write_text(tf.read_text(encoding="utf-8"), encoding="utf-8")

    total_params = sum(t.numel() for t in out_tensors.values())
    stats = {
        "out_dir": str(out_dir),
        "num_tensors": len(out_tensors),
        "total_params": total_params,
        "total_params_M": round(total_params / 1e6, 2),
        "kept_layers": kept_layers,
        "layer_types": new_layer_types,
    }
    print(json.dumps(stats, indent=2))
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default=str(STUDENT_INIT_DIR))
    args = parser.parse_args()
    build_student_model(out_dir=Path(args.out_dir))
