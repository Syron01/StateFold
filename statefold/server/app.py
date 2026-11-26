"""
Phase 8: StateFold FastAPI Runtime Server (Port 7870) + llama.cpp backend (Port 7862).
Exposes POST /v1/statefold, GET /health, and OpenAI-compatible POST /v1/chat/completions proxy.
"""
import json
import subprocess
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    LLAMA_SERVER,
    STATEFOLD_SYSTEM_PROMPT,
    STUDENT_Q5_GGUF,
)
from statefold.schema import (
    StateFoldInput,
    StateFoldOutput,
    estimate_tokens,
    extract_json_from_text,
    format_user_prompt,
    validate_output,
)

LLAMA_BACKEND_PORT = 7862
LLAMA_BACKEND_URL = f"http://127.0.0.1:{LLAMA_BACKEND_PORT}"
_llama_proc: subprocess.Popen | None = None


def _ensure_llama_running():
    global _llama_proc
    try:
        r = httpx.get(f"{LLAMA_BACKEND_URL}/health", timeout=1.5)
        if r.status_code == 200:
            return
    except Exception:
        pass

    if not STUDENT_Q5_GGUF.exists():
        raise RuntimeError(f"StateFold GGUF not found: {STUDENT_Q5_GGUF}")

    _llama_proc = subprocess.Popen(
        [
            str(LLAMA_SERVER),
            "-m", str(STUDENT_Q5_GGUF),
            "--port", str(LLAMA_BACKEND_PORT),
            "-ngl", "99",
            "-c", "8192",
            "--jinja",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(60):
        try:
            r = httpx.get(f"{LLAMA_BACKEND_URL}/health", timeout=1.5)
            if r.status_code == 200:
                return
        except Exception:
            time.sleep(0.3)
    raise RuntimeError("Failed to start StateFold llama-server backend")


@asynccontextmanager
async def lifespan(app: FastAPI):
    _ensure_llama_running()
    yield
    if _llama_proc is not None:
        _llama_proc.terminate()
        _llama_proc.wait(timeout=5)


app = FastAPI(title="StateFold Engine", version="0.1.0", lifespan=lifespan)


class StateFoldResponse(BaseModel):
    output: StateFoldOutput
    raw_tokens: int
    fold_tokens: int
    compression_ratio: float
    latency_ms: float


async def run_statefold(inp: StateFoldInput) -> StateFoldResponse:
    t0 = time.perf_counter()
    user_msg = format_user_prompt(inp)
    schema = StateFoldOutput.model_json_schema()
    out = None
    last_err = None

    for temp in (0.1, 0.0):
        payload = {
            "messages": [
                {"role": "system", "content": STATEFOLD_SYSTEM_PROMPT},
                {"role": "user", "content": user_msg},
            ],
            "max_tokens": 768,
            "temperature": temp,
            "reasoning_budget": 0,
            "chat_template_kwargs": {"enable_thinking": False},
            "response_format": {"type": "json_schema", "json_schema": {"name": "statefold", "strict": True, "schema": schema}},
            "cache_prompt": True,
        }
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(f"{LLAMA_BACKEND_URL}/v1/chat/completions", json=payload)
            resp.raise_for_status()
            data = resp.json()

        text = data["choices"][0]["message"].get("content", "")
        try:
            out = validate_output(extract_json_from_text(text))
            break
        except Exception as e:
            last_err = e

    if out is None:
        # Graceful fallback so production callers never receive 500
        out = StateFoldOutput(
            state=[],
            fold=inp.raw_context[:800],
            decision={"route": "big_llm", "tool": None, "args": {}, "confidence": 0.5, "reason": f"fallback:{last_err}"},
        )

    raw_tok = estimate_tokens(inp.raw_context)
    fold_tok = estimate_tokens(out.fold)
    ratio = round(raw_tok / max(1, fold_tok), 2)
    return StateFoldResponse(
        output=out,
        raw_tokens=raw_tok,
        fold_tokens=fold_tok,
        compression_ratio=ratio,
        latency_ms=round((time.perf_counter() - t0) * 1000, 2),
    )


@app.get("/", response_class=HTMLResponse)
async def studio_ui():
    from statefold.server.ui import STUDIO_HTML
    return STUDIO_HTML


@app.get("/health")
async def health():
    return {"status": "ok", "model": STUDENT_Q5_GGUF.name, "backend": LLAMA_BACKEND_URL}


@app.post("/v1/statefold", response_model=StateFoldResponse)
async def statefold_endpoint(inp: StateFoldInput):
    try:
        return await run_statefold(inp)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


from statefold.server.proxy import router as proxy_router
app.include_router(proxy_router)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=7870)
