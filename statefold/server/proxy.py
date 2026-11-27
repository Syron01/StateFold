"""
OpenAI-compatible Middleware Proxy.
Folds long message histories through StateFold before forwarding to upstream LLM.
"""
import os
import httpx
from fastapi import APIRouter, HTTPException, Request

from statefold.constants import LLAMA_HOST, LLAMA_PORT
from statefold.schema import StateFoldInput

router = APIRouter()
UPSTREAM_BASE = os.environ.get("STATEFOLD_UPSTREAM_URL", f"http://{LLAMA_HOST}:{LLAMA_PORT}")


@router.post("/v1/chat/completions")
async def chat_completions_proxy(req: Request):
    body = await req.json()
    messages = body.get("messages", [])
    if not messages:
        raise HTTPException(status_code=400, detail="messages required")

    # Compress prior turns if context is substantial (> 1200 chars)
    total_chars = sum(len(str(m.get("content", ""))) for m in messages[:-1])
    if len(messages) > 2 and total_chars > 1200:
        from statefold.server.app import run_statefold

        raw_ctx = "\n".join(f"{m.get('role', 'user').upper()}: {m.get('content', '')}" for m in messages[:-1])
        query = str(messages[-1].get("content", ""))
        sf = await run_statefold(StateFoldInput(raw_context=raw_ctx, query=query, domain="chat"))
        sf_out = sf["output"]
        if sf_out.decision.route == "abort":
            return {
                "id": "statefold-abort",
                "object": "chat.completion",
                "choices": [{
                    "index": 0,
                    "message": {"role": "assistant", "content": f"[StateFold Abort] {sf_out.fold}"},
                    "finish_reason": "stop",
                }],
                "statefold": {
                    "output": sf_out.model_dump(),
                    "raw_tokens": sf["raw_tokens"],
                    "fold_tokens": sf["fold_tokens"],
                    "compression_ratio": sf["compression_ratio"],
                    "latency_ms": sf["latency_ms"],
                },
            }
        messages = [
            {"role": "system", "content": f"[StateFold Context | {sf['raw_tokens']}->{sf['fold_tokens']} tok]\n{sf_out.fold}"},
            messages[-1],
        ]
        body["messages"] = messages

    async with httpx.AsyncClient(timeout=120.0) as client:
        resp = await client.post(f"{UPSTREAM_BASE}/v1/chat/completions", json=body)
        return resp.json()
