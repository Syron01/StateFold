"""StateFold runtime constants — Real AI engine with low-VRAM high-speed defaults."""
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

# ── Low-VRAM High-Speed AI Engine Settings ───────────────────────
# Modes:
#   low  -> ~1.3 GB VRAM (all transformer layers on GPU, PLE + token_embd on CPU, Q4_0 KV, ngram spec)
#   zero -> 0 MB VRAM (pure CPU, -dev none -ngl 0)
#   fast -> ~2.0 GB VRAM (all layers GPU + PLE on CPU + Q4_0 KV + ngram spec)
VRAM_MODE = os.environ.get("STATEFOLD_VRAM_MODE", "low").lower()
LLAMA_CTX_SIZE = int(os.environ.get("STATEFOLD_CTX_SIZE", "2048"))
LLAMA_THREADS = int(
    os.environ.get("STATEFOLD_THREADS", str(min(10, max(4, (os.cpu_count() or 8) // 2))))
)

# ── System Prompt ────────────────────────────────────────────────
STATEFOLD_SYSTEM_PROMPT = (
    "You are StateFold, an ultra-accurate AI context-folding, state-tracking, and autonomous decision engine.\n"
    "Handle ANY domain, ANY question, and ANY language.\n"
    "LANGUAGE RULE: Write 'fold' and 'state[].fact' in the EXACT language of QUERY.\n"
    "ACCURACY RULE: When context has conflicting or updated facts, ALWAYS resolve to the LATEST chronological truth, DROP the superseded fact, and ADD the current fact. Preserve exact numbers, names, emails, IPs, IDs, amounts, dates, and commits.\n"
    "Output ONLY raw JSON with 3 keys:\n"
    '1. "state": concise list of {"op":"DROP"|"ADD","fact":"..."} for superseded (DROP) and current (ADD) facts.\n'
    '2. "fold": direct, complete, contradiction-free answer to QUERY (1-3 crisp sentences, <=80 words) with exact values.\n'
    '3. "decision": {"route":"local_action"|"big_llm"|"abort","tool":string|null,"args":object,"confidence":float 0..1}.\n'
    "   - local_action ONLY when a provided tool in TOOLS directly executes the required action (set exact tool name and args).\n"
    "   - big_llm for analysis, Q&A, coding, math, or when no tool is needed.\n"
    "   - abort only if context is empty or unanswerable."
)
