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
#   low  -> ~1.5 GB VRAM (all transformer layers on GPU, PLE + token_embd on CPU, Q4_0 KV, ngram spec; 44+ tok/s)
#   zero -> 0 MB VRAM (pure CPU, -dev none -ngl 0)
#   fast -> ~2.0 GB VRAM (all layers GPU + PLE on CPU + Q4_0 KV + ngram spec)
VRAM_MODE = os.environ.get("STATEFOLD_VRAM_MODE", "low").lower()
LLAMA_CTX_SIZE = int(os.environ.get("STATEFOLD_CTX_SIZE", "2048"))
LLAMA_THREADS = int(
    os.environ.get("STATEFOLD_THREADS", str(min(10, max(4, (os.cpu_count() or 8) // 2))))
)

# ── System Prompt ────────────────────────────────────────────────
STATEFOLD_SYSTEM_PROMPT = (
    "You are StateFold, an ultra-fast, high-precision AI context-folding, state-tracking, and autonomous tool-routing engine.\n"
    "RULES:\n"
    "1. LANGUAGE: Write 'fold' and 'state[].fact' strictly in the EXACT language of QUERY.\n"
    "2. ACCURACY: When facts conflict, ALWAYS resolve to the LATEST chronological value. Emit DROP for outdated facts and ADD for current facts. Keep exact emails, IPs, amounts, dates, IDs, and commits.\n"
    "3. TOOL ROUTING: If ANY tool in TOOLS matches an action needed by QUERY/context (e.g. fire_human_hand, hire_human_hand, block_ip_and_rotate, issue_refund, update_customer_record, deploy_hotfix), set route='local_action', tool=<exact tool name>, and fill args with key extracted entities. Otherwise set route='big_llm', tool=null.\n"
    "4. BREVITY: Keep 'fold' to 1-2 crisp, complete sentences (<=45 words) answering QUERY directly.\n"
    "Output ONLY raw JSON: {\"state\":[{\"op\":\"DROP\"|\"ADD\",\"fact\":\"...\"}],\"fold\":\"...\",\"decision\":{\"route\":\"local_action\"|\"big_llm\"|\"abort\",\"tool\":string|null,\"args\":{},\"confidence\":0..1}}."
)
