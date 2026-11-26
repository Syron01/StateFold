"""
GenText Distillation Data Validator, Cleaner & Splitter.
Validates teacher JSONL examples, deduplicates, filters malformed/short outputs,
and splits into train.jsonl and eval.jsonl.
"""
import argparse
import hashlib
import json
from pathlib import Path


def is_valid_record(obj: dict) -> tuple[bool, str]:
    if not isinstance(obj, dict):
        return False, "not_dict"
    msgs = obj.get("messages")
    if not isinstance(msgs, list) or len(msgs) < 2:
        return False, "too_few_messages"
    assistant_chars = 0
    for i, m in enumerate(msgs):
        if not isinstance(m, dict):
            return False, "bad_msg"
        role = m.get("role")
        content = m.get("content")
        if role not in ("user", "assistant", "system") or not isinstance(content, str):
            return False, "bad_role_or_content"
        if not content.strip():
            return False, "empty_content"
        if role == "assistant":
            assistant_chars += len(content.strip())
    if assistant_chars < 40:
        return False, "assistant_too_short"
    return True, "ok"


def normalize_record(obj: dict) -> dict:
    system = obj.get("system", "").strip()
    msgs = []
    if system:
        msgs.append({"role": "system", "content": system})
    for m in obj["messages"]:
        if m["role"] == "system" and system:
            continue
        msgs.append({"role": m["role"], "content": m["content"].strip()})
    return {
        "category": obj.get("category", "general"),
        "messages": msgs,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", default="data/teacher_raw.jsonl")
    parser.add_argument("--train", default="data/train.jsonl")
    parser.add_argument("--eval", default="data/eval.jsonl")
    parser.add_argument("--eval-ratio", type=float, default=0.15)
    args = parser.parse_args()

    raw_path = Path(args.raw)
    if not raw_path.exists():
        raise FileNotFoundError(f"Missing {raw_path}")

    seen_hashes = set()
    kept = []
    rejected = {}

    for line_no, raw_line in enumerate(raw_path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("```"):
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            rejected["json_error"] = rejected.get("json_error", 0) + 1
            continue

        ok, reason = is_valid_record(obj)
        if not ok:
            rejected[reason] = rejected.get(reason, 0) + 1
            continue

        norm = normalize_record(obj)
        h = hashlib.sha256(json.dumps(norm["messages"], ensure_ascii=False).encode("utf-8")).hexdigest()
        if h in seen_hashes:
            rejected["duplicate"] = rejected.get("duplicate", 0) + 1
            continue
        seen_hashes.add(h)
        kept.append(norm)

    # Stratified-ish deterministic split by category
    by_cat: dict[str, list[dict]] = {}
    for item in kept:
        by_cat.setdefault(item["category"], []).append(item)

    train_items, eval_items = [], []
    for cat, items in sorted(by_cat.items()):
        n_eval = max(1, int(round(len(items) * args.eval_ratio))) if len(items) >= 4 else 0
        eval_items.extend(items[:n_eval])
        train_items.extend(items[n_eval:])

    Path(args.train).write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in train_items) + ("\n" if train_items else ""),
        encoding="utf-8",
    )
    Path(args.eval).write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in eval_items) + ("\n" if eval_items else ""),
        encoding="utf-8",
    )

    stats = {
        "total_valid": len(kept),
        "train_count": len(train_items),
        "eval_count": len(eval_items),
        "by_category": {k: len(v) for k, v in by_cat.items()},
        "rejected": rejected,
    }
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
