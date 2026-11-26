"""Ultra-low-cost, high-recall 3-tier compact memory engine (0 extra LLM calls, <1ms)."""

import math
import re

STOPWORDS = {
    "bir", "ve", "bu", "da", "de", "ile", "icin", "ama", "fakat", "gibi", "daha", "cok",
    "ben", "sen", "biz", "siz", "onu", "ona", "beni", "seni", "bana", "sana", "benim",
    "senin", "bizim", "olarak", "kadar", "sonra", "once", "simdi", "burada", "orada",
    "nasil", "neden", "niye", "kim", "neyi", "ne", "var", "yok", "evet", "hayir", "tamam",
    "oldu", "olur", "olsun", "diye", "degil", "hem", "ya", "veya", "ki", "mi", "mu",
    "her", "sey", "biraz", "sadece", "bile", "zaten", "belki", "artik", "hep", "hic",
    "the", "and", "for", "that", "this", "with", "you", "your", "from", "have", "has",
    "was", "were", "are", "but", "not", "what", "when", "where", "how", "why", "who",
    "can", "will", "just", "like", "about", "into", "then", "than", "them", "they",
}

_TR_MAP = str.maketrans("çğıİöşüÇĞIÖŞÜ", "cgiiouuCGIOSU")


def normalize_text(value: str) -> str:
    s = value.lower().translate(_TR_MAP)
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def tokenize(value: str) -> list[str]:
    return [w for w in normalize_text(value).split() if len(w) >= 3 and w not in STOPWORDS]


def estimate_tokens(value: str) -> int:
    return max(1, math.ceil(len(value) / 3.4))


def compress_turn_text(value: str, max_chars: int) -> str:
    flat = re.sub(r"\s+", " ", value).strip()
    if len(flat) <= max_chars:
        return flat
    cut = flat[: max_chars - 1]
    last_sp = cut.rfind(" ")
    if last_sp > max_chars * 0.6:
        cut = cut[:last_sp]
    return cut.strip() + "…"


FACT_PATTERNS = [
    (
        re.compile(r"(?:bunu\s+)?(?:unutma|hatırla|aklından\s+çıkarma|remember(?:\s+that)?)\s*[:,]?\s*([^.!?\n]{5,110})", re.I),
        lambda m: f"Hatırlatma: {m.group(1).strip()}",
    ),
    (
        re.compile(r"(?:benim\s+adım|adım|ismim|my\s+name\s+is|call\s+me)\s+([A-ZÇĞİÖŞÜa-zçğıöşü]{2,24})", re.I),
        lambda m: f"Kullanıcının adı: {m.group(1).strip()}",
    ),
    (
        re.compile(r"(?:elimde|yanımda|cebimde|üstümde|sırtımda)\s+([^.!?\n]{3,85}?)\s+(?:var|taşıyorum|tutuyorum)", re.I),
        lambda m: f"Kullanıcının elinde/yanında olan: {m.group(1).strip()}",
    ),
    (
        re.compile(r"(?:en\s+sevdiğim|favori)\s+([A-ZÇĞİÖŞÜa-zçğıöşü0-9\s]{3,55}?)(?:[.!?\n,]|$)", re.I),
        lambda m: f"Favorisi: {m.group(1).strip()}",
    ),
    (
        re.compile(r"([A-ZÇĞİÖŞÜa-zçğıöşü0-9\s]{3,40})\s+(?:çok\s+severim|bayılırım|hoşlanırım)", re.I),
        lambda m: f"Sevdiği şey: {m.group(1).strip()}",
    ),
    (
        re.compile(r"([A-ZÇĞİÖŞÜa-zçğıöşü0-9\s]{3,40})\s+(?:hiç\s+sevmem|nefret\s+ederim)", re.I),
        lambda m: f"Sevmediği şey: {m.group(1).strip()}",
    ),
    (
        re.compile(r"([A-ZÇĞİÖŞÜa-zçğıöşü\s]{3,32})['’]?(?:da|de|ta|te)\s+yaşıyorum", re.I),
        lambda m: f"Yaşadığı yer: {m.group(1).strip()}",
    ),
    (
        re.compile(r"(?:mesleğim|işim)\s+([A-ZÇĞİÖŞÜa-zçğıöşü\s]{3,40}?)(?:[.!?\n,]|$)", re.I),
        lambda m: f"Mesleği: {m.group(1).strip()}",
    ),
    (
        re.compile(r"söz\s+veriyorum[,:\s]+([^.!?\n]{5,95})", re.I),
        lambda m: f"Verilen söz: {m.group(1).strip()}",
    ),
]


def is_duplicate_fact(candidate: str, existing: list[str]) -> bool:
    norm_cand = normalize_text(candidate)
    if len(norm_cand) < 8:
        return True
    cand_tokens = set(tokenize(candidate))
    for item in existing:
        norm_ex = normalize_text(item)
        if norm_ex == norm_cand or norm_cand in norm_ex or norm_ex in norm_cand:
            return True
        ex_tokens = tokenize(item)
        if not ex_tokens or not cand_tokens:
            continue
        overlap = sum(1 for t in ex_tokens if t in cand_tokens)
        if overlap / min(len(ex_tokens), len(cand_tokens)) >= 0.72:
            return True
    return False


def extract_facts_from_history(history: list[dict], existing_facts: list[str] | None = None) -> list[str]:
    facts = list(existing_facts or [])
    for turn in history:
        if turn.get("role") != "user":
            continue
        cleaned = re.sub(r"\*[^*]+\*", " ", str(turn.get("content", "")))
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        if len(cleaned) < 8:
            continue
        for regex, fmt in FACT_PATTERNS:
            for match in regex.finditer(cleaned):
                formatted = re.sub(r"\s+", " ", fmt(match)).strip()
                if 10 <= len(formatted) <= 135 and not is_duplicate_fact(formatted, facts):
                    facts.append(formatted)
    return facts[-16:]


def retrieve_relevant_history(
    older_turns: list[dict],
    query_text: str,
    max_items: int = 3,
    max_token_budget: int = 210,
) -> list[dict]:
    if not older_turns or max_items <= 0 or max_token_budget <= 40:
        return []
    query_tokens = list(dict.fromkeys(tokenize(query_text)))
    if not query_tokens:
        return []

    df: dict[str, int] = {}
    turn_tokens: list[set[str]] = []
    for turn in older_turns:
        uniq = set(tokenize(turn.get("content", "")))
        turn_tokens.append(uniq)
        for t in uniq:
            df[t] = df.get(t, 0) + 1

    n_docs = len(older_turns)
    scored: list[tuple[int, float]] = []
    for i, doc in enumerate(turn_tokens):
        if not doc:
            continue
        score = 0.0
        for qt in query_tokens:
            if qt in doc:
                idf = math.log(1.0 + (n_docs + 1.0) / (df.get(qt, 1) + 0.5))
                score += idf * (1.25 if len(qt) >= 6 else 1.0)
        if score > 0.65:
            recency_boost = 1.0 + (i / max(1, n_docs)) * 0.15
            scored.append((i, score * recency_boost))

    if not scored:
        return []
    scored.sort(key=lambda x: x[1], reverse=True)

    picked: list[int] = []
    used_tokens = 0
    for idx, _ in scored:
        if len(picked) >= max_items:
            break
        compressed = compress_turn_text(older_turns[idx].get("content", ""), 210)
        cost = estimate_tokens(compressed) + 6
        if used_tokens + cost > max_token_budget and picked:
            continue
        used_tokens += cost
        picked.append(idx)

    picked.sort()
    return [
        {"role": older_turns[idx]["role"], "content": compress_turn_text(older_turns[idx]["content"], 210)}
        for idx in picked
    ]


def build_episodic_digest(
    aged_turns: list[dict],
    char_name: str,
    user_name: str = "Kullanıcı",
    max_token_budget: int = 130,
) -> str:
    if len(aged_turns) < 2 or max_token_budget < 35:
        return ""
    sample_count = min(4, len(aged_turns))
    indices = {0, len(aged_turns) - 1}
    if sample_count >= 3:
        indices.add(len(aged_turns) // 2)
    if sample_count >= 4:
        indices.add((len(aged_turns) * 3) // 4)

    lines: list[str] = []
    tokens = 0
    for idx in sorted(indices):
        turn = aged_turns[idx]
        speaker = user_name if turn.get("role") == "user" else char_name
        snippet = compress_turn_text(turn.get("content", ""), 115)
        line = f"- {speaker}: {snippet}"
        cost = estimate_tokens(line)
        if tokens + cost > max_token_budget and lines:
            break
        lines.append(line)
        tokens += cost
    return "\n".join(lines)


def build_compact_context(
    history: list[dict],
    char_name: str,
    pinned_memories: list[str] | None = None,
    scene_context: str = "",
    compact_digest: str = "",
    recent_window: int = 6,
) -> dict:
    """Computes auto facts, BM25 recall, episodic digest, and exact token-savings telemetry."""
    clean_hist = [
        {"role": m["role"], "content": re.sub(r"<think>[\s\S]*?</think>\s*", "", str(m.get("content", ""))).strip()}
        for m in history
        if m.get("role") in ("user", "assistant") and str(m.get("content", "")).strip()
    ]

    raw_tokens = sum(estimate_tokens(t["content"]) + 8 for t in clean_hist) + estimate_tokens(scene_context) + 180
    split_idx = max(0, len(clean_hist) - max(4, recent_window))
    older_turns = clean_hist[:split_idx]
    recent_turns = clean_hist[split_idx:]

    auto_facts = extract_facts_from_history(clean_hist)
    all_facts = list(pinned_memories or [])
    for f in auto_facts:
        if not is_duplicate_fact(f, all_facts):
            all_facts.append(f)
    all_facts = all_facts[-16:]

    query = " ".join(t["content"] for t in recent_turns if t["role"] == "user")[-400:]
    recalled = retrieve_relevant_history(older_turns, query, max_items=3, max_token_budget=210)
    digest = compact_digest.strip() or build_episodic_digest(older_turns, char_name, "Kullanıcı", max_token_budget=130)

    compact_tokens = (
        sum(estimate_tokens(t["content"]) + 8 for t in recent_turns)
        + sum(estimate_tokens(t["content"]) + 6 for t in recalled)
        + sum(estimate_tokens(f) + 2 for f in all_facts)
        + estimate_tokens(digest)
        + estimate_tokens(scene_context)
        + 180
    )
    saved_tokens = max(0, raw_tokens - compact_tokens)
    saved_pct = round((saved_tokens / max(1, raw_tokens)) * 100) if raw_tokens > 0 else 0

    return {
        "auto_facts": auto_facts,
        "all_facts": all_facts,
        "recalled": recalled,
        "digest": digest,
        "recent_turns": recent_turns,
        "stats": {
            "raw_tokens": raw_tokens,
            "input_tokens": compact_tokens,
            "saved_tokens": saved_tokens,
            "saved_pct": saved_pct,
            "facts_used": len(all_facts),
            "recalled_turns": len(recalled),
            "recent_turns": len(recent_turns),
            "older_turns": len(older_turns),
            "digest_active": bool(digest),
        },
    }
