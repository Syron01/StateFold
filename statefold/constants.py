"""StateFold sabit değerleri ve mimari yapılandırması."""
from pathlib import Path

# ── Dizinler ─────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"
RUNTIME_DIR = PROJECT_ROOT / "chat_app" / "runtime"
RUNTIME_MODELS = RUNTIME_DIR / "models"
LLAMA_SERVER = RUNTIME_DIR / "bin" / "llama-server.exe"
LLAMA_QUANTIZE = RUNTIME_DIR / "bin" / "llama-quantize.exe"
LLAMA_BENCH = RUNTIME_DIR / "bin" / "llama-bench.exe"
CONVERT_HF_TO_GGUF = RUNTIME_DIR / "convert_hf_to_gguf.py"

# ── Model Hedefleri ──────────────────────────────────────────────
TARGET_VRAM_MB = 300
TARGET_TPS = 1000
MAX_FOLD_TOKENS = 1500
MAX_INPUT_TOKENS = 50_000

# ── Öğretmen Model (Dripfore-TurboX) ────────────────────────────
TEACHER_GGUF = RUNTIME_MODELS / "dripfore-turboX.gguf"
TEACHER_HOST = "127.0.0.1"
TEACHER_PORT = 7861

# ── Öğrenci Model (Gemma-4 E4B Budanmış Nano ~270M) ─────────────
BASE_MODEL_DIR = MODELS_DIR / "gemma4-e4b-bf16"
TOKENIZER_16K_DIR = PROJECT_ROOT / "statefold" / "tokenizer" / "statefold_16k"
STUDENT_RAW_DIR = MODELS_DIR / "statefold-student-raw"
STUDENT_SFT_DIR = MODELS_DIR / "statefold-v1-fp16"
STUDENT_GRPO_DIR = MODELS_DIR / "statefold-v1-grpo"
STUDENT_QUANT_DIR = MODELS_DIR / "statefold-v1-q6"
STUDENT_F16_GGUF = MODELS_DIR / "statefold-v1-f16.gguf"
STUDENT_Q8_GGUF = RUNTIME_MODELS / "statefold-v1-q8_0.gguf"
STUDENT_Q5_GGUF = RUNTIME_MODELS / "statefold-v1-q5_k_m.gguf"
STUDENT_GGUF = STUDENT_Q5_GGUF

# ── Mimari Hedef (Gemma-4 Yapısı Korunur: Gemma4ForCausalLM) ────
PRUNE_TARGET_LAYERS = 12          # 42 → 12 (10 sliding + 2 full)
PRUNE_HIDDEN_SIZE = 1280          # 2560 → 1280
PRUNE_INTERMEDIATE_SIZE = 3584    # 10240 → 3584
PRUNE_NUM_HEADS = 4               # 8 → 4 (head_dim=256 korunur)
PRUNE_NUM_KV_HEADS = 2            # 2 → 2
PRUNE_PLE_SIZE = 128              # 256 → 128
PRUNE_SLERP_T = 0.35
VOCAB_TARGET = 16_384             # 262,144 → 16,384

# ── Eğitim ───────────────────────────────────────────────────────
SFT_EPOCHS = 5
SFT_LR = 3e-4
SFT_MAX_LENGTH = 2048
SFT_LORA_R = 32
SFT_LORA_ALPHA = 64
GRPO_STEPS = 30
GRPO_LR = 5e-6

# ── Veri (Evrensel 12 Kategori) ──────────────────────────────────
RAW_FILE = DATA_DIR / "statefold_raw.jsonl"
TRAIN_FILE = DATA_DIR / "statefold_train.jsonl"
EVAL_FILE = DATA_DIR / "statefold_eval.jsonl"
EVAL_RATIO = 0.15

DOMAINS = [
    "code",
    "support",
    "security",
    "finance",
    "document",
    "roleplay",
    "chat",
    "math_logic",
    "devops_infra",
    "erp_crm_hr",
    "edge_iot",
    "adversarial_long",
]
SAMPLES_PER_DOMAIN = 60  # 12 × 60 = 720 ham + noise augmentation = ~1100+ örnek

# ── Tokenizer Özel Semboller ─────────────────────────────────────
SPECIAL_TOKENS = [
    "DROP", "ADD", "ROUTE", "local_action", "big_llm", "abort",
    "state", "fold", "decision", "confidence", "tool", "args",
    "op", "fact", "route", "domain", "query",
]

# ── System Prompt ────────────────────────────────────────────────
STATEFOLD_SYSTEM_PROMPT = (
    "You are StateFold, an ultra-fast single-pass context folding, state tracking, and routing engine. "
    "You operate across ALL domains (code, roleplay memory, chat, math/logic, finance, legal, security, DevOps, ERP, IoT, documents).\n"
    "Given raw context and a query, output ONLY one valid JSON object with exactly three keys:\n"
    '1. "state": array of {"op": "DROP"|"ADD", "fact": "..."} operations.\n'
    "   - DROP: outdated, superseded, or contradicted facts.\n"
    "   - ADD: current, newly established, or corrected facts.\n"
    '2. "fold": dense, contradiction-free summary (<=1500 tokens, usually 30-250 words) in the primary language of the context/query.\n'
    "   - Preserve ALL exact numbers, entities, symbols, file paths, line numbers, constraints, and active state.\n"
    "   - Resolve every contradiction so a downstream LLM reading ONLY this fold reaches the exact same answer.\n"
    '3. "decision": {"route": "local_action"|"big_llm"|"abort", "tool": string|null, "args": object, "confidence": float 0..1}.\n'
    "   - local_action: deterministic tool call resolves it immediately with zero LLM cost (must set non-empty tool).\n"
    "   - big_llm: open-ended reasoning, coding, math proof, creative writing, RP, or complex analysis.\n"
    "   - abort: insufficient/missing context, unanswerable query, or benign heartbeat needing no action.\n"
    "Output ONLY raw JSON. No markdown fences, no commentary."
)
