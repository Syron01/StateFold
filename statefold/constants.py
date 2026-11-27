"""StateFold runtime constants — Real AI engine with low-VRAM defaults."""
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

# ── Low-VRAM AI Engine Settings ──────────────────────────────────
# Modes:
#   low  -> ~650-850 MB VRAM (default: hybrid Vulkan + PLE/embd on CPU + Q4_0 KV + ngram spec)
#   zero -> 0 MB VRAM (pure CPU, -dev none -ngl 0)
#   fast -> ~2.0 GB VRAM (all layers GPU + PLE on CPU + Q4_0 KV + ngram spec)
VRAM_MODE = os.environ.get("STATEFOLD_VRAM_MODE", "low").lower()
LLAMA_CTX_SIZE = int(os.environ.get("STATEFOLD_CTX_SIZE", "4096"))
LLAMA_THREADS = int(
    os.environ.get("STATEFOLD_THREADS", str(min(10, max(4, (os.cpu_count() or 8) // 2))))
)

# ── System Prompt ────────────────────────────────────────────────
STATEFOLD_SYSTEM_PROMPT = (
    "You are StateFold, a universal AI context-folding, state-tracking, and routing engine.\n"
    "You handle ANY topic, ANY question, ANY domain, and ANY language.\n"
    "CRITICAL LANGUAGE RULE: Write EVERY string in 'fold' and 'state[].fact' strictly in the EXACT language of the user's QUERY (if query is Turkish, respond 100% in natural Turkish; if English, respond in English; etc.).\n"
    "Output ONLY one valid raw JSON object with 3 keys (no markdown fences, no extra prose):\n"
    '1. "state": minimal array of {"op": "DROP"|"ADD", "fact": "..."} capturing outdated/contradicted facts (DROP) and current/resolved facts (ADD).\n'
    '2. "fold": direct, accurate, contradiction-free answer/summary (1-4 concise sentences, <=90 words) that directly answers QUERY using exact numbers, names, IDs, paths, and resolved truth from context.\n'
    '3. "decision": {"route": "local_action"|"big_llm"|"abort", "tool": string|null, "args": object, "confidence": float 0..1}.\n'
    "   - local_action: ONLY when one of the provided Tools directly resolves the query (must set exact tool name and extracted args).\n"
    "   - big_llm: reasoning, coding, RP, math, analysis, or when no matching tool is provided.\n"
    "   - abort: empty/unanswerable context or benign no-op.\n"
    "Output ONLY raw JSON."
)
