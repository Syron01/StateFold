"""
Phase 6: Convert StateFold GRPO BF16 model -> F16 GGUF -> Q8_0 & Q5_K_M GGUF (Zero FP4).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    CONVERT_HF_TO_GGUF,
    LLAMA_QUANTIZE,
    STUDENT_F16_GGUF,
    STUDENT_GRPO_DIR,
    STUDENT_Q5_GGUF,
    STUDENT_Q8_GGUF,
)


def _run(cmd: list[str], label: str, cwd: str | None = None):
    print(f"[QUANT] {label}: {' '.join(cmd)}", flush=True)
    res = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if res.returncode != 0:
        print(res.stdout[-2000:], flush=True)
        print(res.stderr[-2000:], flush=True)
        raise RuntimeError(f"{label} failed with exit code {res.returncode}")
    print(f"[OK] {label}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--hf-dir", default=str(STUDENT_GRPO_DIR))
    parser.add_argument("--f16-out", default=str(STUDENT_F16_GGUF))
    parser.add_argument("--q8-out", default=str(STUDENT_Q8_GGUF))
    parser.add_argument("--q5-out", default=str(STUDENT_Q5_GGUF))
    args = parser.parse_args()

    hf_dir = Path(args.hf_dir)
    f16_out = Path(args.f16_out)
    q8_out = Path(args.q8_out)
    q5_out = Path(args.q5_out)
    f16_out.parent.mkdir(parents=True, exist_ok=True)
    q8_out.parent.mkdir(parents=True, exist_ok=True)

    llama_src_dir = CONVERT_HF_TO_GGUF.parent / "llama_src"
    convert_script = llama_src_dir / "convert_hf_to_gguf.py"
    if not convert_script.exists():
        convert_script = CONVERT_HF_TO_GGUF
        llama_src_dir = CONVERT_HF_TO_GGUF.parent
    _run(
        [sys.executable, str(convert_script.resolve()), str(hf_dir.resolve()), "--outfile", str(f16_out.resolve()), "--outtype", "f16"],
        "HF->F16 GGUF",
        cwd=str(llama_src_dir),
    )
    _run([str(LLAMA_QUANTIZE), str(f16_out), str(q8_out), "Q8_0"], "F16->Q8_0")
    _run([str(LLAMA_QUANTIZE), str(f16_out), str(q5_out), "Q5_K_M"], "F16->Q5_K_M")

    report = {
        "f16_mb": round(f16_out.stat().st_size / (1024 * 1024), 2),
        "q8_0_mb": round(q8_out.stat().st_size / (1024 * 1024), 2),
        "q5_k_m_mb": round(q5_out.stat().st_size / (1024 * 1024), 2),
    }
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
