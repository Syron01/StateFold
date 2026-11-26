"""
StateFold Evrensel JSON Kontratı.
Tüm pipeline bu şemaya göre çalışır: veri fabrikası, eğitim, inference ve API.
"""
from __future__ import annotations

import json
import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


# ── Çıktı Kontratı ──────────────────────────────────────────────

class StateOp(BaseModel):
    """Tek bir durum güncelleme operasyonu."""
    op: Literal["DROP", "ADD"]
    fact: str = Field(min_length=3, max_length=250)


class Decision(BaseModel):
    """Yönlendirme kararı."""
    route: Literal["local_action", "big_llm", "abort"]
    tool: str | None = None
    args: dict = {}
    confidence: float = Field(ge=0.0, le=1.0)

    @model_validator(mode="after")
    def tool_required_for_local(self) -> "Decision":
        if self.route == "local_action" and not self.tool:
            raise ValueError("route='local_action' requires a non-empty 'tool' field")
        return self


class StateFoldOutput(BaseModel):
    """StateFold'un tek ileri geçişte ürettiği evrensel çıktı."""
    state: list[StateOp] = Field(default_factory=list, max_length=30)
    fold: str = Field(min_length=5, max_length=12000)
    decision: Decision

    @field_validator("fold")
    @classmethod
    def fold_not_empty(cls, v: str) -> str:
        stripped = v.strip()
        if len(stripped) < 5:
            raise ValueError("fold must contain meaningful content (≥5 chars)")
        return stripped


# ── Girdi Kontratı ───────────────────────────────────────────────

class StateFoldInput(BaseModel):
    """StateFold'a gönderilen istek."""
    raw_context: str = Field(min_length=1, max_length=250_000)
    query: str = Field(min_length=1, max_length=4000)
    current_state: list[str] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    domain: Literal[
        "code", "support", "security", "finance", "document", "general"
    ] = "general"


# ── Eğitim Verisi Kontratı ──────────────────────────────────────

class TrainingSample(BaseModel):
    """Tek bir eğitim/eval örneği."""
    domain: str
    input: StateFoldInput
    output: StateFoldOutput
    messages: list[dict]  # [{role, content}, ...] chat formatı


# ── Yardımcı Fonksiyonlar ────────────────────────────────────────

def extract_json_from_text(text: str) -> str:
    """Model çıktısından ilk geçerli JSON nesnesini çıkar."""
    text = text.strip()
    # Markdown code block içinden
    md = re.search(r"```(?:json)?\s*(\{[\s\S]*?\})\s*```", text)
    if md:
        return md.group(1)
    # Doğrudan JSON
    if text.startswith("{"):
        # En dıştaki süslü parantez çiftini bul
        depth = 0
        for i, ch in enumerate(text):
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return text[: i + 1]
    # Metin içindeki JSON
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        return m.group(0)
    raise ValueError("No JSON object found in text")


def validate_output(json_str: str) -> StateFoldOutput:
    """JSON string'i parse edip StateFoldOutput olarak doğrula."""
    data = json.loads(json_str)
    return StateFoldOutput.model_validate(data)


def try_parse_output(raw_text: str) -> tuple[StateFoldOutput | None, str | None]:
    """Model çıktısını parse etmeyi dene. (output, error) döndürür."""
    try:
        json_str = extract_json_from_text(raw_text)
        output = validate_output(json_str)
        return output, None
    except (json.JSONDecodeError, ValueError) as e:
        return None, str(e)


def estimate_tokens(text: str) -> int:
    """Yaklaşık token sayısı (char/3.4 tahmini, Gemma/Qwen için makul)."""
    return max(1, int(len(text) / 3.4 + 0.5))
