print("TRAIN SCRIPT STARTED")

import argparse, os
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, Trainer, TrainingArguments

def main():
    print("INSIDE MAIN")

    ap = argparse.ArgumentParser()
    ap.add_argument('--dataset', type=str, default='data/ipl_qna_dataset.json')
    ap.add_argument('--output_dir', type=str, default='outputs/sft')
    args = ap.parse_args()

    print("Loading dataset...")
    dataset = load_dataset("json", data_files=args.dataset)

    print("Loading model...")
    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
    model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")

    def preprocess(example):
        text = "Q: " + example["question"] + " A: " + example["answer"]
        tokens = tokenizer(text, truncation=True, padding="max_length", max_length=128)
        tokens["labels"] = tokens["input_ids"].copy()
        return tokens

    tokenized = dataset.map(preprocess)

    training_args = TrainingArguments(
        output_dir=args.output_dir,
        per_device_train_batch_size=1,
        max_steps=20,
        logging_steps=1,
        report_to="none"
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized["train"]
    )

    print("STARTING TRAINING...")
    trainer.train()

    print("SAVING MODEL...")
    model.save_pretrained(args.output_dir)
    tokenizer.save_pretrained(args.output_dir)

    print("DONE")

if __name__ == "__main__":
    main()
