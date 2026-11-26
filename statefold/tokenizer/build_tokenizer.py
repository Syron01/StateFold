"""
Phase 2: Gemma-4 262,144 -> 16,384 BPE Tokenizer Pruner.
Preserves special tokens (0..106), all 256 byte tokens (238..493),
BPE merge closure, and LlamaHfVocab / GGUF compatibility.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    BASE_MODEL_DIR as TEACHER_BASE_DIR,
    PROJECT_ROOT,
    STATEFOLD_SYSTEM_PROMPT,
    TOKENIZER_16K_DIR as TOKENIZER_DIR,
    VOCAB_TARGET,
)


def _collect_domain_tokens(tokenizer_json: dict, data_paths: list[Path]) -> set[str]:
    """Use original HF tokenizer to find high-frequency tokens in StateFold + general corpora."""
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(str(TEACHER_BASE_DIR), use_fast=True)
    counts: Counter[int] = Counter()

    seed_texts = [
        STATEFOLD_SYSTEM_PROMPT,
        '{"state":[{"op":"ADD","fact":"x"},{"op":"DROP","fact":"y"},{"op":"UPDATE","fact":"z"},{"op":"KEEP","fact":"k"}],"fold":"","decision":{"route":"local_action","tool":"none","args":{},"confidence":0.95}}',
        '{"route":"big_llm","route":"abort","domain":"code","support","security","finance","document","roleplay","chat","math_logic","devops_infra","erp_crm_hr","edge_iot","adversarial_long"}',
    ]
    for t in seed_texts:
        for tid in tok.encode(t, add_special_tokens=False):
            counts[tid] += 500

    for p in data_paths:
        if not p.exists():
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines()):
            if i >= 2000:
                break
            line = line.strip()
            if not line:
                continue
            for tid in tok.encode(line[:2000], add_special_tokens=False):
                counts[tid] += 1

    id_to_tok = {v: k for k, v in tokenizer_json["model"]["vocab"].items()}
    # Top 8000 domain-specific tokens by frequency
    return {id_to_tok[tid] for tid, _ in counts.most_common(8000) if tid in id_to_tok}


def build_pruned_tokenizer(
    src_dir: Path = TEACHER_BASE_DIR,
    out_dir: Path = TOKENIZER_DIR,
    target_vocab: int = VOCAB_TARGET,
    data_paths: list[Path] | None = None,
) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    tj = json.loads((src_dir / "tokenizer.json").read_text(encoding="utf-8"))
    old_vocab: dict[str, int] = tj["model"]["vocab"]
    old_id_to_tok = {v: k for k, v in old_vocab.items()}
    old_merges: list[list[str] | str] = tj["model"]["merges"]

    if data_paths is None:
        data_paths = [
            PROJECT_ROOT / "data" / "statefold_train.jsonl",
            PROJECT_ROOT / "data" / "train.jsonl",
        ]

    domain_tokens = _collect_domain_tokens(tj, data_paths)

    # 1. Fixed base tokens: 0..493 (specials + byte tokens)
    kept_tokens: list[str] = []
    kept_set: set[str] = set()

    def add_tok(t: str):
        if t not in kept_set and t in old_vocab:
            kept_set.add(t)
            kept_tokens.append(t)

    for tid in range(494):
        if tid in old_id_to_tok:
            add_tok(old_id_to_tok[tid])

    # Single-char tokens: ONLY ASCII + Turkish + Gemma space marker (▁) so byte-fallback handles rare Unicode
    # and we reserve ~15,700 slots for real BPE merges!
    allowed_single = set("çğıöşüÇĞİÖŞÜ\u2581")
    for t in old_id_to_tok.values():
        if len(kept_tokens) >= target_vocab:
            break
        if len(t) == 1 and t not in kept_set and (ord(t) < 128 or t in allowed_single):
            add_tok(t)

    # 2. Walk BPE merges in priority order to guarantee 100% merge closure.
    # Pass A: keep merges that produce domain tokens or early general merges (first 25k merges)
    new_merges: list[list[str]] = []
    deferred_merges: list[tuple[str, str, str]] = []

    for idx, m in enumerate(old_merges):
        if isinstance(m, str):
            parts = m.split(" ", 1)
            a, b = parts[0], parts[1]
        else:
            a, b = m[0], m[1]
        ab = a + b
        if ab not in old_vocab:
            continue
        if a in kept_set and b in kept_set:
            if len(kept_tokens) < target_vocab and (ab in domain_tokens or idx < 12000):
                add_tok(ab)
                new_merges.append([a, b])
            elif ab in kept_set:
                new_merges.append([a, b])
            else:
                deferred_merges.append((a, b, ab))

    # Pass B: fill remaining slots up to target_vocab in merge order
    for a, b, ab in deferred_merges:
        if len(kept_tokens) >= target_vocab:
            break
        if a in kept_set and b in kept_set and ab not in kept_set:
            add_tok(ab)
            new_merges.append([a, b])

    # Pass C: if still short, fill from lowest old IDs
    for tid in range(len(old_id_to_tok)):
        if len(kept_tokens) >= target_vocab:
            break
        t = old_id_to_tok.get(tid)
        if t and t not in kept_set:
            add_tok(t)

    assert len(kept_tokens) == target_vocab, f"Expected {target_vocab}, got {len(kept_tokens)}"

    new_vocab = {tok: i for i, tok in enumerate(kept_tokens)}
    # Mapping: new_id -> old_id (length = target_vocab)
    new_to_old_id = [old_vocab[tok] for tok in kept_tokens]

    # Remap added_tokens: keep only those in new_vocab or remap multimodal tokens > target_vocab into unused 53..59
    new_added = []
    unused_slots = [i for i in range(53, 60) if kept_tokens[i].startswith("<unused")]
    for at in tj.get("added_tokens", []):
        content = at["content"]
        if content in new_vocab:
            at_copy = dict(at)
            at_copy["id"] = new_vocab[content]
            new_added.append(at_copy)
        elif at["id"] >= 255999 and unused_slots:
            slot = unused_slots.pop(0)
            old_t = kept_tokens[slot]
            old_mapped_id = new_to_old_id[slot]
            # Replace placeholder unused slot with multimodal token
            del new_vocab[old_t]
            kept_tokens[slot] = content
            new_vocab[content] = slot
            new_to_old_id[slot] = at["id"] if at["id"] < 262144 else old_mapped_id
            at_copy = dict(at)
            at_copy["id"] = slot
            new_added.append(at_copy)

    tj["model"]["vocab"] = new_vocab
    tj["model"]["merges"] = new_merges
    tj["added_tokens"] = sorted(new_added, key=lambda x: x["id"])

    (out_dir / "tokenizer.json").write_text(json.dumps(tj, ensure_ascii=False), encoding="utf-8")

    # Copy tokenizer_config.json and chat_template.jinja
    for fname in ("tokenizer_config.json", "chat_template.jinja"):
        src_f = src_dir / fname
        if src_f.exists():
            (out_dir / fname).write_text(src_f.read_text(encoding="utf-8"), encoding="utf-8")

    # Save mapping for build_student.py
    (out_dir / "token_id_map.json").write_text(
        json.dumps({"vocab_size": target_vocab, "new_to_old_id": new_to_old_id}),
        encoding="utf-8",
    )

    stats = {
        "vocab_size": len(new_vocab),
        "merges": len(new_merges),
        "added_tokens": len(new_added),
        "out_dir": str(out_dir),
    }
    print(json.dumps(stats, indent=2))
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--vocab-size", type=int, default=VOCAB_TARGET)
    args = parser.parse_args()
    build_pruned_tokenizer(target_vocab=args.vocab_size)
