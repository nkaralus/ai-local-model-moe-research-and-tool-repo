"""GPU-ready script to train v4.1 with cosine LR, held-out val, 0.5-epoch checkpoints, and Gauntlet scoring."""

import argparse
import subprocess
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Train v4.1 with 0.5-epoch checkpoint sweep.")
    parser.add_argument("--lr", type=float, default=6e-5)
    parser.add_argument("--epochs", type=int, default=2)
    parser.add_argument("--out-dir", default=r"C:\Users\Nkara\models\moe-lab\lfm2-8b-a1b-sft-v4_1")
    args = parser.parse_args()

    repo = Path(__file__).resolve().parent.parent
    train_script = repo / "training" / "train_lfm2_qlora.py"
    dataset = repo / "training" / "lfm2_forge_sft_v4_1.jsonl"

    cmd = [
        sys.executable, str(train_script),
        "--dataset", str(dataset),
        "--out-dir", args.out_dir,
        "--epochs", str(args.epochs),
        "--lr", str(args.lr),
        "--r", "16",
        "--alpha", "32",
        "--export-gguf",
    ]
    print("Ready to execute:", " ".join(cmd))
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
