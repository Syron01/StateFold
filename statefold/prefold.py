"""
StateFold Pre-Fold Engine — High-Speed Semantic Signal Distillation.

Strips corrupted telemetry, duplicate rows, and boilerplate noise from massive
(10K–100K+ row, up to 2M char) raw streams while preserving:
  1. Chronological order (so latest facts always beat superseded ones)
  2. Query-relevant entities, numbers, dates, and financial/security terms
  3. Explicit contradiction/update markers (SUPERSEDES, DEPRECATED, REVOKED, UPDATED, etc.)
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass

NOISE_MARKERS = (
    "DUPLICATE_ROW",
    "GARBAGE_STREAM",
    "BAD_CRC",
    "dup_pkt_drop",
    "#ignore_noise",
    "ERR_PARSE_LINE",
    "healthcheck_ok",
    "heartbeat_ping",
)

SIGNAL_BOOST_TERMS = (
    "supersedes",
    "deprecated",
    "revoked",
    "updated",
    "changed",
    "fired",
    "hired",
    "confirmed",
    "critical",
    "alert",
    "breach",
    "pricing",
    "mrr",
    "arr",
    "burn",
    "runway",
    "cto",
    "ceo",
    "series",
    "acquired",
    "churn",
    "yeni",
    "eski",
    "iptal",
    "güncel",
)

_TOKEN_RE = re.compile(r"[a-zA-Z0-9çğıöşüÇĞİÖŞÜ_$%.-]{2,}")
_NUMBER_RE = re.compile(r"(?:\$|€|£|₺)?\d[\d.,]*(?:%|x|×|k|m|b|ms|tok/s|/mo|/yr)?", re.I)


@dataclass
class PreFoldResult:
    distilled_text: str
    total_lines: int
    noise_dropped: int
    duplicates_dropped: int
    kept_lines: int
    raw_tokens: int
    prefold_tokens: int


def estimate_tokens(text: str) -> int:
    return max(1, int(len(text) / 3.4)) if text else 0


def _tokenize(text: str) -> set[str]:
    return {t.lower() for t in _TOKEN_RE.findall(text)}


def prefold_context(
    raw_text: str,
    query: str = "",
    max_lines: int = 16,
    max_chars: int = 2400,
) -> PreFoldResult:
    """
    Distill a massive raw text blob into a compact, chronologically ordered,
    high-signal context window suitable for ultra-fast local LLM inference.
    """
    raw_text = raw_text or ""
    raw_tokens = estimate_tokens(raw_text)
    all_lines = raw_text.splitlines()
    total_lines = len(all_lines)

    noise_dropped = 0
    duplicates_dropped = 0
    seen: set[str] = set()
    candidates: list[tuple[int, str]] = []

    for idx, line in enumerate(all_lines):
        s = line.strip()
        if not s:
            continue
        if any(m in s for m in NOISE_MARKERS):
            noise_dropped += 1
            continue
        norm = s.lower()
        if norm in seen:
            duplicates_dropped += 1
            continue
        seen.add(norm)
        candidates.append((idx, s))

    if not candidates:
        fallback = raw_text[:max_chars]
        return PreFoldResult(
            distilled_text=fallback,
            total_lines=total_lines,
            noise_dropped=noise_dropped,
            duplicates_dropped=duplicates_dropped,
            kept_lines=len(fallback.splitlines()),
            raw_tokens=raw_tokens,
            prefold_tokens=estimate_tokens(fallback),
        )

    if len(candidates) <= max_lines and sum(len(s) + 1 for _, s in candidates) <= max_chars:
        distilled = "\n".join(s for _, s in candidates)
        return PreFoldResult(
            distilled_text=distilled,
            total_lines=total_lines,
            noise_dropped=noise_dropped,
            duplicates_dropped=duplicates_dropped,
            kept_lines=len(candidates),
            raw_tokens=raw_tokens,
            prefold_tokens=estimate_tokens(distilled),
        )

    q_tokens = _tokenize(query)
    doc_freq: dict[str, int] = {}
    cand_tokens: list[set[str]] = []
    for _, s in candidates:
        toks = _tokenize(s)
        cand_tokens.append(toks)
        for t in toks:
            doc_freq[t] = doc_freq.get(t, 0) + 1

    n_docs = max(1, len(candidates))
    scored: list[tuple[float, int, str]] = []

    for pos, ((orig_idx, s), toks) in enumerate(zip(candidates, cand_tokens)):
        score = 0.0
        low = s.lower()

        # IDF-weighted query match
        for qt in q_tokens:
            if qt in toks:
                idf = math.log(1.0 + n_docs / (1.0 + doc_freq.get(qt, 1)))
                score += 2.5 * idf

        # Contradiction / update / executive signal boost
        for term in SIGNAL_BOOST_TERMS:
            if term in low:
                score += 1.4

        # Exact numeric / currency / metric density boost
        if _NUMBER_RE.search(s):
            score += 0.9

        # Recency bias (later chronological entries carry higher truth weight)
        recency = pos / max(1, n_docs - 1)
        score += 1.8 * recency

        scored.append((score, orig_idx, s))

    # Pick top-K by relevance + recency, then restore strict chronological order
    scored.sort(key=lambda x: x[0], reverse=True)
    selected: list[tuple[int, str]] = []
    char_budget = 0
    for _, orig_idx, s in scored:
        if len(selected) >= max_lines:
            break
        if char_budget + len(s) + 1 > max_chars and selected:
            continue
        selected.append((orig_idx, s))
        char_budget += len(s) + 1

    selected.sort(key=lambda x: x[0])
    distilled = "\n".join(s for _, s in selected)

    return PreFoldResult(
        distilled_text=distilled,
        total_lines=total_lines,
        noise_dropped=noise_dropped,
        duplicates_dropped=duplicates_dropped,
        kept_lines=len(selected),
        raw_tokens=raw_tokens,
        prefold_tokens=estimate_tokens(distilled),
    )
