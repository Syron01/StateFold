"""Zero-shot Turkish & IQ bake-off between Qwen/Qwen2.5-1.5B-Instruct and Qwen/Qwen3-1.7B."""
import json
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from eval.benchmark import run_model_bench


CANDIDATES = [
    "Qwen/Qwen2.5-1.5B-Instruct",
    "Qwen/Qwen3-1.7B",
]


def main():
    eval_path = Path("data/eval.jsonl")
    results = []
    for model_id in CANDIDATES:
        res = run_model_bench(
            model_id,
            lambda mid=model_id: (
                AutoModelForCausalLM.from_pretrained(mid, dtype=torch.bfloat16, device_map="cuda").eval(),
                AutoTokenizer.from_pretrained(mid),
            ),
            None,
            eval_path,
        )
        results.append(res)

    out_path = Path("reports/base_bakeoff.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    compact = [{k: v for k, v in r.items() if k != "samples"} for r in results]
    print(json.dumps(compact, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
