"""Reconstruct a text-only BF16 Gemma4ForCausalLM HuggingFace directory from a GGUF file."""
import argparse
import gc
import json
import shutil
import sys
from pathlib import Path

import torch
from safetensors.torch import save_file
from transformers import AutoConfig, Gemma4ForCausalLM

GGUF_PY = Path(__file__).resolve().parents[1] / "chat_app" / "runtime" / "llama_src" / "gguf-py"
sys.path.insert(0, str(GGUF_PY))
import gguf  # noqa: E402


STATIC_MAP = {
    "token_embd.weight": "model.embed_tokens.weight",
    "output_norm.weight": "model.norm.weight",
    "per_layer_token_embd.weight": "model.embed_tokens_per_layer.weight",
    "per_layer_model_proj.weight": "model.per_layer_model_projection.weight",
    "per_layer_proj_norm.weight": "model.per_layer_projection_norm.weight",
}

BLK_MAP = {
    "attn_q.weight": "self_attn.q_proj.weight",
    "attn_k.weight": "self_attn.k_proj.weight",
    "attn_v.weight": "self_attn.v_proj.weight",
    "attn_output.weight": "self_attn.o_proj.weight",
    "attn_q_norm.weight": "self_attn.q_norm.weight",
    "attn_k_norm.weight": "self_attn.k_norm.weight",
    "ffn_gate.weight": "mlp.gate_proj.weight",
    "ffn_up.weight": "mlp.up_proj.weight",
    "ffn_down.weight": "mlp.down_proj.weight",
    "attn_norm.weight": "input_layernorm.weight",
    "post_attention_norm.weight": "post_attention_layernorm.weight",
    "ffn_norm.weight": "pre_feedforward_layernorm.weight",
    "post_ffw_norm.weight": "post_feedforward_layernorm.weight",
    "inp_gate.weight": "per_layer_input_gate.weight",
    "proj.weight": "per_layer_projection.weight",
    "post_norm.weight": "post_per_layer_input_norm.weight",
    "layer_output_scale.weight": "layer_scalar",
}


def map_gguf_to_hf(name: str) -> str | None:
    if name in STATIC_MAP:
        return STATIC_MAP[name]
    if name.startswith("blk."):
        parts = name.split(".", 2)
        if len(parts) == 3 and parts[2] in BLK_MAP:
            return f"model.layers.{parts[1]}.{BLK_MAP[parts[2]]}"
    return None


def dequant_to_bf16(tensor) -> torch.Tensor:
    """Dequantize GGUF tensor directly to bfloat16 in row chunks to keep RAM tiny."""
    data = tensor.data
    ttype = tensor.tensor_type
    # For large 2D quantized tables (e.g., 262144 x 10752), dequantize in row slices
    if data.ndim == 2 and data.shape[0] > 16384 and ttype not in (
        gguf.GGMLQuantizationType.F32,
        gguf.GGMLQuantizationType.F16,
        gguf.GGMLQuantizationType.BF16,
    ):
        n_rows = data.shape[0]
        # Probe 1 row to get exact dequantized column width
        probe = gguf.dequantize(data[:1], ttype)
        n_cols = probe.shape[1]
        out = torch.empty((n_rows, n_cols), dtype=torch.bfloat16)
        chunk = 8192
        for s in range(0, n_rows, chunk):
            e = min(s + chunk, n_rows)
            arr = gguf.dequantize(data[s:e], ttype)
            out[s:e] = torch.from_numpy(arr.copy()).to(torch.bfloat16)
        return out
    arr = gguf.dequantize(data, ttype)
    return torch.from_numpy(arr.copy()).to(torch.bfloat16).contiguous()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gguf-path", default="chat_app/runtime/models/gemma-4-E4B-it-Q6_K.gguf")
    parser.add_argument("--hf-meta-dir", required=True)
    parser.add_argument("--out-dir", default="models/gemma4-e4b-bf16")
    parser.add_argument("--max-shard-bytes", type=int, default=3_200_000_000)
    args = parser.parse_args()

    hf_meta = Path(args.hf_meta_dir)
    out_dir = Path(args.out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for fname in ("tokenizer.json", "tokenizer_config.json", "generation_config.json", "chat_template.jinja"):
        src = hf_meta / fname
        if src.exists():
            shutil.copy2(src, out_dir / fname)

    full_cfg = json.loads((hf_meta / "config.json").read_text(encoding="utf-8"))
    text_cfg = dict(full_cfg["text_config"])
    text_cfg["architectures"] = ["Gemma4ForCausalLM"]
    text_cfg["dtype"] = "bfloat16"
    (out_dir / "config.json").write_text(json.dumps(text_cfg, indent=2), encoding="utf-8")

    cfg = AutoConfig.from_pretrained(str(out_dir))
    with torch.device("meta"):
        meta_model = Gemma4ForCausalLM(cfg)
    expected = {k: tuple(v.shape) for k, v in meta_model.state_dict().items()}
    del meta_model

    reader = gguf.GGUFReader(args.gguf_path, "r")
    cur_shard: dict[str, torch.Tensor] = {}
    cur_bytes = 0
    seen_keys = set()
    saved_shards: list[tuple[Path, list[str], int]] = []

    def flush_shard():
        nonlocal cur_shard, cur_bytes
        if not cur_shard:
            return
        idx = len(saved_shards) + 1
        tmp_path = out_dir / f"_part_{idx:05d}.safetensors"
        save_file(cur_shard, str(tmp_path), metadata={"format": "pt"})
        keys = list(cur_shard.keys())
        saved_shards.append((tmp_path, keys, cur_bytes))
        print(f"Flushed shard {idx} ({len(keys)} tensors, {cur_bytes / 1e9:.2f} GB)", flush=True)
        cur_shard.clear()
        cur_bytes = 0
        gc.collect()

    for t in reader.tensors:
        hf_key = map_gguf_to_hf(t.name)
        if not hf_key or hf_key not in expected:
            continue
        ten = dequant_to_bf16(t)
        if tuple(ten.shape) != expected[hf_key]:
            raise RuntimeError(f"Shape mismatch for {hf_key}: got {tuple(ten.shape)} vs {expected[hf_key]}")
        nbytes = ten.numel() * ten.element_size()
        if cur_shard and cur_bytes + nbytes > args.max_shard_bytes:
            flush_shard()
        cur_shard[hf_key] = ten
        cur_bytes += nbytes
        seen_keys.add(hf_key)
        if cur_bytes >= args.max_shard_bytes:
            flush_shard()

    flush_shard()

    missing = set(expected.keys()) - seen_keys
    if missing - {"lm_head.weight"}:
        raise RuntimeError(f"Missing keys: {sorted(missing)}")

    total_shards = len(saved_shards)
    weight_map = {}
    total_size = 0
    for idx, (tmp_path, keys, sbytes) in enumerate(saved_shards, start=1):
        fname = f"model-{idx:05d}-of-{total_shards:05d}.safetensors"
        tmp_path.rename(out_dir / fname)
        for k in keys:
            weight_map[k] = fname
        total_size += sbytes

    index = {"metadata": {"total_size": total_size}, "weight_map": weight_map}
    (out_dir / "model.safetensors.index.json").write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"Reconstructed {len(weight_map)} tensors ({total_size / 1e9:.2f} GB) in {out_dir}")


if __name__ == "__main__":
    main()
