"""StateFold sabit değerleri."""
from pathlib import Path

# ── Dizinler ─────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"
RUNTIME_DIR = PROJECT_ROOT / "chat_app" / "runtime"
RUNTIME_MODELS = RUNTIME_DIR / "models"
LLAMA_SERVER = RUNTIME_DIR / "bin" / "llama-server.exe"

# ── Model Hedefleri ──────────────────────────────────────────────
TARGET_VRAM_MB = 300
TARGET_TPS = 1000
MAX_FOLD_TOKENS = 1500
MAX_INPUT_TOKENS = 50_000

# ── Öğretmen Model ──────────────────────────────────────────────
TEACHER_GGUF = RUNTIME_MODELS / "dripfore-turboX.gguf"
TEACHER_HOST = "127.0.0.1"
TEACHER_PORT = 7861

# ── Öğrenci Model ───────────────────────────────────────────────
BASE_MODEL_DIR = MODELS_DIR / "gemma4-e4b-bf16"
STUDENT_RAW_DIR = MODELS_DIR / "statefold-student-raw"
STUDENT_SFT_DIR = MODELS_DIR / "statefold-v1-fp16"
STUDENT_GRPO_DIR = MODELS_DIR / "statefold-v1-grpo"
STUDENT_GGUF = RUNTIME_MODELS / "statefold-v1-q5_k.gguf"

# ── Mimari Hedef ─────────────────────────────────────────────────
PRUNE_TARGET_LAYERS = 10          # 42 → 10
PRUNE_SLERP_T = 0.35
VOCAB_TARGET = 16_384

# ── Eğitim ───────────────────────────────────────────────────────
SFT_EPOCHS = 6
SFT_LR = 2e-4
SFT_MAX_LENGTH = 4096
SFT_LORA_R = 32
SFT_LORA_ALPHA = 64
GRPO_STEPS = 40
GRPO_LR = 8e-6

# ── Veri ─────────────────────────────────────────────────────────
TRAIN_FILE = DATA_DIR / "statefold_train.jsonl"
EVAL_FILE = DATA_DIR / "statefold_eval.jsonl"
RAW_FILE = DATA_DIR / "statefold_raw.jsonl"
EVAL_RATIO = 0.15

DOMAINS = ["code", "support", "security", "finance", "document"]
SAMPLES_PER_DOMAIN = 200  # hedef: toplam 1000

# ── Tokenizer Özel Semboller ─────────────────────────────────────
SPECIAL_TOKENS = [
    "DROP", "ADD", "local_action", "big_llm", "abort",
    "state", "fold", "decision", "confidence", "tool", "args",
    "op", "fact", "route",
]

# ── System Prompt ────────────────────────────────────────────────
STATEFOLD_SYSTEM_PROMPT = (
    "You are StateFold, a specialized processing engine. You do NOT chat or explain.\n"
    "Given raw context and a query, produce ONLY a JSON object with exactly three keys:\n"
    '1. "state": array of {"op": "DROP"|"ADD", "fact": "..."} operations.\n'
    "   - DROP: a piece of information in the context that is outdated, contradicted, or superseded.\n"
    "   - ADD: a new or corrected piece of information that replaces or supplements the old.\n"
    '2. "fold": a dense, contradiction-free summary of the context (≤1500 tokens).\n'
    "   - Must preserve ALL critical facts, numbers, names, and relationships.\n"
    "   - Must resolve contradictions (keep the latest/correct version only).\n"
    "   - A large LLM reading ONLY this fold must reach the same correct answer as reading the full context.\n"
    '3. "decision": {"route": "local_action"|"big_llm"|"abort", "tool": "...", "args": {...}, "confidence": 0.0-1.0}\n'
    "   - local_action: the query can be resolved immediately with a tool call, no LLM needed.\n"
    "   - big_llm: the query requires reasoning; send the fold to a large LLM.\n"
    "   - abort: the context is insufficient or the query is unanswerable.\n\n"
    "Output ONLY the JSON object. No markdown, no explanation, no preamble."
)
