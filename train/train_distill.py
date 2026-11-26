"""
GenText Multi-Stage Knowledge Distillation Trainer.
Fine-tunes Qwen/Qwen3-0.6B on curated DeepSeek V4.1 Flash 1017 teacher trajectories
using LoRA/DoRA (all linear projections) with assistant-only loss masking,
then merges the adapter cleanly into models/gentext-v1-fp16.
"""
import argparse
import gc
import json
import math
import re
import shutil
import time
from pathlib import Path

import torch
from datasets import Dataset
from peft import LoraConfig, PeftModel, TaskType, get_peft_model, prepare_model_for_kbit_training
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    BitsAndBytesConfig,
    Trainer,
    TrainingArguments,
)


def load_jsonl(path: Path) -> list[dict]:
    items = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            items.append(json.loads(line))
    return items


def render_chat(tokenizer, messages: list[dict], add_generation_prompt: bool) -> str:
    """Render chat messages, handling tokenizers without enable_thinking or system role."""
    try:
        rendered = tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=add_generation_prompt, enable_thinking=False
        )
        if not add_generation_prompt and "<|im_start|>assistant\n" in rendered:
            rendered = re.sub(
                r"<\|im_start\|>assistant\n(?!<think>)",
                "<|im_start|>assistant\n<think>\n\n</think>\n\n",
                rendered,
            )
        return rendered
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


def tokenize_conversation(example: dict, tokenizer, max_length: int) -> dict:
    """Build input_ids and labels with loss computed ONLY on assistant turns."""
    messages = example["messages"]
    full_text = render_chat(tokenizer, messages, add_generation_prompt=False)

    enc = tokenizer(
        full_text,
        truncation=True,
        max_length=max_length,
        add_special_tokens=False,
        return_offsets_mapping=True,
    )
    full_ids = enc["input_ids"]
    offsets = enc["offset_mapping"]
    labels = [-100] * len(full_ids)

    cursor = 0
    for msg in messages:
        content = msg["content"]
        pos = full_text.find(content, cursor)
        if pos == -1:
            if msg["role"] == "system":
                continue
            break
        end_pos = pos + len(content)
        if msg["role"] == "assistant":
            for eos_tag in ("<|im_end|>", "<end_of_turn>", "<|eot_id|>"):
                if full_text.startswith(eos_tag, end_pos):
                    end_pos += len(eos_tag)
                    break
            for i, (tok_s, tok_e) in enumerate(offsets):
                if tok_e > tok_s and tok_e > pos and tok_s < end_pos:
                    labels[i] = full_ids[i]
        cursor = end_pos

    if all(x == -100 for x in labels) and len(full_ids) > 4:
        labels = full_ids.copy()

    return {
        "input_ids": full_ids,
        "attention_mask": [1] * len(full_ids),
        "labels": labels,
    }


class PadCollator:
    def __init__(self, pad_token_id: int):
        self.pad_token_id = pad_token_id

    def __call__(self, features: list[dict]) -> dict[str, torch.Tensor]:
        max_len = max(len(f["input_ids"]) for f in features)
        input_ids, attention_mask, labels = [], [], []
        for f in features:
            pad_n = max_len - len(f["input_ids"])
            input_ids.append(f["input_ids"] + [self.pad_token_id] * pad_n)
            attention_mask.append(f["attention_mask"] + [0] * pad_n)
            labels.append(f["labels"] + [-100] * pad_n)
        return {
            "input_ids": torch.tensor(input_ids, dtype=torch.long),
            "attention_mask": torch.tensor(attention_mask, dtype=torch.long),
            "labels": torch.tensor(labels, dtype=torch.long),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-model", default="Qwen/Qwen3-0.6B")
    parser.add_argument("--train-file", default="data/train.jsonl")
    parser.add_argument("--eval-file", default="data/eval.jsonl")
    parser.add_argument("--output-dir", default="models/gentext-v1-fp16")
    parser.add_argument("--epochs", type=int, default=4)
    parser.add_argument("--lr", type=float, default=2e-4)
    parser.add_argument("--max-length", type=int, default=1024)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--grad-accum", type=int, default=8)
    parser.add_argument("--lora-r", type=int, default=32)
    parser.add_argument("--lora-alpha", type=int, default=64)
    parser.add_argument("--weight-decay", type=float, default=0.01)
    parser.add_argument("--optim", default="adamw_torch")
    parser.add_argument("--target-modules", choices=["attn", "all"], default="attn")
    parser.add_argument("--load-in-8bit", action="store_true")
    parser.add_argument("--categories", default="", help="Optional comma-separated category filter for training/eval selection")
    parser.add_argument("--metrics-file", default="reports/train_metrics.json")
    args = parser.parse_args()

    t0 = time.time()
    tokenizer = AutoTokenizer.from_pretrained(args.base_model)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id

    if args.load_in_8bit:
        bnb_cfg = BitsAndBytesConfig(load_in_8bit=True)
        model = AutoModelForCausalLM.from_pretrained(
            args.base_model, quantization_config=bnb_cfg, device_map="cuda"
        )
        model = prepare_model_for_kbit_training(model)
    else:
        model = AutoModelForCausalLM.from_pretrained(
            args.base_model, dtype=torch.bfloat16, device_map="cuda"
        )
        model.gradient_checkpointing_enable()
        model.enable_input_require_grads()

    attn_modules = ["q_proj", "k_proj", "v_proj", "o_proj"]
    target_mods = (
        attn_modules
        if args.target_modules == "attn"
        else attn_modules + ["gate_proj", "up_proj", "down_proj"]
    )
    lora_cfg = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        lora_dropout=0.05,
        bias="none",
        target_modules=target_mods,
    )
    model = get_peft_model(model, lora_cfg)
    model.print_trainable_parameters()

    train_raw = load_jsonl(Path(args.train_file))
    eval_raw = load_jsonl(Path(args.eval_file)) if Path(args.eval_file).exists() else []
    if args.categories.strip():
        keep = {c.strip() for c in args.categories.split(",") if c.strip()}
        train_raw = [x for x in train_raw if x.get("category") in keep]
        eval_raw = [x for x in eval_raw if x.get("category") in keep]
        print(f"[filter] categories={sorted(keep)} -> train={len(train_raw)}, eval={len(eval_raw)}", flush=True)

    train_ds = Dataset.from_list(
        [tokenize_conversation(x, tokenizer, args.max_length) for x in train_raw]
    )
    eval_ds = (
        Dataset.from_list(
            [tokenize_conversation(x, tokenizer, args.max_length) for x in eval_raw]
        )
        if eval_raw
        else None
    )

    tmp_ckpt = Path(args.output_dir).parent / "_lora_tmp"
    if tmp_ckpt.exists():
        shutil.rmtree(tmp_ckpt, ignore_errors=True)
    has_eval = eval_ds is not None
    train_args = TrainingArguments(
        output_dir=str(tmp_ckpt),
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=1,
        gradient_accumulation_steps=args.grad_accum,
        learning_rate=args.lr,
        weight_decay=args.weight_decay,
        lr_scheduler_type="cosine",
        warmup_steps=2,
        bf16=not args.load_in_8bit,
        fp16=args.load_in_8bit,
        logging_steps=1,
        eval_strategy="epoch" if has_eval else "no",
        save_strategy="epoch" if has_eval else "no",
        save_total_limit=1 if has_eval else None,
        load_best_model_at_end=has_eval,
        metric_for_best_model="eval_loss" if has_eval else None,
        greater_is_better=False if has_eval else None,
        report_to="none",
        optim=args.optim,
        remove_unused_columns=False,
    )

    trainer = Trainer(
        model=model,
        args=train_args,
        train_dataset=train_ds,
        eval_dataset=eval_ds,
        data_collator=PadCollator(tokenizer.pad_token_id),
    )

    train_res = trainer.train()
    eval_metrics = trainer.evaluate() if has_eval else {}
    peak_vram_mb = round(torch.cuda.max_memory_allocated() / (1024 * 1024), 2)
    history = list(trainer.state.log_history)

    out_path = Path(args.output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    if args.load_in_8bit:
        tmp_adapter = Path(args.output_dir).parent / "_lora_adapter_tmp"
        if tmp_adapter.exists():
            shutil.rmtree(tmp_adapter, ignore_errors=True)
        model.save_pretrained(tmp_adapter)
        del model, trainer
        gc.collect()
        torch.cuda.empty_cache()
        base_cpu = AutoModelForCausalLM.from_pretrained(
            args.base_model, dtype=torch.bfloat16, device_map="cpu"
        )
        merged = PeftModel.from_pretrained(base_cpu, tmp_adapter).merge_and_unload()
        merged.save_pretrained(out_path, safe_serialization=True)
        shutil.rmtree(tmp_adapter, ignore_errors=True)
        del base_cpu, merged
    else:
        merged = model.merge_and_unload()
        merged.save_pretrained(out_path, safe_serialization=True)
    tokenizer.save_pretrained(out_path)
    shutil.rmtree(tmp_ckpt, ignore_errors=True)

    log_summary = {
        "base_model": args.base_model,
        "train_examples": len(train_raw),
        "eval_examples": len(eval_raw),
        "epochs": args.epochs,
        "train_loss": float(train_res.training_loss),
        "eval_loss": float(eval_metrics.get("eval_loss", math.nan)) if eval_metrics else None,
        "peak_vram_mb": peak_vram_mb,
        "elapsed_sec": round(time.time() - t0, 2),
        "history": history,
    }
    metrics_path = Path(args.metrics_file)
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    metrics_path.write_text(
        json.dumps(log_summary, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in log_summary.items() if k != "history"}, indent=2))


if __name__ == "__main__":
    main()
