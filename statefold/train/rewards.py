"""
Phase 5: GRPO Verifiable Reward Functions for StateFold.
Rewards JSON schema validity, compact fold budget, fact faithfulness, and decision consistency.
"""
import json
import re
from statefold.schema import StateFoldOutput, estimate_tokens, extract_json_from_text


def _parse(text: str) -> StateFoldOutput | None:
    try:
        js = extract_json_from_text(text)
        return StateFoldOutput.model_validate(json.loads(js))
    except Exception:
        return None


def reward_schema_validity(completions: list[str], **kwargs) -> list[float]:
    scores = []
    for c in completions:
        out = _parse(c)
        scores.append(2.0 if out is not None else -2.0)
    return scores


def reward_compression_ratio(completions: list[str], raw_contexts: list[str] | None = None, **kwargs) -> list[float]:
    scores = []
    for i, c in enumerate(completions):
        out = _parse(c)
        if out is None:
            scores.append(0.0)
            continue
        tok = estimate_tokens(out.fold)
        if tok == 0 and out.decision.route != "abort":
            scores.append(-0.5)
        elif tok <= 180:
            scores.append(1.0)
        elif tok <= 350:
            scores.append(0.6)
        else:
            scores.append(-0.5)
    return scores


def reward_faithfulness(completions: list[str], raw_contexts: list[str] | None = None, **kwargs) -> list[float]:
    scores = []
    for i, c in enumerate(completions):
        out = _parse(c)
        if out is None or not raw_contexts or i >= len(raw_contexts):
            scores.append(0.0)
            continue
        raw = raw_contexts[i]
        fold_nums = set(re.findall(r"\b\d{2,}\b", out.fold))
        raw_nums = set(re.findall(r"\b\d{2,}\b", raw))
        hallucinated = len(fold_nums - raw_nums)
        if hallucinated == 0:
            scores.append(1.0)
        elif hallucinated <= 2:
            scores.append(0.3)
        else:
            scores.append(-1.0)
    return scores


def reward_decision_consistency(completions: list[str], **kwargs) -> list[float]:
    scores = []
    for c in completions:
        out = _parse(c)
        if out is None:
            scores.append(0.0)
            continue
        d = out.decision
        if d.route == "local_action" and not d.tool:
            scores.append(-1.0)
        elif d.route == "abort" and d.tool:
            scores.append(-0.5)
        elif 0.0 <= d.confidence <= 1.0:
            scores.append(0.8)
        else:
            scores.append(0.0)
    return scores
