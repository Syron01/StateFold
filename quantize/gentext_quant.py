"""
GenText Mixed-Precision Sensitivity-Aware Quantizer (STRICTLY NO FP4).
- High-sensitivity tensors (embeddings, lm_head, norms, q/k/v/o attention projections):
  kept in symmetric per-channel INT8 (8-bit) or FP16 (norms/biases).
- FFN MLP tensors (gate_proj, up_proj, down_proj):
  quantized to packed 6-bit (INT6, group_size=64, 4 values packed into 3 bytes)
  so there is ZERO 4-bit / FP4 quantization while landing right in the 500-900 MB mobile budget.
Also includes fast vectorized dequantization + a drop-in runtime loader for evaluation & benchmarking.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from safetensors.torch import save_file, load_file
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer


def pack_int6_signed(q: torch.Tensor) -> torch.Tensor:
    """
    Pack signed INT6 values in [-32, 31] into uint8 bytes (4 values -> 3 bytes).
    q shape: [rows, cols] where cols % 4 == 0 (padded if needed).
    """
    u = (q + 32).to(torch.uint8).reshape(-1, 4)  # values in [0, 63]
    b0 = (u[:, 0] & 0x3F) | ((u[:, 1] & 0x03) << 6)
    b1 = ((u[:, 1] >> 2) & 0x0F) | ((u[:, 2] & 0x0F) << 4)
    b2 = ((u[:, 2] >> 4) & 0x03) | ((u[:, 3] & 0x3F) << 2)
    return torch.stack([b0, b1, b2], dim=-1).reshape(-1).contiguous()


def unpack_int6_signed(packed: torch.Tensor, numel: int) -> torch.Tensor:
    triplets = packed.reshape(-1, 3).to(torch.int16)
    u0 = triplets[:, 0] & 0x3F
    u1 = ((triplets[:, 0] >> 6) & 0x03) | ((triplets[:, 1] & 0x0F) << 2)
    u2 = ((triplets[:, 1] >> 4) & 0x0F) | ((triplets[:, 2] & 0x03) << 4)
    u3 = (triplets[:, 2] >> 2) & 0x3F
    flat = torch.stack([u0, u1, u2, u3], dim=-1).reshape(-1)[:numel]
    return (flat - 32).to(torch.int8)


def quantize_int6_per_group(w: torch.Tensor, group_size: int = 64):
    """Symmetric per-group INT6 quantization (range [-31, 31]) with zero FP4."""
    orig_shape = w.shape
    wf = w.float().reshape(orig_shape[0], -1)
    cols = wf.shape[1]
    pad_cols = (group_size - (cols % group_size)) % group_size
    if pad_cols:
        wf = torch.nn.functional.pad(wf, (0, pad_cols))
    # Also ensure total elements divisible by 4 for 6-bit packing
    padded_cols = wf.shape[1]
    groups = wf.reshape(orig_shape[0], padded_cols // group_size, group_size)
    max_abs = groups.abs().amax(dim=-1, keepdim=True).clamp(min=1e-8)
    scales = (max_abs / 31.0).squeeze(-1).to(torch.float16)  # [rows, num_groups]
    q = torch.round(groups / scales.unsqueeze(-1).float()).clamp(-31, 31).to(torch.int8)
    q_flat = q.reshape(-1)
    pad4 = (4 - (q_flat.numel() % 4)) % 4
    if pad4:
        q_flat = torch.nn.functional.pad(q_flat, (0, pad4))
    packed = pack_int6_signed(q_flat)
    return packed, scales, list(orig_shape), padded_cols


def dequantize_int6_per_group(
    packed: torch.Tensor, scales: torch.Tensor, orig_shape: list[int], padded_cols: int, group_size: int = 64
) -> torch.Tensor:
    rows = orig_shape[0]
    q = unpack_int6_signed(packed, rows * padded_cols).reshape(rows, padded_cols // group_size, group_size)
    w = q.float() * scales.unsqueeze(-1).float()
    return w.reshape(rows, padded_cols)[:, : orig_shape[1]].reshape(orig_shape).to(torch.bfloat16)


def quantize_int8_per_row(w: torch.Tensor):
    wf = w.float()
    max_abs = wf.abs().amax(dim=-1, keepdim=True).clamp(min=1e-8)
    scales = (max_abs / 127.0).squeeze(-1).to(torch.float16)
    q = torch.round(wf / scales.unsqueeze(-1).float()).clamp(-127, 127).to(torch.int8)
    return q, scales


def dequantize_int8_per_row(q: torch.Tensor, scales: torch.Tensor) -> torch.Tensor:
    return (q.float() * scales.unsqueeze(-1).float()).to(torch.bfloat16)


def is_ffn_linear(name: str) -> bool:
    return any(k in name for k in ("gate_proj.weight", "up_proj.weight", "down_proj.weight"))


def is_attn_or_embed_linear(name: str, tensor: torch.Tensor) -> bool:
    if tensor.ndim != 2:
        return False
    return any(
        k in name
        for k in ("q_proj.weight", "k_proj.weight", "v_proj.weight", "o_proj.weight", "embed_tokens.weight", "lm_head.weight")
    )


def quantize_model(src_dir: Path, dst_dir: Path, group_size: int = 64, metrics_file: Path = Path("reports/quant_metrics.json")):
    t0 = time.time()
    dst_dir.mkdir(parents=True, exist_ok=True)
    config = AutoConfig.from_pretrained(src_dir)
    tokenizer = AutoTokenizer.from_pretrained(src_dir)
    model = AutoModelForCausalLM.from_pretrained(src_dir, dtype=torch.bfloat16, device_map="cpu")

    state = model.state_dict()
    out_tensors = {}
    manifest = {"quant_scheme": "mixed_int8_int6_no_fp4", "group_size": group_size, "tensors": {}}
    counts = {"int6": 0, "int8": 0, "fp16": 0}
    sqnr_list = []

    for name, param in state.items():
        if is_ffn_linear(name):
            packed, scales, orig_shape, padded_cols = quantize_int6_per_group(param, group_size)
            recon = dequantize_int6_per_group(packed, scales, orig_shape, padded_cols, group_size)
            sig = param.float().pow(2).mean().item()
            err = (param.float() - recon.float()).pow(2).mean().clamp(min=1e-12).item()
            sqnr_list.append(10.0 * np.log10(max(sig, 1e-12) / err))
            out_tensors[f"{name}__q6"] = packed
            out_tensors[f"{name}__s6"] = scales
            manifest["tensors"][name] = {"mode": "int6", "shape": orig_shape, "padded_cols": padded_cols}
            counts["int6"] += 1
        elif is_attn_or_embed_linear(name, param):
            q, scales = quantize_int8_per_row(param)
            recon = dequantize_int8_per_row(q, scales)
            sig = param.float().pow(2).mean().item()
            err = (param.float() - recon.float()).pow(2).mean().clamp(min=1e-12).item()
            sqnr_list.append(10.0 * np.log10(max(sig, 1e-12) / err))
            out_tensors[f"{name}__q8"] = q
            out_tensors[f"{name}__s8"] = scales
            manifest["tensors"][name] = {"mode": "int8", "shape": list(param.shape)}
            counts["int8"] += 1
        else:
            out_tensors[name] = param.to(torch.float16)
            manifest["tensors"][name] = {"mode": "fp16", "shape": list(param.shape)}
            counts["fp16"] += 1

    save_file(out_tensors, str(dst_dir / "gentext_quant.safetensors"))
    config.save_pretrained(dst_dir)
    tokenizer.save_pretrained(dst_dir)
    (dst_dir / "quant_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    total_bytes = sum(f.stat().st_size for f in dst_dir.rglob("*") if f.is_file())
    weights_bytes = (dst_dir / "gentext_quant.safetensors").stat().st_size
    summary = {
        "scheme": "GenText Mixed INT8 (Attn/Embed) + INT6 (FFN) [ZERO FP4]",
        "counts": counts,
        "mean_sqnr_db": round(float(np.mean(sqnr_list)), 2),
        "min_sqnr_db": round(float(np.min(sqnr_list)), 2),
        "weights_mb": round(weights_bytes / (1024 * 1024), 2),
        "total_artifact_mb": round(total_bytes / (1024 * 1024), 2),
        "elapsed_sec": round(time.time() - t0, 2),
    }
    metrics_file.parent.mkdir(parents=True, exist_ok=True)
    metrics_file.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


class QuantizedLinear(nn.Module):
    """Stores INT8 or packed INT6 weights compactly in memory and dequantizes on-the-fly during forward."""

    def __init__(self, mode: str, weight_q: torch.Tensor, scales: torch.Tensor, orig_shape: list[int], padded_cols: int = 0, group_size: int = 64, bias: torch.Tensor | None = None):
        super().__init__()
        self.mode = mode
        self.orig_shape = orig_shape
        self.padded_cols = padded_cols
        self.group_size = group_size
        self.register_buffer("weight_q", weight_q)
        self.register_buffer("scales", scales)
        if bias is not None:
            self.register_buffer("bias", bias)
        else:
            self.bias = None

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.mode == "int6":
            w = dequantize_int6_per_group(
                self.weight_q, self.scales, self.orig_shape, self.padded_cols, self.group_size
            )
        else:
            w = dequantize_int8_per_row(self.weight_q, self.scales)
        return nn.functional.linear(x, w.to(x.dtype), self.bias.to(x.dtype) if self.bias is not None else None)


def load_quantized_model(quant_dir: Path, device: str = "cuda"):
    """Load GenText mixed INT8/INT6 quantized model with low RAM/VRAM footprint."""
    config = AutoConfig.from_pretrained(quant_dir)
    tokenizer = AutoTokenizer.from_pretrained(quant_dir)
    manifest = json.loads((quant_dir / "quant_manifest.json").read_text(encoding="utf-8"))
    raw = load_file(str(quant_dir / "gentext_quant.safetensors"), device="cpu")
    group_size = manifest["group_size"]

    model = AutoModelForCausalLM.from_config(config, dtype=torch.bfloat16)

    # Restore non-quantized params + dequantize embed/lm_head only as needed, keep linear layers packed
    state_meta = {}
    for name, meta in manifest["tensors"].items():
        if meta["mode"] == "fp16":
            state_meta[name] = raw[name].to(torch.bfloat16)
        elif name in ("model.embed_tokens.weight", "lm_head.weight"):
            # Keep embeddings dequantized or handle tied weights cleanly
            state_meta[name] = dequantize_int8_per_row(raw[f"{name}__q8"], raw[f"{name}__s8"])

    # Assign buffers/parameters that are materialized
    for name, tensor in state_meta.items():
        parts = name.split(".")
        mod = model
        for p in parts[:-1]:
            mod = getattr(mod, p)
        setattr(mod, parts[-1], nn.Parameter(tensor, requires_grad=False))

    # Replace linear projections with compact QuantizedLinear modules
    for name, meta in manifest["tensors"].items():
        if not name.endswith(".weight"):
            continue
        if name in ("model.embed_tokens.weight", "lm_head.weight"):
            continue
        if meta["mode"] in ("int6", "int8"):
            mod_path = name[:-len(".weight")].split(".")
            parent = model
            for p in mod_path[:-1]:
                parent = getattr(parent, p)
            old_mod = getattr(parent, mod_path[-1])
            bias = getattr(old_mod, "bias", None)
            if bias is not None and bias.is_meta:
                bias = None
            if meta["mode"] == "int6":
                q_mod = QuantizedLinear(
                    "int6", raw[f"{name}__q6"], raw[f"{name}__s6"], meta["shape"], meta["padded_cols"], group_size, bias
                )
            else:
                q_mod = QuantizedLinear(
                    "int8", raw[f"{name}__q8"], raw[f"{name}__s8"], meta["shape"], 0, group_size, bias
                )
            setattr(parent, mod_path[-1], q_mod)

    # Handle tied lm_head if omitted in manifest
    if getattr(config, "tie_word_embeddings", False) and "lm_head.weight" not in state_meta:
        model.lm_head.weight = model.model.embed_tokens.weight

    model = model.to(device)
    model.eval()
    return model, tokenizer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", default="models/gentext-v1-fp16")
    parser.add_argument("--dst", default="models/gentext-v1-q6")
    parser.add_argument("--group-size", type=int, default=64)
    parser.add_argument("--metrics-file", default="reports/quant_metrics.json")
    args = parser.parse_args()
    quantize_model(Path(args.src), Path(args.dst), args.group_size, Path(args.metrics_file))


if __name__ == "__main__":
    main()
