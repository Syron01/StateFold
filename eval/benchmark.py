"""
GenText Comprehensive Benchmark & Verification Suite.
Compares Base Student (Qwen3-0.6B) vs GenText v1 (BF16) vs GenText v1 (Mixed INT8/INT6, NO FP4)
on disk size, peak VRAM/RAM, TTFT, throughput (tokens/sec), held-out eval perplexity,
and bilingual roleplay + logic/math + coding generation quality.
"""
import argparse
import gc
import json
import math
import os
import time
from pathlib import Path

import psutil
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from quantize.gentext_quant import load_quantized_model


BENCH_PROMPTS = [
    {
        "id": "tr_roleplay_1",
        "category": "tr_roleplay",
        "system": "Sen Eftalya'sın; mesafeli ama meraklı bir üniversite öğrencisisin. Roleplay modundasın: kısa *eylem* satırları ve altında \"diyalog\" kullan. Sade, doğal ve minimal yaz.",
        "user": "kurtulurum ben merak etme",
    },
    {
        "id": "tr_normal_chat_1",
        "category": "tr_normal_chat",
        "system": "Sen GenText'sin. Normal sohbet modundasın; kesinlikle *eylem* veya rol yapma betimlemesi yazma. Sade, minimal ve doğal Türkçe konuş.",
        "user": "bugün biraz yorgunum ama yeni projeye başlamam lazım, nereden başlayayım sence?",
    },
    {
        "id": "en_roleplay_1",
        "category": "en_roleplay",
        "system": "You are Milo, quiet and observant, walking beside the user in the snow. Roleplay mode: short *action* beats followed by \"dialogue\". Keep it minimal and vivid.",
        "user": "i don't know, life feels heavy lately..",
    },
    {
        "id": "logic_1",
        "category": "logic",
        "system": "Sen mantıksal tutarlılığı yüksek bir asistansın. Kısa, net ve çelişkisiz düşünerek cevap ver.",
        "user": "Üç kutu var: Elma, Portakal, Karışık. Hepsinin etiketi YANLIŞ. Sadece 'Karışık' etiketli kutudan bir meyve çekiyorsun ve Elma çıkıyor. Tüm kutuların gerçek içeriğini adım adım kanıtla.",
    },
    {
        "id": "code_1",
        "category": "coding",
        "system": "You are a concise expert programmer.",
        "user": "Write a Python function `is_balanced(s: str) -> bool` that checks balanced `()[]{}` brackets in O(n) time, and explain its time/space complexity in 2 sentences.",
    },
]


def render_chat(
    tokenizer,
    messages: list[dict],
    add_generation_prompt: bool,
    enable_thinking: bool = False,
) -> str:
    """Render chat messages, handling tokenizers without enable_thinking or system role."""
    try:
        return tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=add_generation_prompt,
            enable_thinking=enable_thinking,
        )
    except TypeError:
        try:
            return tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=add_generation_prompt
            )
        except Exception:
            pass
    except Exception:
        pass

    folded = []
    sys_buf = []
    for m in messages:
        if m["role"] == "system":
            sys_buf.append(m["content"])
        elif m["role"] == "user" and sys_buf:
            folded.append({"role": "user", "content": "\n\n".join(sys_buf) + "\n\n" + m["content"]})
            sys_buf.clear()
        else:
            folded.append(m)
    if sys_buf and not folded:
        folded = [{"role": "user", "content": "\n\n".join(sys_buf)}]
    return tokenizer.apply_chat_template(
        folded, tokenize=False, add_generation_prompt=add_generation_prompt
    )


def dir_size_mb(path: Path) -> float:
    if not path.exists():
        return 0.0
    return round(sum(f.stat().st_size for f in path.rglob("*") if f.is_file()) / (1024 * 1024), 2)


def measure_eval_loss(model, tokenizer, eval_path: Path) -> float | None:
    if not eval_path.exists():
        return None
    lines = [json.loads(l) for l in eval_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines:
        return None
    losses = []
    with torch.no_grad():
        for item in lines[:12]:
            text = render_chat(tokenizer, item["messages"], add_generation_prompt=False)
            enc = tokenizer(
                text, return_tensors="pt", truncation=True, max_length=1024, add_special_tokens=False
            ).to(model.device)
            out = model(**enc, labels=enc["input_ids"])
            losses.append(float(out.loss.item()))
    mean_loss = sum(losses) / len(losses)
    return round(mean_loss, 4)


def run_model_bench(
    label: str,
    loader_fn,
    artifact_dir: Path | None,
    eval_path: Path,
    hybrid_thinking: bool = False,
):
    gc.collect()
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats()
    proc = psutil.Process(os.getpid())
    ram_before = proc.memory_info().rss / (1024 * 1024)

    t_load = time.time()
    model, tokenizer = loader_fn()
    load_sec = round(time.time() - t_load, 2)

    ram_after = proc.memory_info().rss / (1024 * 1024)
    vram_peak = round(torch.cuda.max_memory_allocated() / (1024 * 1024), 2)

    eval_loss = measure_eval_loss(model, tokenizer, eval_path)
    ppl = round(math.exp(min(eval_loss, 20.0)), 2) if eval_loss is not None else None

    samples = []
    total_gen_tokens = 0
    total_gen_sec = 0.0

    with torch.no_grad():
        for p in BENCH_PROMPTS:
            msgs = [
                {"role": "system", "content": p["system"]},
                {"role": "user", "content": p["user"]},
            ]
            use_think = hybrid_thinking and p["category"] in ("logic", "coding")
            prompt_text = render_chat(
                tokenizer, msgs, add_generation_prompt=True, enable_thinking=use_think
            )
            inp = tokenizer(prompt_text, return_tensors="pt", add_special_tokens=False).to(model.device)
            torch.cuda.synchronize()
            t0 = time.perf_counter()
            if use_think:
                gen_kwargs = {
                    "max_new_tokens": 2560,
                    "do_sample": True,
                    "temperature": 0.6,
                    "top_p": 0.95,
                    "top_k": 20,
                    "repetition_penalty": 1.05,
                }
            elif p["category"] == "coding":
                gen_kwargs = {
                    "max_new_tokens": 220,
                    "do_sample": False,
                    "repetition_penalty": 1.05,
                }
            elif p["category"] == "logic":
                gen_kwargs = {
                    "max_new_tokens": 220,
                    "do_sample": False,
                    "repetition_penalty": 1.1,
                    "no_repeat_ngram_size": 5,
                }
            else:
                gen_kwargs = {
                    "max_new_tokens": 180,
                    "do_sample": True,
                    "temperature": 0.7,
                    "top_p": 0.8,
                    "top_k": 20,
                }
            torch.manual_seed(42)
            out = model.generate(
                **inp,
                **gen_kwargs,
                pad_token_id=tokenizer.eos_token_id,
            )
            torch.cuda.synchronize()
            dt = time.perf_counter() - t0
            new_tokens = out.shape[1] - inp["input_ids"].shape[1]
            total_gen_tokens += new_tokens
            total_gen_sec += dt
            resp = tokenizer.decode(out[0][inp["input_ids"].shape[1]:], skip_special_tokens=True).strip()
            samples.append({
                "id": p["id"],
                "category": p["category"],
                "tokens": int(new_tokens),
                "tps": round(new_tokens / max(dt, 1e-6), 2),
                "response": resp,
            })

    vram_peak = round(torch.cuda.max_memory_allocated() / (1024 * 1024), 2)
    tps = round(total_gen_tokens / max(total_gen_sec, 1e-6), 2)
    disk_mb = dir_size_mb(artifact_dir) if artifact_dir else None

    res = {
        "model": label,
        "disk_mb": disk_mb,
        "load_sec": load_sec,
        "ram_delta_mb": round(max(0.0, ram_after - ram_before), 2),
        "peak_vram_mb": vram_peak,
        "eval_loss": eval_loss,
        "eval_ppl": ppl,
        "avg_tps_gpu": tps,
        "samples": samples,
    }

    print(f"[bench] Done: {label} | ppl={ppl} | tps={tps} | vram={vram_peak}MB", flush=True)
    del model
    gc.collect()
    torch.cuda.empty_cache()
    return res


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-model", default="Qwen/Qwen3-0.6B")
    parser.add_argument("--fp16-dir", default="models/gentext-v2-fp16")
    parser.add_argument("--quant-dir", default="models/gentext-v2-q6")
    parser.add_argument("--eval-file", default="data/eval.jsonl")
    parser.add_argument("--output-file", default="reports/benchmark_results_v2.json")
    parser.add_argument("--version-label", default="GenText-v2")
    parser.add_argument("--hybrid-thinking", action="store_true")
    parser.add_argument("--device-map", default="cuda")
    parser.add_argument("--skip-base", action="store_true")
    args = parser.parse_args()

    eval_path = Path(args.eval_file)
    results = []
    load_kw = {"dtype": torch.bfloat16, "device_map": args.device_map}
    if args.device_map == "auto":
        load_kw["max_memory"] = {0: "7000MiB", "cpu": "24GiB"}

    if not args.skip_base:
        results.append(
            run_model_bench(
                f"Base {args.base_model} (BF16)",
                lambda: (
                    AutoModelForCausalLM.from_pretrained(args.base_model, **load_kw).eval(),
                    AutoTokenizer.from_pretrained(args.base_model),
                ),
                None,
                eval_path,
                hybrid_thinking=args.hybrid_thinking,
            )
        )

    if Path(args.fp16_dir).exists():
        results.append(
            run_model_bench(
                f"{args.version_label} (BF16 Distilled)",
                lambda: (
                    AutoModelForCausalLM.from_pretrained(args.fp16_dir, **load_kw).eval(),
                    AutoTokenizer.from_pretrained(args.fp16_dir),
                ),
                Path(args.fp16_dir),
                eval_path,
                hybrid_thinking=args.hybrid_thinking,
            )
        )

    if Path(args.quant_dir).exists():
        results.append(
            run_model_bench(
                f"{args.version_label} (Mixed INT8+INT6, No FP4)",
                lambda: load_quantized_model(Path(args.quant_dir), device="cuda"),
                Path(args.quant_dir),
                eval_path,
                hybrid_thinking=args.hybrid_thinking,
            )
        )

    out_path = Path(args.output_file)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    compact = [{k: v for k, v in r.items() if k != "samples"} for r in results]
    print(json.dumps(compact, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
