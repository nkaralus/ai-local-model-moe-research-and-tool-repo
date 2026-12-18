"""GPU-ready script to ablate v3 LoRA merged as Q4_K_M vs mixed-IQ3_M on the 5 weak branches."""

import json
import subprocess
import sys
from pathlib import Path

WEAK_BRANCHES = "mesh_mirror,anim_controller_graph,anim_keyframe_track,mesh_extrude_taper,compile_geo_part"
DB_PATH = r"C:\Users\Nkara\ai-local-model-moe-research-and-tool-repo\benchmarks\gauntlet_telemetry.sqlite"
RUNNER = str(Path(__file__).resolve().parent / "run_isolated_gauntlet.py")


def run_eval(model_tag: str, gguf_path: str, out_json: Path) -> dict:
    cmd = [
        sys.executable, RUNNER,
        "--model", model_tag,
        "--text-gguf", gguf_path,
        "--branches", WEAK_BRANCHES,
        "--db", DB_PATH,
        "--out", str(out_json),
    ]
    subprocess.run(cmd, check=True)
    return json.loads(out_json.read_text(encoding="utf-8"))


def main() -> None:
    models = [
        ("lfm2-v3-q4km", r"C:\Users\Nkara\models\moe-lab\quants\LFM2-8B-A1B-forge-v3-Q4_K_M.gguf"),
        ("lfm2-v3-mixed-iq3m", r"C:\Users\Nkara\models\moe-lab\quants\LFM2-8B-A1B-forge-v3-mixed-IQ3_M.gguf"),
    ]
    summary = {}
    for tag, gguf in models:
        res = run_eval(tag, gguf, Path(__file__).resolve().parent.parent / "benchmarks" / f"{tag}_ablation.json")
        summary[tag] = {
            b: {"pass_at_1": d["pass_at_1"], "forced_rate": d["gbnf_forced_token_rate"]}
            for b, d in res.get("per_branch", {}).items()
        }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
