# ai-local-model-moe-research-and-tool-repo

Local-first shared knowledge and tooling repository for our sub-20B MoE and hybrid-SSM quantization lab.
Designed so Claude, Antigravity CLI, Gemini, and local RAG2 (`127.0.0.1:8768`) all read from one verified source of truth.

## Hardware Envelope

- **GPU:** NVIDIA RTX 5070 (12 GB VRAM / ~11.4 GB usable)
- **System RAM:** 16 GB
- **OS:** Windows 11 / Ubuntu

## Read-Only Integration Contract

This repository is strictly decoupled from runtime and evaluation repos. Do **not** mutate:
- `mule-protocol` (`3f293a5`): Gauntlet evaluator + GBNF forced-token rate measurement.
- `engine-telemetry-bus` (`ab2abd0`): SQLite WAL / Active-RAG / `L2_GATE` ShopTickets.

## Current Live Baseline

- `bedrock-forge-2` at `193d24a`
- `qwen-forge-v1` text GGUF locked on `mesh_mirror` (`1.0`, `forced=0.0`)

## Repository Structure

- [`research/models_matrix.json`](research/models_matrix.json) — Structured specs for candidate sub-20B MoE, hybrid-SSM, dense, and ternary models.
- [`recipes/`](recipes/) — Mixed-precision `--tensor-type` quantization recipes and Windows CLI length workaround notes.
- [`calibration/build_corpus.md`](calibration/build_corpus.md) — `llama-imatrix` domain corpus recipe.
- [`benchmarks/schema.json`](benchmarks/schema.json) — Pareto row JSON schema matching `/digest`.
- [`scripts/README.md`](scripts/README.md) — Read-only Gauntlet invocation and mandatory single-slot GPU teardown rules.
