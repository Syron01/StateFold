"""
Phase 4: StateFold SFT / Knowledge Distillation Training.
Full BF16 SFT on 270M pruned Gemma-4 Nano student (~540 MB weights, fits easily in 8GB VRAM).
"""
import argparse
import json
import sys
from pathlib import Path

import torch
from torch.utils.data import Dataset
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    PROJECT_ROOT,
    STUDENT_RAW_DIR as STUDENT_INIT_DIR,
    STUDENT_SFT_DIR,
)


def _build_text(msgs: list[dict], add_gen_prompt: bool) -> str:
    """Simple Gemma4-style text builder as fallback."""
    out = ""
    for m in msgs:
        role = m.get("role", "user")
        content = m.get("content", "")
        out += f"<|turn>{role}\n{content}<turn|>\n"
    if add_gen_prompt:
        out += "<|turn>model\n"
    return out


class StateFoldSFTDataset(Dataset):
    def __init__(self, path: Path, tokenizer, max_len: int = 1536):
        self.samples = []
        PROMPT_BUDGET = max_len * 2 // 3   # ~1024 for prompt
        RESPONSE_BUDGET = max_len // 3     # ~512 for response

        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            msgs = obj.get("messages", [])
            if len(msgs) < 2:
                continue
            prompt_msgs = msgs[:-1]
            response_content = msgs[-1].get("content", "")
            if not response_content:
                continue

            try:
                prompt_text = tokenizer.apply_chat_template(
                    prompt_msgs, tokenize=False, add_generation_prompt=True
                )
            except Exception:
                prompt_text = _build_text(prompt_msgs, add_gen_prompt=True)

            try:
                prompt_ids = tokenizer(
                    prompt_text, truncation=True, max_length=PROMPT_BUDGET,
                    add_special_tokens=False
                )["input_ids"]
                response_ids = tokenizer(
                    response_content + "<turn|>\n", truncation=True, max_length=RESPONSE_BUDGET,
                    add_special_tokens=False
                )["input_ids"]
            except Exception:
                continue

            if not response_ids:
                continue

            full_ids = prompt_ids + response_ids
            labels = [-100] * len(prompt_ids) + response_ids
            self.samples.append({
                "input_ids": torch.tensor(full_ids, dtype=torch.long),
                "attention_mask": torch.ones(len(full_ids), dtype=torch.long),
                "labels": torch.tensor(labels, dtype=torch.long),
            })

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        return self.samples[idx]


class PadCollator:
    def __init__(self, pad_id: int = 0):
        self.pad_id = pad_id

    def __call__(self, batch):
        max_len = max(len(x["input_ids"]) for x in batch)
        input_ids, attn_mask, labels = [], [], []
        for x in batch:
            pad_n = max_len - len(x["input_ids"])
            input_ids.append(torch.cat([x["input_ids"], torch.full((pad_n,), self.pad_id, dtype=torch.long)]))
            attn_mask.append(torch.cat([x["attention_mask"], torch.zeros(pad_n, dtype=torch.long)]))
            labels.append(torch.cat([x["labels"], torch.full((pad_n,), -100, dtype=torch.long)]))
        return {
            "input_ids": torch.stack(input_ids),
            "attention_mask": torch.stack(attn_mask),
            "labels": torch.stack(labels),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", default=str(STUDENT_INIT_DIR))
    parser.add_argument("--train-data", default=str(PROJECT_ROOT / "data" / "statefold_train.jsonl"))
    parser.add_argument("--eval-data", default=str(PROJECT_ROOT / "data" / "statefold_eval.jsonl"))
    parser.add_argument("--out-dir", default=str(STUDENT_SFT_DIR))
    parser.add_argument("--epochs", type=int, default=4)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--grad-accum", type=int, default=8)
    parser.add_argument("--lr", type=float, default=2e-4)
    parser.add_argument("--max-len", type=int, default=1536)
    args = parser.parse_args()

    tokenizer = AutoTokenizer.from_pretrained(args.model_dir, use_fast=True)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = 0

    train_ds = StateFoldSFTDataset(Path(args.train_data), tokenizer, max_len=args.max_len)
    eval_ds = StateFoldSFTDataset(Path(args.eval_data), tokenizer, max_len=args.max_len)
    print(f"[SFT] train={len(train_ds)}, eval={len(eval_ds)}", flush=True)

    model = AutoModelForCausalLM.from_pretrained(
        args.model_dir,
        dtype=torch.bfloat16,
        device_map="auto",
    )
    model.config.use_cache = False

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    t_args = TrainingArguments(
        output_dir=str(out_dir / "ckpts"),
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=args.batch_size,
        gradient_accumulation_steps=args.grad_accum,
        learning_rate=args.lr,
        lr_scheduler_type="cosine",
        warmup_steps=50,
        weight_decay=0.01,
        bf16=True,
        gradient_checkpointing=True,
        logging_steps=10,
        eval_strategy="epoch" if len(eval_ds) > 0 else "no",
        save_strategy="no",
        report_to="none",
        dataloader_pin_memory=False,
    )

    trainer = Trainer(
        model=model,
        args=t_args,
        train_dataset=train_ds,
        eval_dataset=eval_ds if len(eval_ds) > 0 else None,
        data_collator=PadCollator(tokenizer.pad_token_id),
    )

    train_res = trainer.train()
    eval_res = trainer.evaluate() if len(eval_ds) > 0 else {}

    model.save_pretrained(str(out_dir))
    tokenizer.save_pretrained(str(out_dir))

    metrics = {
        "train_loss": round(float(train_res.training_loss), 4),
        "eval_loss": round(float(eval_res.get("eval_loss", 0.0)), 4),
        "train_samples": len(train_ds),
        "eval_samples": len(eval_ds),
    }
    (out_dir / "sft_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2), flush=True)


if __name__ == "__main__":
    main()
