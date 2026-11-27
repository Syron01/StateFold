"""StateFold runtime constants and low-VRAM configuration."""
import os
from pathlib import Path

# ── Paths ────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RUNTIME_DIR = PROJECT_ROOT / "runtime"
RUNTIME_BIN = RUNTIME_DIR / "bin"
RUNTIME_MODELS = RUNTIME_DIR / "models"
LLAMA_SERVER = RUNTIME_BIN / "llama-server.exe"
MODEL_GGUF = RUNTIME_MODELS / "dripfore-turboX-q3km.gguf"
MODEL_NAME = "dripfore-turboX-q3km"

# ── Network ──────────────────────────────────────────────────────
SERVER_HOST = os.environ.get("STATEFOLD_HOST", "127.0.0.1")
SERVER_PORT = int(os.environ.get("STATEFOLD_PORT", "7870"))
LLAMA_HOST = "127.0.0.1"
LLAMA_PORT = int(os.environ.get("STATEFOLD_LLAMA_PORT", "7861"))

# ── Low-VRAM Engine Defaults ─────────────────────────────────────
# Modes:
#   zero -> 0 MB VRAM (pure CPU, -dev none -ngl 0) [default]
#   low  -> ~400-500 MB VRAM (hybrid -ngl 8 + PLE/embd on CPU + Q4_0 KV)
#   gpu  -> ~2.2 GB VRAM (GPU -ngl 99 + PLE on CPU + Q4_0 KV)
VRAM_MODE = os.environ.get("STATEFOLD_VRAM_MODE", "zero").lower()
LLAMA_CTX_SIZE = int(os.environ.get("STATEFOLD_CTX_SIZE", "4096"))
LLAMA_THREADS = int(
    os.environ.get("STATEFOLD_THREADS", str(min(12, max(4, (os.cpu_count() or 8) // 2))))
)

# ── System Prompt ────────────────────────────────────────────────
STATEFOLD_SYSTEM_PROMPT = (
    "You are StateFold, a single-pass context folding, state tracking, and routing engine.\n"
    "Given raw_context and query, output ONLY one compact raw JSON object with 3 keys:\n"
    '1. "state": minimal array of {"op": "DROP"|"ADD", "fact": "..."} (1 concise fact per change, no redundant narration).\n'
    "   - DROP: outdated/contradicted facts.\n"
    "   - ADD: current/corrected canonical facts.\n"
    '2. "fold": ultra-concise, contradiction-free summary (1-3 short sentences, <=60 words, ALWAYS shorter than raw_context) in the EXACT language of context/query. Keep exact numbers, IDs, paths, and resolved truth.\n'
    '3. "decision": {"route": "local_action"|"big_llm"|"abort", "tool": string|null, "args": object, "confidence": float 0..1}.\n'
    "   - local_action: ONLY when a provided tool in Tools directly resolves it (must set non-empty tool).\n"
    "   - big_llm: reasoning, coding, RP, math, or no matching tool.\n"
    "   - abort: missing/unanswerable context or no-op.\n"
    "Output ONLY raw JSON. No markdown, no commentary."
)
