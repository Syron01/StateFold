"""
Phase 8: StateFold FastAPI Runtime Server (Port 7870).
Backend: TurboX teacher model at :7861 (Option A — high-quality mode).
Features: Multi-turn session engine, streaming SSE, OpenAI-compatible proxy.
"""
import asyncio
import json
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Optional

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import STATEFOLD_SYSTEM_PROMPT, STUDENT_Q5_GGUF
from statefold.schema import (
    StateFoldInput,
    StateFoldOutput,
    estimate_tokens,
    extract_json_from_text,
    format_user_prompt,
    validate_output,
)
from statefold.server.sessions import store as session_store

# ── Backend Config ───────────────────────────────────────────────
# Option A: TurboX teacher model at :7861
LLAMA_BACKEND_PORT = 7861
LLAMA_BACKEND_URL = f"http://127.0.0.1:{LLAMA_BACKEND_PORT}"
BACKEND_MODEL_NAME = "dripfore-turboX (teacher)"


def _ensure_llama_running():
    """Check TurboX is reachable."""
    try:
        r = httpx.get(f"{LLAMA_BACKEND_URL}/health", timeout=3.0)
        if r.status_code == 200:
            return
    except Exception as e:
        raise RuntimeError(
            f"TurboX backend (:7861) is not reachable: {e}\n"
            "Lütfen Dripfore-TurboX'i çalıştır: llama-server -m dripfore-turboX.gguf --port 7861"
        )


@asynccontextmanager
async def lifespan(app: FastAPI):
    _ensure_llama_running()
    yield


app = FastAPI(title="StateFold Engine", version="0.2.0", lifespan=lifespan)


# ── Response Models ──────────────────────────────────────────────
class StateFoldResponse(BaseModel):
    output: StateFoldOutput
    raw_tokens: int
    fold_tokens: int
    compression_ratio: float
    latency_ms: float
    session_id: Optional[str] = None
    turn_number: Optional[int] = None
    active_facts: Optional[list] = None
    dropped_facts: Optional[list] = None


class MultiTurnRequest(BaseModel):
    raw_context: str
    query: str
    domain: str = "general"
    tools: list[str] = []
    session_id: Optional[str] = None  # None = tek sefer, "new" = yeni oturum, "abc123" = mevcut


# ── Core Engine ──────────────────────────────────────────────────
async def run_statefold(inp: StateFoldInput) -> dict:
    """StateFold çağrısı yap, raw sonuç döndür."""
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
            "response_format": {
                "type": "json_schema",
                "json_schema": {"name": "statefold", "strict": True, "schema": schema},
            },
            "cache_prompt": True,
        }
        async with httpx.AsyncClient(timeout=120.0) as client:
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
        out = StateFoldOutput(
            state=[],
            fold=inp.raw_context[:800],
            decision={"route": "big_llm", "tool": None, "args": {}, "confidence": 0.5,
                       "reason": f"fallback:{last_err}"},
        )

    raw_tok = estimate_tokens(inp.raw_context)
    fold_tok = estimate_tokens(out.fold)
    ratio = round(raw_tok / max(1, fold_tok), 2)
    latency = round((time.perf_counter() - t0) * 1000, 2)

    return {
        "output": out,
        "raw_tokens": raw_tok,
        "fold_tokens": fold_tok,
        "compression_ratio": ratio,
        "latency_ms": latency,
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
        "model": BACKEND_MODEL_NAME,
        "backend": LLAMA_BACKEND_URL,
        "version": "0.2.0",
        "features": ["multi-turn", "session", "streaming", "contradiction-resolution"],
        "active_sessions": len(session_store.list_sessions()),
    }


@app.post("/v1/statefold", response_model=StateFoldResponse)
async def statefold_endpoint(req: MultiTurnRequest):
    """
    Ana StateFold endpoint'i — multi-turn session destekli.
    session_id: null → tek sefer | "new" → yeni oturum | "abc123" → mevcut oturum
    """
    try:
        session = None
        current_state = []

        # Session yönetimi
        if req.session_id == "new":
            session = session_store.create()
        elif req.session_id and req.session_id != "new":
            session = session_store.get(req.session_id)
            if session is None:
                raise HTTPException(status_code=404, detail=f"Session '{req.session_id}' not found")
            current_state = list(session.active_facts)

        # StateFold input oluştur
        inp = StateFoldInput(
            raw_context=req.raw_context,
            query=req.query,
            domain=req.domain,
            tools=req.tools,
            current_state=current_state,
        )

        result = await run_statefold(inp)
        out = result["output"]

        # Session güncelle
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
    """Aktif oturumları listele."""
    return {"sessions": session_store.list_sessions()}


@app.get("/v1/sessions/{session_id}")
async def get_session(session_id: str):
    """Belirli bir oturumun detaylarını getir."""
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
    """
    Streaming SSE endpoint — UI için gerçek zamanlı sonuç.
    event: status  → durum mesajı
    event: result  → final JSON
    event: session → session durumu
    event: done    → tamamlandı
    """
    async def generate():
        try:
            yield f"event: status\ndata: {json.dumps({'msg': 'İşleniyor...', 'phase': 'start'})}\n\n"
            await asyncio.sleep(0.05)

            # Session hazırla
            session = None
            current_state = []
            if req.session_id == "new":
                session = session_store.create()
                yield f"event: status\ndata: {json.dumps({'msg': f'Yeni oturum: {session.session_id}', 'phase': 'session'})}\n\n"
            elif req.session_id:
                session = session_store.get(req.session_id)
                if session:
                    current_state = list(session.active_facts)
                    yield f"event: status\ndata: {json.dumps({'msg': f'Oturum devam: Tur {session.turn_count + 1}', 'phase': 'session'})}\n\n"

            yield f"event: status\ndata: {json.dumps({'msg': 'Model çalışıyor...', 'phase': 'inference'})}\n\n"

            inp = StateFoldInput(
                raw_context=req.raw_context,
                query=req.query,
                domain=req.domain,
                tools=req.tools,
                current_state=current_state,
            )
            result = await run_statefold(inp)
            out = result["output"]

            # Session güncelle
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

            # Result
            result_data = {
                "output": out.model_dump(),
                "raw_tokens": result["raw_tokens"],
                "fold_tokens": result["fold_tokens"],
                "compression_ratio": result["compression_ratio"],
                "latency_ms": result["latency_ms"],
                "session_id": sid,
                "turn_number": turn_num,
                "active_facts": active,
                "dropped_facts": dropped,
            }
            yield f"event: result\ndata: {json.dumps(result_data, ensure_ascii=False)}\n\n"
            yield f"event: done\ndata: {json.dumps({'msg': 'Tamamlandı'})}\n\n"

        except Exception as e:
            yield f"event: error\ndata: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")


# ── Proxy ────────────────────────────────────────────────────────
from statefold.server.proxy import router as proxy_router
app.include_router(proxy_router)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=7870)
