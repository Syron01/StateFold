"""
StateFold Veri Temizleme, Noise-Twin Augmentation ve Train/Eval Split.
"""
import argparse
import hashlib
import json
import random
from pathlib import Path

from statefold.constants import STATEFOLD_SYSTEM_PROMPT
from statefold.data_factory.validators import validate_sample
from statefold.schema import StateFoldInput, format_user_prompt


def make_noisy_twin(item: dict, rng: random.Random) -> dict:
    """Create a noisy/distractor-heavy twin sharing the exact clean output."""
    inp = item["input"]
    noise = "\n".join(
        f"[NOISE_{i:02d}] telemetry ping=ok status=200 latency={rng.randint(1,15)}ms"
        for i in range(6)
    )
    noisy_ctx = f"{noise}\n{inp['raw_context']}\n[TRAILING_NOISE] unrelated cache flush complete."
    sf_inp = StateFoldInput(
        raw_context=noisy_ctx,
        query=inp["query"],
        current_state=inp.get("current_state", []),
        tools=inp.get("tools", []),
        domain=item.get("domain", "general"),
    )
    user_msg = format_user_prompt(sf_inp)
    return {
        "domain": item.get("domain", "general"),
        "input": {**inp, "raw_context": noisy_ctx},
        "output": item["output"],
        "messages": [
            {"role": "system", "content": STATEFOLD_SYSTEM_PROMPT},
            {"role": "user", "content": user_msg},
            {"role": "assistant", "content": json.dumps(item["output"], ensure_ascii=False)},
        ],
    }


def main():
    parser = argparse.ArgumentParser(description="StateFold veri temizle ve bol")
    parser.add_argument("--raw", default="data/statefold_raw.jsonl")
    parser.add_argument("--train", default="data/statefold_train.jsonl")
    parser.add_argument("--eval", default="data/statefold_eval.jsonl")
    parser.add_argument("--eval-ratio", type=float, default=0.15)
    parser.add_argument("--min-quality", type=float, default=0.5)
    parser.add_argument("--augment-ratio", type=float, default=0.15)
    args = parser.parse_args()

    raw_path = Path(args.raw)
    if not raw_path.exists():
        raise FileNotFoundError(f"Dosya bulunamadi: {raw_path}")

    seen_hashes = set()
    kept = []
    rejected = {}
    quality_scores = []

    raw_lines = raw_path.read_text(encoding="utf-8").splitlines()
    for raw_line in raw_lines:
        line = raw_line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            rejected["json_error"] = rejected.get("json_error", 0) + 1
            continue

        content_key = json.dumps(obj.get("output", {}), ensure_ascii=False, sort_keys=True)
        h = hashlib.sha256(content_key.encode("utf-8")).hexdigest()
        if h in seen_hashes:
            rejected["duplicate"] = rejected.get("duplicate", 0) + 1
            continue
        seen_hashes.add(h)

        passed, quality, _ = validate_sample(obj)
        if not passed or quality < args.min_quality:
            rejected["low_quality"] = rejected.get("low_quality", 0) + 1
            continue

        quality_scores.append(quality)
        kept.append(obj)

    by_domain: dict[str, list[dict]] = {}
    for item in kept:
        by_domain.setdefault(item.get("domain", "general"), []).append(item)

    rng = random.Random(42)
    train_items, eval_items = [], []
    for domain, items in sorted(by_domain.items()):
        rng.shuffle(items)
        n_eval = max(1, int(round(len(items) * args.eval_ratio))) if len(items) >= 4 else 0
        eval_items.extend(items[:n_eval])
        train_slice = items[n_eval:]
        train_items.extend(train_slice)
        # Noisy-twin augmentation only on train split
        n_aug = int(len(train_slice) * args.augment_ratio)
        for src in train_slice[:n_aug]:
            train_items.append(make_noisy_twin(src, rng))

    rng.shuffle(train_items)

    Path(args.train).parent.mkdir(parents=True, exist_ok=True)
    Path(args.train).write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in train_items) + ("\n" if train_items else ""),
        encoding="utf-8",
    )
    Path(args.eval).write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in eval_items) + ("\n" if eval_items else ""),
        encoding="utf-8",
    )

    avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0.0
    stats = {
        "total_raw_lines": len(raw_lines),
        "total_valid": len(kept),
        "train_count": len(train_items),
        "eval_count": len(eval_items),
        "avg_quality_score": round(avg_quality, 3),
        "by_domain": {k: len(v) for k, v in by_domain.items()},
        "rejected": rejected,
    }
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
