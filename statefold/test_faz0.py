"""Faz 0 doğrulama: schema, validators, constants."""
import json
import sys
sys.path.insert(0, ".")

# 1. Schema testi
from statefold.schema import (
    StateFoldOutput, StateFoldInput, validate_output,
    try_parse_output, estimate_tokens, extract_json_from_text,
)

test = {
    "state": [
        {"op": "DROP", "fact": "Eski fiyat 100 TL"},
        {"op": "ADD", "fact": "Yeni fiyat 140 TL"},
    ],
    "fold": "Guncel fiyat 140 TL. Stok 12 adet. Teslimat 3 gun.",
    "decision": {
        "route": "local_action",
        "tool": "update_price",
        "args": {"price": 140},
        "confidence": 0.98,
    },
}
out = validate_output(json.dumps(test))
print(f"[OK] Schema parse: route={out.decision.route}, ops={len(out.state)}, fold_tokens={estimate_tokens(out.fold)}")

inp = StateFoldInput(raw_context="test context data", query="fiyat ne?", domain="finance")
print(f"[OK] Input parse: domain={inp.domain}")

# tool olmadan local_action → hata vermeli
bad = '{"state": [], "fold": "test fold text here", "decision": {"route": "local_action", "confidence": 0.5}}'
result, err = try_parse_output(bad)
assert result is None and err is not None, "Should have failed validation"
print(f"[OK] Validation caught missing tool: {err[:80]}")

# JSON extraction
mixed = 'Some text before ```json\n{"state":[],"fold":"extracted ok","decision":{"route":"abort","confidence":0.1}}\n``` after'
extracted = extract_json_from_text(mixed)
out2 = validate_output(extracted)
print(f"[OK] JSON extraction from markdown: route={out2.decision.route}")

# 2. Validators testi
from statefold.data_factory.validators import compute_quality_score, validate_sample

sample_out = StateFoldOutput(
    state=[{"op": "ADD", "fact": "Test fact 12345"}],
    fold="Ozet bilgi 12345 test data",
    decision={"route": "big_llm", "tool": None, "args": {}, "confidence": 0.7},
)
score = compute_quality_score(sample_out, "raw context with 12345 in it")
print(f"[OK] Quality score: {score}")

# 3. Constants testi
from statefold.constants import TEACHER_GGUF, STATEFOLD_SYSTEM_PROMPT, DOMAINS

print(f"[OK] Teacher GGUF exists: {TEACHER_GGUF.exists()}")
print(f"[OK] Domains: {DOMAINS}")
print(f"[OK] System prompt: {len(STATEFOLD_SYSTEM_PROMPT)} chars")

print("\n=== FAZ 0 TAMAM: Tum moduller calisiyor ===")
