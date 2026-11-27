"""
StateFold Evrensel JSON Kontratı.
Tüm pipeline bu şemaya göre çalışır: veri fabrikası, eğitim, inference ve API.
"""
from __future__ import annotations

import json
import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class StateOp(BaseModel):
    """Tek bir durum güncelleme operasyonu."""
    op: Literal["DROP", "ADD"]
    fact: str = Field(min_length=3, max_length=300)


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
    fold: str = Field(min_length=8, max_length=12000)
    decision: Decision

    @field_validator("fold")
    @classmethod
    def fold_not_empty(cls, v: str) -> str:
        stripped = v.strip()
        if len(stripped) < 8:
            raise ValueError("fold must contain meaningful content (>=8 chars)")
        return stripped


class StateFoldInput(BaseModel):
    """StateFold'a gönderilen istek (herhangi bir alan/kategori)."""
    raw_context: str = Field(min_length=1, max_length=2_000_000)
    query: str = Field(min_length=1, max_length=8000)
    current_state: list[str] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    domain: str = Field(default="general", min_length=1, max_length=64)


class TrainingSample(BaseModel):
    """Tek bir eğitim/eval örneği."""
    domain: str
    input: StateFoldInput
    output: StateFoldOutput
    messages: list[dict]


def extract_json_from_text(text: str) -> str:
    """Model çıktısından ilk geçerli JSON nesnesini çıkar."""
    text = re.sub(r"<think>[\s\S]*?</think>\s*", "", text).strip()
    md = re.search(r"```(?:json)?\s*(\{[\s\S]*?\})\s*```", text)
    if md:
        return md.group(1)
    start = text.find("{")
    if start != -1:
        depth = 0
        in_str = False
        esc = False
        for i in range(start, len(text)):
            ch = text[i]
            if esc:
                esc = False
                continue
            if ch == "\\" and in_str:
                esc = True
                continue
            if ch == '"':
                in_str = not in_str
                continue
            if not in_str:
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        return text[start : i + 1]
    raise ValueError("No valid JSON object found in text")


def normalize_statefold_dict(data: dict) -> dict:
    """Normalize minor numeric/route edge cases from GBNF-constrained JSON."""
    if not isinstance(data, dict):
        return data
    dec = data.get("decision")
    if isinstance(dec, dict):
        if dec.get("route") == "local_action" and not dec.get("tool"):
            dec["route"] = "big_llm"
        conf = dec.get("confidence", 0.5)
        if isinstance(conf, (int, float)):
            if conf > 1.0:
                conf = conf / 100.0 if conf <= 100.0 else 1.0
            dec["confidence"] = round(min(1.0, max(0.0, float(conf))), 4)
    return data


def validate_output(json_str: str) -> StateFoldOutput:
    """JSON string'i parse edip StateFoldOutput olarak doğrula."""
    data = normalize_statefold_dict(json.loads(json_str))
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
    """Yaklaşık token sayısı."""
    return max(1, int(len(text) / 3.4 + 0.5))


def format_user_prompt(inp: StateFoldInput) -> str:
    """Girdi nesnesini tek tip standart model promptuna çevir."""
    tools_str = ", ".join(inp.tools) if inp.tools else "none"
    state_str = json.dumps(inp.current_state, ensure_ascii=False)
    return (
        f"DOMAIN: {inp.domain}\n"
        f"TOOLS: {tools_str}\n"
        f"STATE: {state_str}\n"
        f"<context>\n{inp.raw_context}\n</context>\n"
        f"QUERY: {inp.query}"
    )
