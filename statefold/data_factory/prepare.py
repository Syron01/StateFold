"""
StateFold Veri Temizleme, Doğrulama ve Train/Eval Split.
Mevcut distill/prepare_data.py'nin StateFold versiyonu.
"""
import argparse
import hashlib
import json
from pathlib import Path

from statefold.data_factory.validators import validate_sample


def main():
    parser = argparse.ArgumentParser(description="StateFold veri temizle ve böl")
    parser.add_argument("--raw", default="data/statefold_raw.jsonl")
    parser.add_argument("--train", default="data/statefold_train.jsonl")
    parser.add_argument("--eval", default="data/statefold_eval.jsonl")
    parser.add_argument("--eval-ratio", type=float, default=0.15)
    parser.add_argument("--min-quality", type=float, default=0.5)
    args = parser.parse_args()

    raw_path = Path(args.raw)
    if not raw_path.exists():
        raise FileNotFoundError(f"Dosya bulunamadı: {raw_path}")

    seen_hashes = set()
    kept = []
    rejected = {}
    quality_scores = []

    for line_no, raw_line in enumerate(raw_path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line:
            continue

        # JSON parse
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            rejected["json_error"] = rejected.get("json_error", 0) + 1
            continue

        # Dedup
        content_key = json.dumps(obj.get("output", {}), ensure_ascii=False, sort_keys=True)
        h = hashlib.sha256(content_key.encode("utf-8")).hexdigest()
        if h in seen_hashes:
            rejected["duplicate"] = rejected.get("duplicate", 0) + 1
            continue
        seen_hashes.add(h)

        # Kalite doğrulama
        passed, quality, issues = validate_sample(obj)
        if not passed or quality < args.min_quality:
            rejected["low_quality"] = rejected.get("low_quality", 0) + 1
            continue

        quality_scores.append(quality)
        kept.append(obj)

    # Domain bazlı stratified split
    by_domain: dict[str, list[dict]] = {}
    for item in kept:
        domain = item.get("domain", "general")
        by_domain.setdefault(domain, []).append(item)

    train_items, eval_items = [], []
    for domain, items in sorted(by_domain.items()):
        n_eval = max(1, int(round(len(items) * args.eval_ratio))) if len(items) >= 4 else 0
        eval_items.extend(items[:n_eval])
        train_items.extend(items[n_eval:])

    # Yaz
    Path(args.train).parent.mkdir(parents=True, exist_ok=True)
    Path(args.train).write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in train_items) + ("\n" if train_items else ""),
        encoding="utf-8",
    )
    Path(args.eval).write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in eval_items) + ("\n" if eval_items else ""),
        encoding="utf-8",
    )

    avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0
    stats = {
        "total_raw_lines": sum(1 for _ in raw_path.read_text(encoding="utf-8").splitlines()),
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
