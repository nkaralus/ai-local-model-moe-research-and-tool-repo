"""Unsloth 4-bit QLoRA SFT script for LiquidAI/LFM2-8B-A1B (RTX 5070 12 GB)."""

import argparse
from pathlib import Path

import unsloth  # noqa: F401 - must be imported before trl/transformers/peft
from datasets import load_dataset
from trl import SFTConfig, SFTTrainer
from unsloth import FastLanguageModel


def main() -> None:
    parser = argparse.ArgumentParser(description="Train LFM2-8B-A1B QLoRA on studio_build SFT data.")
    parser.add_argument("--model", default="LiquidAI/LFM2-8B-A1B")
    parser.add_argument("--dataset", default=str(Path(__file__).parent / "lfm2_forge_sft_v1.jsonl"))
    parser.add_argument("--out-dir", default=r"C:\Users\Nkara\models\moe-lab\lfm2-8b-a1b-sft-v1")
    parser.add_argument("--epochs", type=int, default=1)
    parser.add_argument("--max-seq-len", type=int, default=1024)
    parser.add_argument("--lr", type=float, default=5e-5)
    parser.add_argument("--r", type=int, default=8)
    parser.add_argument("--alpha", type=int, default=16)
    parser.add_argument("--export-gguf", action="store_true", help="Merge & export f16 GGUF for imatrix+quantize.")
    args = parser.parse_args()

    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=args.model,
        max_seq_length=args.max_seq_len,
        dtype=None,
        load_in_4bit=True,
    )

    model = FastLanguageModel.get_peft_model(
        model,
        r=args.r,
        lora_alpha=args.alpha,
        lora_dropout=0.0,
        bias="none",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "in_proj", "out_proj", "w1", "w2", "w3"],
        use_gradient_checkpointing="unsloth",
        random_state=42,
    )

    ds = load_dataset("json", data_files=args.dataset, split="train")

    def format_row(row):
        return {"text": tokenizer.apply_chat_template(row["messages"], tokenize=False, add_generation_prompt=False)}

    ds = ds.map(format_row, remove_columns=ds.column_names)

    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=ds,
        args=SFTConfig(
            output_dir=args.out_dir,
            per_device_train_batch_size=1,
            gradient_accumulation_steps=4,
            num_train_epochs=args.epochs,
            learning_rate=args.lr,
            warmup_steps=10,
            logging_steps=5,
            save_strategy="epoch",
            bf16=True,
            optim="adamw_8bit",
            dataset_text_field="text",
            max_length=args.max_seq_len,
            seed=42,
        ),
    )

    trainer.train()
    model.save_pretrained(args.out_dir)
    tokenizer.save_pretrained(args.out_dir)

    if args.export_gguf:
        model.save_pretrained_gguf(args.out_dir, tokenizer, quantization_method="f16")


if __name__ == "__main__":
    main()
