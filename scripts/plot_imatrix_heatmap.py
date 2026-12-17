"""CPU-only script to plot a 2D activation-importance heat map from a GGUF imatrix."""

import argparse
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from gguf import GGUFReader


def classify_role(name: str) -> str:
    if "ffn_gate_inp" in name:
        return "ffn_gate_inp"
    if "ffn_exps" in name or "_exps." in name:
        return "ffn_exps"
    if any(k in name for k in ("attn_", "shortconv", "ssm_")):
        return "attn/conv/ssm"
    return "norm/embd"


def main() -> None:
    parser = argparse.ArgumentParser(description="Plot 2D imatrix activation importance heat map.")
    parser.add_argument("--imatrix", default=r"C:\Users\Nkara\models\moe-lab\quants\lfm2-8b-a1b.imatrix")
    parser.add_argument("--out-png", default=str(Path(__file__).resolve().parent.parent / "benchmarks" / "lfm2_imatrix_heatmap.png"))
    parser.add_argument("--out-json", default=str(Path(__file__).resolve().parent.parent / "benchmarks" / "lfm2_imatrix_summary.json"))
    args = parser.parse_args()

    reader = GGUFReader(args.imatrix, "r")
    records = []
    for t in reader.tensors:
        if not t.name.endswith(".in_sum2"):
            continue
        base_name = t.name[: -len(".in_sum2")]
        arr = np.asarray(t.data, dtype=np.float64)
        mean_imp = float(np.mean(np.abs(arr))) if arr.size else 0.0
        m = re.match(r"blk\.(\d+)\.", base_name)
        layer = int(m.group(1)) if m else -1
        records.append({
            "tensor": base_name,
            "layer": layer,
            "role": classify_role(base_name),
            "mean_importance": mean_imp,
        })

    records.sort(key=lambda x: x["mean_importance"], reverse=True)
    roles = ["ffn_gate_inp", "ffn_exps", "attn/conv/ssm", "norm/embd"]
    max_layer = max((r["layer"] for r in records if r["layer"] >= 0), default=0)
    grid = np.full((max_layer + 1, len(roles)), np.nan, dtype=np.float64)

    for li in range(max_layer + 1):
        for ri, role in enumerate(roles):
            vals = [r["mean_importance"] for r in records if r["layer"] == li and r["role"] == role]
            if vals:
                grid[li, ri] = np.log10(np.mean(vals) + 1e-12)

    fig, ax = plt.subplots(figsize=(8, 10))
    im = ax.imshow(grid, aspect="auto", cmap="inferno")
    ax.set_xticks(range(len(roles)))
    ax.set_xticklabels(roles, rotation=20, ha="right")
    ax.set_yticks(range(max_layer + 1))
    ax.set_ylabel("Layer Index")
    ax.set_title("LFM2-8B-A1B imatrix Activation Importance (log10 mean in_sum2)")
    fig.colorbar(im, ax=ax, label="log10(mean_importance)")
    fig.tight_layout()
    Path(args.out_png).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out_png, dpi=150)
    plt.close(fig)

    summary = {
        "imatrix_path": args.imatrix,
        "total_tensors": len(records),
        "top_10_hottest": records[:10],
        "bottom_10_coldest": records[-10:][::-1],
    }
    with open(args.out_json, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("=== TOP 10 HOTTEST ===")
    for r in summary["top_10_hottest"]:
        print(f"  {r['tensor']:40s} | role={r['role']:13s} | imp={r['mean_importance']:.4e}")
    print("=== BOTTOM 10 COLDEST ===")
    for r in summary["bottom_10_coldest"]:
        print(f"  {r['tensor']:40s} | role={r['role']:13s} | imp={r['mean_importance']:.4e}")


if __name__ == "__main__":
    main()
