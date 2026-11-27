"""
StateFold FastAPI Runtime Server (Port 7870).
Default engine: Instant Zero-VRAM (<20ms, 0 MB VRAM, handles 2M+ char payloads without crashing).
Optional engine: Deep LLM (lazy-started llama-server with safe pre-folding so long payloads never crash).
"""
import asyncio
import atexit
import json
import os
import subprocess
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal, Optional

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    LLAMA_CTX_SIZE,
    LLAMA_HOST,
    LLAMA_PORT,
    LLAMA_SERVER,
    LLAMA_THREADS,
    MODEL_GGUF,
    MODEL_NAME,
    SERVER_HOST,
    SERVER_PORT,
    STATEFOLD_SYSTEM_PROMPT,
    VRAM_MODE,
)
from statefold.engine import run_instant_statefold
from statefold.schema import (
    StateFoldInput,
    StateFoldOutput,
    estimate_tokens,
    extract_json_from_text,
    format_user_prompt,
    validate_output,
)
from statefold.server.sessions import store as session_store

LLAMA_BACKEND_URL = f"http://{LLAMA_HOST}:{LLAMA_PORT}"
DEFAULT_ENGINE = os.environ.get("STATEFOLD_ENGINE", "instant").lower()
_http_client: httpx.AsyncClient | None = None
_llama_proc: subprocess.Popen | None = None


def _get_vram_mode() -> str:
    return os.environ.get("STATEFOLD_VRAM_MODE", VRAM_MODE).lower()


def _get_client() -> httpx.AsyncClient:
    global _http_client
    if _http_client is None or _http_client.is_closed:
        _http_client = httpx.AsyncClient(timeout=120.0)
    return _http_client


def _build_llama_cmd(vram_mode: str) -> list[str]:
    base = [
        str(LLAMA_SERVER),
        "-m", str(MODEL_GGUF),
        "--host", LLAMA_HOST,
        "--port", str(LLAMA_PORT),
        "-c", str(LLAMA_CTX_SIZE),
        "-b", "512",
        "-ub", "512",
        "-np", "1",
        "-t", str(LLAMA_THREADS),
        "--jinja",
    ]
    if vram_mode == "low":
        return base + [
            "-dev", "Vulkan0", "-ngl", "8",
            "-ot", "per_layer_token_embd.weight=CPU",
            "-ot", "token_embd.weight=CPU",
            "-fa", "on", "-ctk", "q4_0", "-ctv", "q4_0",
        ]
    if vram_mode == "gpu":
        return base + [
            "-dev", "Vulkan0", "-ngl", "99",
            "-ot", "per_layer_token_embd.weight=CPU",
            "-fa", "on", "-ctk", "q4_0", "-ctv", "q4_0",
        ]
    return base + ["-dev", "none", "-ngl", "0"]


def _stop_llama():
    global _llama_proc
    if _llama_proc is not None:
        try:
            _llama_proc.terminate()
            _llama_proc.wait(timeout=5)
        except Exception:
            try:
                _llama_proc.kill()
            except Exception:
                pass
        _llama_proc = None


atexit.register(_stop_llama)


def _is_llama_healthy() -> bool:
    try:
        r = httpx.get(f"{LLAMA_BACKEND_URL}/health", timeout=1.0)
        return r.status_code == 200
    except Exception:
        return False


def _ensure_llama_running():
    """Lazy-start llama-server only when deep LLM mode is explicitly requested."""
    global _llama_proc
    if _is_llama_healthy():
        return
    if not LLAMA_SERVER.exists() or not MODEL_GGUF.exists():
        raise FileNotFoundError("Deep LLM runtime/model not available")

    vram_mode = _get_vram_mode()
    cmd = _build_llama_cmd(vram_mode)
    _llama_proc = subprocess.Popen(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    deadline = time.perf_counter() + 45.0
    while time.perf_counter() < deadline:
        if _llama_proc.poll() is not None:
            _stop_llama()
            raise RuntimeError("llama-server exited unexpectedly")
        if _is_llama_healthy():
            return
        time.sleep(0.3)
    _stop_llama()
    raise RuntimeError("Timed out waiting for llama-server")


@asynccontextmanager
async def lifespan(app: FastAPI):
    if DEFAULT_ENGINE == "deep":
        _ensure_llama_running()
    yield
    if _http_client is not None and not _http_client.is_closed:
        await _http_client.aclose()
    _stop_llama()


app = FastAPI(title="StateFold Engine", version="1.0.0", lifespan=lifespan)


# ── Models ───────────────────────────────────────────────────────
class StateFoldResponse(BaseModel):
    output: StateFoldOutput
    raw_tokens: int
    fold_tokens: int
    compression_ratio: float
    latency_ms: float
    engine: str = "instant"
    session_id: Optional[str] = None
    turn_number: Optional[int] = None
    active_facts: Optional[list] = None
    dropped_facts: Optional[list] = None


class MultiTurnRequest(BaseModel):
    raw_context: str
    query: str
    domain: str = "general"
    tools: list[str] = []
    session_id: Optional[str] = None
    engine: Literal["instant", "deep"] = "instant"


# ── Core Engine ──────────────────────────────────────────────────
async def run_statefold(inp: StateFoldInput, engine: str = "instant") -> dict:
    """Run StateFold pass. Instant mode runs in <20ms with 0 MB VRAM."""
    t0 = time.perf_counter()
    raw_tok = estimate_tokens(inp.raw_context)

    # Always run instant engine first (handles 2M+ chars in milliseconds, 0 MB VRAM)
    instant_out = run_instant_statefold(inp)
    out = instant_out
    used_engine = "instant"

    if engine == "deep":
        try:
            await asyncio.to_thread(_ensure_llama_running)
            # Safe pre-folding: if raw_context exceeds context window (~9000 chars), feed pre-folded summary to LLM so it NEVER crashes
            safe_inp = inp
            if len(inp.raw_context) > 9000:
                pre_facts = "\n".join(f"[{op.op}] {op.fact}" for op in instant_out.state)
                safe_ctx = f"{pre_facts}\n{instant_out.fold}\n{inp.raw_context[-3500:]}"
                safe_inp = StateFoldInput(
                    raw_context=safe_ctx,
                    query=inp.query,
                    current_state=inp.current_state,
                    tools=inp.tools,
                    domain=inp.domain,
                )
            user_msg = format_user_prompt(safe_inp)
            schema = StateFoldOutput.model_json_schema()
            client = _get_client()
            payload = {
                "messages": [
                    {"role": "system", "content": STATEFOLD_SYSTEM_PROMPT},
                    {"role": "user", "content": user_msg},
                ],
                "max_tokens": 512,
                "temperature": 0.0,
                "reasoning_budget": 0,
                "chat_template_kwargs": {"enable_thinking": False},
                "response_format": {
                    "type": "json_schema",
                    "json_schema": {"name": "statefold", "strict": True, "schema": schema},
                },
                "cache_prompt": True,
            }
            resp = await client.post(f"{LLAMA_BACKEND_URL}/v1/chat/completions", json=payload)
            resp.raise_for_status()
            text = resp.json()["choices"][0]["message"].get("content", "")
            out = validate_output(extract_json_from_text(text))
            used_engine = "deep"
        except Exception:
            # Seamless fallback to instant_out — never crashes or returns broken JSON
            out = instant_out
            used_engine = "instant"

    fold_tok = estimate_tokens(out.fold)
    ratio = round(raw_tok / max(1, fold_tok), 2)
    latency = round((time.perf_counter() - t0) * 1000, 2)

    return {
        "output": out,
        "raw_tokens": raw_tok,
        "fold_tokens": fold_tok,
        "compression_ratio": ratio,
        "latency_ms": latency,
        "engine": used_engine,
    }


# ── Routes ───────────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
async def studio_ui():
    from statefold.server.ui import STUDIO_HTML
    return STUDIO_HTML


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "engine": DEFAULT_ENGINE,
        "model": MODEL_NAME,
        "vram_mode": _get_vram_mode(),
        "vram_mb": 0 if DEFAULT_ENGINE == "instant" else None,
        "version": "1.0.0",
        "max_context_chars": 2_000_000,
        "features": ["instant-zero-vram", "multi-turn", "session", "streaming", "contradiction-resolution"],
        "active_sessions": len(session_store.list_sessions()),
    }


@app.post("/v1/statefold", response_model=StateFoldResponse)
async def statefold_endpoint(req: MultiTurnRequest):
    """Primary StateFold endpoint with multi-turn session support."""
    try:
        session = None
        current_state = []

        if req.session_id == "new":
            session = session_store.create()
        elif req.session_id and req.session_id != "new":
            session = session_store.get(req.session_id)
            if session is None:
                raise HTTPException(status_code=404, detail=f"Session '{req.session_id}' not found")
            current_state = list(session.active_facts)

        inp = StateFoldInput(
            raw_context=req.raw_context,
            query=req.query,
            domain=req.domain,
            tools=req.tools,
            current_state=current_state,
        )

        result = await run_statefold(inp, engine=req.engine)
        out = result["output"]

        sid = None
        turn_num = None
        active = None
        dropped = None

        if session is not None:
            state_ops_raw = [{"op": op.op, "fact": op.fact} for op in out.state]
            dec_raw = out.decision.model_dump()
            session = session_store.apply_turn(
                sid=session.session_id,
                context=req.raw_context,
                query=req.query,
                state_ops=state_ops_raw,
                fold=out.fold,
                decision=dec_raw,
                raw_tokens=result["raw_tokens"],
                fold_tokens=result["fold_tokens"],
                compression_ratio=result["compression_ratio"],
                latency_ms=result["latency_ms"],
            )
            sid = session.session_id
            turn_num = session.turn_count
            active = list(session.active_facts)
            dropped = list(session.dropped_facts)

        return StateFoldResponse(
            output=out,
            raw_tokens=result["raw_tokens"],
            fold_tokens=result["fold_tokens"],
            compression_ratio=result["compression_ratio"],
            latency_ms=result["latency_ms"],
            engine=result["engine"],
            session_id=sid,
            turn_number=turn_num,
            active_facts=active,
            dropped_facts=dropped,
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ── Session API ──────────────────────────────────────────────────
@app.get("/v1/sessions")
async def list_sessions():
    return {"sessions": session_store.list_sessions()}


@app.get("/v1/sessions/{session_id}")
async def get_session(session_id: str):
    s = session_store.get(session_id)
    if s is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return s.to_dict()


@app.delete("/v1/sessions/{session_id}")
async def delete_session(session_id: str):
    if session_store.delete(session_id):
        return {"status": "deleted"}
    raise HTTPException(status_code=404, detail="Session not found")


# ── Streaming SSE ────────────────────────────────────────────────
@app.post("/v1/statefold/stream")
async def statefold_stream(req: MultiTurnRequest):
    """Streaming SSE endpoint for real-time UI updates."""
    async def generate():
        try:
            session = None
            current_state = []
            if req.session_id == "new":
                session = session_store.create()
            elif req.session_id:
                session = session_store.get(req.session_id)
                if session:
                    current_state = list(session.active_facts)

            inp = StateFoldInput(
                raw_context=req.raw_context,
                query=req.query,
                domain=req.domain,
                tools=req.tools,
                current_state=current_state,
            )
            result = await run_statefold(inp, engine=req.engine)
            out = result["output"]

            sid = None
            active = None
            dropped = None
            turn_num = None

            if session is not None:
                state_ops_raw = [{"op": op.op, "fact": op.fact} for op in out.state]
                dec_raw = out.decision.model_dump()
                session = session_store.apply_turn(
                    sid=session.session_id,
                    context=req.raw_context,
                    query=req.query,
                    state_ops=state_ops_raw,
                    fold=out.fold,
                    decision=dec_raw,
                    raw_tokens=result["raw_tokens"],
                    fold_tokens=result["fold_tokens"],
                    compression_ratio=result["compression_ratio"],
                    latency_ms=result["latency_ms"],
                )
                sid = session.session_id
                turn_num = session.turn_count
                active = list(session.active_facts)
                dropped = list(session.dropped_facts)

                yield f"event: session\ndata: {json.dumps({'session_id': sid, 'turn': turn_num, 'active_facts': active, 'dropped_facts': dropped}, ensure_ascii=False)}\n\n"

            result_data = {
                "output": out.model_dump(),
                "raw_tokens": result["raw_tokens"],
                "fold_tokens": result["fold_tokens"],
                "compression_ratio": result["compression_ratio"],
                "latency_ms": result["latency_ms"],
                "engine": result["engine"],
                "session_id": sid,
                "turn_number": turn_num,
                "active_facts": active,
                "dropped_facts": dropped,
            }
            yield f"event: result\ndata: {json.dumps(result_data, ensure_ascii=False)}\n\n"
            yield f"event: done\ndata: {json.dumps({'msg': 'done'})}\n\n"

        except Exception as e:
            yield f"event: error\ndata: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")


# ── Proxy ────────────────────────────────────────────────────────
from statefold.server.proxy import router as proxy_router
app.include_router(proxy_router)


if __name__ == "__main__":
    uvicorn.run(app, host=SERVER_HOST, port=SERVER_PORT)
