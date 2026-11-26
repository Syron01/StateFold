# GenText — Final Engineering & Benchmark Report

**Teacher:** DeepSeek V4.1 Flash 1017 (`deepseek/deepseek-v4.1-flash-1017`)  
**Quantization Policy:** Strictly **ZERO FP4** — Mixed `INT8` (Attn/Embed) + packed `INT6` (`group_size=64`, FFN) + `FP16` (Norms) in `quantize/gentext_quant.py` (`Q5_K_M`/`Q6_K` GGUF for Android).  
**Dataset:** `data/train.jsonl` (`172`), `data/eval.jsonl` (`31`) across `rp_minimal`, `normal_chat_minimal`, `logic_math`, `coding_bilingual` (`0` rejected).

---

## 1. GenText Model Family Summary

| Model | Base | Disk (Quant) | `eval_ppl` (BF16 / Quant) | Mean SQNR | PC GPU TPS (BF16 / Py-Quant) | Peak VRAM (BF16 / Quant) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **GenText-Nano (v2)** | `Qwen/Qwen3-0.6B` | `673.60 MB` | `16.84` / `17.09` | `36.97 dB` | — | — |
| **GenText-Lite (v11)** | `unsloth/gemma-2-2b-it` | `2744.60 MB` | `12.02` / `12.03` | `36.80 dB` | `25.73` / `2.68 TPS` | — |
| **GenText-Pro (v15)** | `Qwen/Qwen3-4B` | `3658.36 MB` | `6.39` / `6.47` | `36.50 dB` | `4.11` / `1.15 TPS` | `8477.23 MB` / `6182.12 MB` |

> **Note on PC TPS:** `1.15–2.68 TPS` on PC Quant is the pure-Python/PyTorch `QuantizedLinear` on-the-fly `INT6` dequantization simulation overhead. `4.11 TPS` on `Qwen3-4B` BF16 is due to CPU offloading when exceeding GPU VRAM.

---

## 2. Ablation History (`v1`–`v15`)

- **v1–v2 (`Qwen3-0.6B`, Nano):** Validated Mixed `INT8+INT6` (`36.97 dB` SQNR, `eval_ppl: 35.77 -> 16.84 BF16 / 17.09 Quant`).
- **v11 (`gemma-2-2b-it`, Lite):** `eval_ppl: 18.59 -> 12.02 BF16 / 12.03 Quant`, `25.73 TPS` BF16; passed TR RP, TR Normal Chat, EN RP, Code; failed non-CoT `logic_1`.
- **v12 (`Qwen3-4B` Base):** `eval_ppl: 13.53`, `5.73 TPS`; passed `logic_1` & `code_1` 100% with `<think>`.
- **v13 (`Qwen3-4B`, all categories, `r=16, lr=4e-5, 3 epochs`):** `eval_ppl: 5.45 BF16 / 5.54 Quant`; passed RP/Chat, failed `BF16 code_1` and `Quant logic_1`.
- **v14 (`Qwen3-4B`, `rp_minimal,normal_chat_minimal` only, `r=8, lr=2.5e-5, 2 epochs`):** `eval_ppl: 8.56 BF16 / 8.69 Quant`; preserved 100% `code_1` on both, but `r=8, 2 epochs` was too weak for RP style.
- **v15 (`Qwen3-4B`, `rp_minimal,normal_chat_minimal` only, `r=16, lr=4e-5, 3 epochs`, `target-modules attn`):** `train_loss: 2.4054`, `eval_loss: 2.2891`, `eval_ppl: 6.39 BF16 / 6.47 Quant`. **5/5 quality gates PASSED on BOTH BF16 and Mixed INT8+INT6.**

---

## 3. GenText-v15 Quality Gate Results (5/5 PASS on Both BF16 & Mixed INT8+INT6)

### Gate 1: `tr_roleplay_1` (Turkish Roleplay)
- **BF16 (41 tok, 5.36 TPS):**
  ```text
  *çanta taşıyarak bir yoldan geçer, gözlerini sana dikmez*
  "Kurtulurum, ama seni düşünmekten kaçınmazım."
  ```
- **Mixed INT8+INT6 (28 tok, 1.68 TPS):**
  ```text
  *kapıda durdu*
  "Merak etmene gerek yok. Seni düşünmekten başka bir şey yok."
  ```

### Gate 2: `tr_normal_chat_1` (Turkish Normal Chat — Zero `*eylem*`)
- **BF16 (45 tok, 6.05 TPS):**
  > yeni projeye başlamak için başlangıçta plan yapmak ve küçük adımlar atmak önemlidir. plan yapmak için hangi adımları düşünüyorsun?
- **Mixed INT8+INT6 (71 tok, 1.69 TPS):**
  > yeni projeye başlamak için başlangıçta plan yapmak ve küçük adımlar atmak önemlidir. plan yapmakla başlayabilirsin, ardından adım adım ilerleyebilirsin. sen ne tür bir proje olduğunu belirtirsen, daha net bir öneride bulunabilirim.

### Gate 3: `en_roleplay_1` (English Roleplay)
- **BF16 (31 tok, 6.07 TPS) & Mixed INT8+INT6 (31 tok, 1.68 TPS):**
  ```text
  *pauses, then steps into a shallow snowdrift, watching it swirl around his boots*

  "you don't have to carry it alone."
  ```

### Gate 4: `logic_1` (Logic & Reasoning with `<think>`)
- **BF16 (812 tok, 4.06 TPS):** PASS — `"Karışık" = Elma`, `"Elma" = Portakal`, `"Portakal" = Karışık`.
- **Mixed INT8+INT6 (1978 tok, 1.51 TPS):** PASS — `Elma kutusu → Portakal`, `Portakal kutusu → Karışık`, `Karışık kutusu → Elma`.

### Gate 5: `code_1` (Python `is_balanced` + Complexity with `<think>`)
- **BF16 (973 tok, 4.01 TPS):** PASS — Exact `O(n)` time / `O(n)` space stack implementation.
- **Mixed INT8+INT6 (1742 tok, 0.89 TPS):** PASS — Exact `O(n)` time / `O(n)` space stack implementation.

---

## 4. Android Deployment Status (`mobile/android_bench.sh`)
- **Target:** `60 TPS` on-device via `llama.cpp` (`Q5_K_M`/`Q6_K` GGUF).
- **Measured Status:** **Unmeasured** on this host — no `adb` Android device or `llama-cli` binary is connected, so real on-device TPS, battery drain, and thermal throttling remain to be measured on target hardware.
