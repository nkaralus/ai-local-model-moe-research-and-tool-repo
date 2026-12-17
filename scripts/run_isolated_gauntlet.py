"""Isolated gauntlet runner for LFM2 / MoE models.

Invokes mule-protocol's gauntlet_bench.py in read-only mode with an isolated
SQLite database (--db) and local benchmarks/*.json output (--out) so production
mule-protocol telemetry and branch_routing.json are never touched.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BENCHMARKS_DIR = REPO_ROOT / "benchmarks"
ISOLATED_DB_PATH = BENCHMARKS_DIR / "gauntlet_telemetry.sqlite"
MULE_PROTOCOL_ROOT = Path(r"C:\Users\Nkara\mule-protocol")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run mule-protocol gauntlet in isolated mode.")
    ap.add_argument("--model", required=True, help="Explicit model tag, e.g. LFM2-8B-A1B-forge-v3-mixed-IQ3_M")
    ap.add_argument("--text-gguf", required=True, help="Path to GGUF model file")
    ap.add_argument("--branches", default="sb.mesh_mirror,sb.compile_geo_archetype,sb.compile_geo",
                    help="Comma-separated branch list")
    ap.add_argument("--per-branch", type=int, default=12)
    ap.add_argument("--max-new-tokens", type=int, default=320)
    ap.add_argument("--out", default=None, help="Output JSON path (defaults to benchmarks/<model>_gauntlet_<ts>.json)")
    ap.add_argument("--db", default=str(ISOLATED_DB_PATH),
                    help="Isolated SQLite path (never mule-protocol production RAG2_DB_PATH)")
    args = ap.parse_args(argv)

    db_path = Path(args.db).resolve()
    if "mule-protocol" in str(db_path).lower():
        raise SystemExit(f"REFUSED: --db must not point inside mule-protocol ({db_path})")

    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_path = Path(args.out) if args.out else BENCHMARKS_DIR / f"{args.model}_gauntlet_{ts}.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable,
        "-m",
        "mule_protocol.gauntlet_bench",
        "--backend",
        "llama",
        "--text-gguf",
        str(args.text_gguf),
        "--branches",
        args.branches,
        "--per-branch",
        str(args.per_branch),
        "--max-new-tokens",
        str(args.max_new_tokens),
        "--db",
        str(db_path),
        "--out",
        str(out_path),
    ]
    proc = subprocess.run(cmd, cwd=str(MULE_PROTOCOL_ROOT), check=False)
    if out_path.exists():
        data = json.loads(out_path.read_text(encoding="utf-8"))
        data["model"] = args.model
        data["isolated_db"] = str(db_path)
        out_path.write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
