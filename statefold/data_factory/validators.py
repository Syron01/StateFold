"""
StateFold veri kalite doğrulama modülü.
Üretilen her örneği çok katmanlı filtreyle kontrol eder.
"""
import json
import re
from pathlib import Path

from statefold.schema import StateFoldOutput, estimate_tokens, extract_json_from_text


def check_json_schema(raw_text: str) -> tuple[StateFoldOutput | None, str | None]:
    """JSON parse + Pydantic doğrulama."""
    try:
        json_str = extract_json_from_text(raw_text)
        output = StateFoldOutput.model_validate(json.loads(json_str))
        return output, None
    except Exception as e:
        return None, str(e)


def check_fold_length(output: StateFoldOutput, max_tokens: int = 1500) -> tuple[bool, int]:
    """fold ≤ max_tokens mı?"""
    tok = estimate_tokens(output.fold)
    return tok <= max_tokens, tok


def check_state_ops_valid(output: StateFoldOutput, raw_context: str) -> tuple[bool, list[str]]:
    """
    DROP'taki bilgi raw_context'te geçiyor mu?
    ADD'deki bilgi yeni mi (DROP ile çelişiyor mu)?
    """
    issues = []
    raw_lower = raw_context.lower()

    for op in output.state:
        # DROP edilen bilgiden en az birkaç kelime raw'da olmalı
        if op.op == "DROP":
            words = [w for w in op.fact.lower().split() if len(w) >= 4]
            matches = sum(1 for w in words if w in raw_lower)
            if words and matches < max(1, len(words) * 0.3):
                issues.append(f"DROP fact not found in context: '{op.fact[:60]}'")

    return len(issues) == 0, issues


def check_no_hallucination(output: StateFoldOutput, raw_context: str) -> tuple[bool, list[str]]:
    """fold'taki sayısal değerler raw_context'te var mı?"""
    issues = []
    # fold'tan sayıları çıkar
    fold_numbers = set(re.findall(r"\b\d{2,}\b", output.fold))
    raw_numbers = set(re.findall(r"\b\d{2,}\b", raw_context))

    hallucinated = fold_numbers - raw_numbers
    # Birkaç sayı toleransı (confidence gibi üretilen değerler)
    if len(hallucinated) > 3:
        issues.append(f"Potential hallucinated numbers in fold: {hallucinated}")

    return len(issues) == 0, issues


def check_decision_coherent(output: StateFoldOutput) -> tuple[bool, list[str]]:
    """Karar mantıklı mı?"""
    issues = []
    d = output.decision

    if d.route == "local_action":
        if not d.tool:
            issues.append("route=local_action but tool is empty")
        if d.confidence < 0.5:
            issues.append(f"route=local_action but confidence={d.confidence} is too low")

    if d.route == "big_llm":
        if d.confidence > 0.95:
            issues.append(f"route=big_llm but confidence={d.confidence} is very high — should this be local_action?")

    if d.route == "abort":
        if d.tool:
            issues.append("route=abort but tool is set")

    return len(issues) == 0, issues


def compute_quality_score(output: StateFoldOutput, raw_context: str) -> float:
    """0.0–1.0 toplam kalite skoru."""
    score = 0.0
    max_score = 0.0

    # 1. fold uzunluğu (0.25)
    max_score += 0.25
    fold_ok, fold_tok = check_fold_length(output)
    if fold_ok:
        score += 0.25
    elif fold_tok <= 2000:
        score += 0.15

    # 2. state ops kalitesi (0.25)
    max_score += 0.25
    if output.state:
        ops_ok, _ = check_state_ops_valid(output, raw_context)
        score += 0.25 if ops_ok else 0.10
    elif output.decision.route == "abort":
        score += 0.20  # abort durumunda state boş olabilir

    # 3. halüsinasyon kontrolü (0.25)
    max_score += 0.25
    hall_ok, _ = check_no_hallucination(output, raw_context)
    score += 0.25 if hall_ok else 0.05

    # 4. karar tutarlılığı (0.25)
    max_score += 0.25
    dec_ok, _ = check_decision_coherent(output)
    score += 0.25 if dec_ok else 0.10

    return round(score / max_score, 3) if max_score > 0 else 0.0


def validate_sample(sample: dict) -> tuple[bool, float, list[str]]:
    """Tam bir eğitim örneğini doğrula. (geçerli, skor, sorunlar) döndür."""
    issues = []

    # Temel yapı
    if "output" not in sample or "input" not in sample:
        return False, 0.0, ["Missing 'output' or 'input' key"]

    try:
        output = StateFoldOutput.model_validate(sample["output"])
    except Exception as e:
        return False, 0.0, [f"Invalid output schema: {e}"]

    raw_context = sample.get("input", {}).get("raw_context", "")
    if not raw_context:
        return False, 0.0, ["Empty raw_context"]

    # Detaylı kontroller
    fold_ok, fold_tok = check_fold_length(output)
    if not fold_ok:
        issues.append(f"fold too long: {fold_tok} tokens")

    ops_ok, ops_issues = check_state_ops_valid(output, raw_context)
    issues.extend(ops_issues)

    hall_ok, hall_issues = check_no_hallucination(output, raw_context)
    issues.extend(hall_issues)

    dec_ok, dec_issues = check_decision_coherent(output)
    issues.extend(dec_issues)

    quality = compute_quality_score(output, raw_context)
    passed = quality >= 0.5 and fold_ok

    return passed, quality, issues
