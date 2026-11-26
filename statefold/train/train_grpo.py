"""
Phase 5: StateFold GRPO Reinforcement Learning on top of SFT student.
Uses TRL GRPOTrainer + PEFT LoRA (r=16) and merges back to BF16 cleanly.
"""
import argparse
import json
import sys
from pathlib import Path

import torch
from datasets import Dataset
from peft import LoraConfig, PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import GRPOConfig, GRPOTrainer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from statefold.constants import (
    PROJECT_ROOT,
    STUDENT_GRPO_DIR,
    STUDENT_SFT_DIR,
)
from statefold.train.rewards import (
    reward_compression_ratio,
    reward_decision_consistency,
    reward_faithfulness,
    reward_schema_validity,
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sft-dir", default=str(STUDENT_SFT_DIR))
    parser.add_argument("--train-data", default=str(PROJECT_ROOT / "data" / "statefold_train.jsonl"))
    parser.add_argument("--out-dir", default=str(STUDENT_GRPO_DIR))
    parser.add_argument("--max-steps", type=int, default=60)
    parser.add_argument("--num-generations", type=int, default=4)
    args = parser.parse_args()

    tokenizer = AutoTokenizer.from_pretrained(args.sft_dir, use_fast=True)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = 0

    rows = []
    for line in Path(args.train_data).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        obj = json.loads(line)
        msgs = obj.get("messages", [])
        if len(msgs) < 2:
            continue
        prompt = tokenizer.apply_chat_template(msgs[:-1], tokenize=False, add_generation_prompt=True)
        rows.append({
            "prompt": prompt,
            "raw_contexts": obj.get("input", {}).get("raw_context", ""),
        })

    ds = Dataset.from_list(rows[: max(64, min(len(rows), 240))])
    print(f"[GRPO] dataset={len(ds)}, max_steps={args.max_steps}", flush=True)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    lora_dir = out_dir / "lora_tmp"

    lora_cfg = LoraConfig(
        r=16,
        lora_alpha=32,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    )

    grpo_cfg = GRPOConfig(
        output_dir=str(lora_dir),
        max_steps=args.max_steps,
        per_device_train_batch_size=1,
        gradient_accumulation_steps=4,
        num_generations=args.num_generations,
        max_completion_length=320,
        learning_rate=1e-5,
        bf16=True,
        logging_steps=5,
        save_strategy="no",
        report_to="none",
        beta=0.04,
    )

    model = AutoModelForCausalLM.from_pretrained(
        args.sft_dir,
        dtype=torch.bfloat16,
        device_map="auto",
    )

    trainer = GRPOTrainer(
        model=model,
        processing_class=tokenizer,
        reward_funcs=[
            reward_schema_validity,
            reward_compression_ratio,
            reward_faithfulness,
            reward_decision_consistency,
        ],
        args=grpo_cfg,
        train_dataset=ds,
        peft_config=lora_cfg,
    )

    trainer.train()
    trainer.save_model(str(lora_dir))

    # Merge LoRA back into clean BF16 student
    del trainer, model
    torch.cuda.empty_cache()

    base = AutoModelForCausalLM.from_pretrained(args.sft_dir, dtype=torch.bfloat16, device_map="cpu")
    merged = PeftModel.from_pretrained(base, str(lora_dir)).merge_and_unload()
    merged.save_pretrained(str(out_dir))
    tokenizer.save_pretrained(str(out_dir))
    print(f"[GRPO] Merged BF16 saved -> {out_dir}", flush=True)


if __name__ == "__main__":
    main()
