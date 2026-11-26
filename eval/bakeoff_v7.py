"""Zero-shot Turkish & IQ bake-off for GenText-v7: unsloth/gemma-2-2b-it vs unsloth/Llama-3.2-3B-Instruct."""
import json
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from eval.benchmark import run_model_bench


CANDIDATES = [
    "unsloth/gemma-2-2b-it",
    "unsloth/Llama-3.2-3B-Instruct",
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

    out_path = Path("reports/bakeoff_v7.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    compact = [{k: v for k, v in r.items() if k != "samples"} for r in results]
    print(json.dumps(compact, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
