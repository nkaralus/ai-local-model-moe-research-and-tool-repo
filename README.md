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

- `bedrock-forge-2` at `a104168`
- `mule-protocol` at `134165a`
- `qwen-forge-v1` text GGUF: `sb.mesh_mirror` (`1.0`, `forced=0.0`), `sb.compile_geo_archetype` (`1.0`, `forced=0.0`), `sb.compile_geo` (**`1.0` (`12/12`, post-prompt-fix 12:03 PM run)**).

> [!NOTE]
> **Telemetry Isolation Finding (19:26–19:30):** Earlier `LFM2-8B-A1B` Gauntlet sweeps invoked `mule_protocol.gauntlet_bench` without an isolated DB, which logged `LFM2` rows under `local_qwen / q1_adapter`. That was a telemetry leak from `moe-lab`, not a `qwen-forge-v1` regression. All future `moe-lab` sweeps must isolate `FORGE_BUS_DB` and `--db` to `benchmarks/moe_lab_telemetry.db`.

## Measured Results Summary (RTX 5070)

**Active Target:** `LFM2-8B-A1B-mixed-IQ3_M.gguf` (`3.68 GB`, `3.70 BPW`, `4/11` branches at `1.0` zero-shot: `sb.compile_geo_archetype`, `sb.compile_geo`, `sb.anim_procedural_cycle`, `sb.mesh_auto_uv`; moving to Unsloth QLoRA on the 7 remaining branches via [`training/train_lfm2_qlora.py`](training/train_lfm2_qlora.py)).

| Model / Quant | `sb.mesh_mirror` | `sb.compile_geo_archetype` | `sb.compile_geo` | Peak VRAM (MiB) | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`qwen-forge-v1` (live)** | `1.0` (`forced=0.0`) | `1.0` (`forced=0.0`) | **`1.0`** (`12/12`, 12:03 PM) | `-` | [`benchmarks/baseline_q4_km_20261217.json`](benchmarks/baseline_q4_km_20261217.json) |
| **Granite 4.0 Tiny (`Q4_K_M`)** | `0.0` (`CONTRACT`) | `0.8333` (`CONTRACT`) | `0.0` (`CONTRACT`) | `8168` | [`benchmarks/baseline_q4_km_20261217.json`](benchmarks/baseline_q4_km_20261217.json) |
| **Ornith 1.5 9B (`Q4_K_M`)** | `0.0` (`EXTRA_TEXT`) | `0.0` (`NO_JSON`) | `0.0` (`NO_JSON`) | `9269` | [`benchmarks/baseline_q4_km_20261217.json`](benchmarks/baseline_q4_km_20261217.json) |
| **OLMoE-1B-7B (`Q4_K_M`)** | `0.0` (`CONTRACT`) | `0.0833` (`CONTRACT`) | `0.0` (`CONTRACT`) | `6869` | [`benchmarks/moe_round2_q4_km_20261217.json`](benchmarks/moe_round2_q4_km_20261217.json) |
| **LFM2-8B-A1B (`Q4_K_M`)** | `0.0` (`CONTRACT`) | `1.0` (`forced=0.0`) | `0.8333` (`CONTRACT`) | `9357` | [`benchmarks/moe_round2_q4_km_20261217.json`](benchmarks/moe_round2_q4_km_20261217.json) |
| **LFM2-8B-A1B (`mixed IQ3_M/Q8`)** | `0.0` (`CONTRACT`) | **`1.0`** (`forced=0.0`) | **`1.0`** (`forced=0.0258`) | **`5162`** | [`benchmarks/lfm2_mixed_quant_20261217.json`](benchmarks/lfm2_mixed_quant_20261217.json) / [`benchmarks/lfm2_mixed_full_sweep_20261217.json`](benchmarks/lfm2_mixed_full_sweep_20261217.json) |

## Repository Structure

- [`research/models_matrix.json`](research/models_matrix.json) — Structured specs for candidate sub-20B MoE, hybrid-SSM, dense, and ternary models.
- [`recipes/`](recipes/) — Mixed-precision `--tensor-type` quantization recipes and Windows CLI length workaround notes.
- [`calibration/build_corpus.md`](calibration/build_corpus.md) — `llama-imatrix` domain corpus recipe.
- [`benchmarks/schema.json`](benchmarks/schema.json) — Pareto row JSON schema matching `/digest`.
- [`scripts/README.md`](scripts/README.md) — Read-only Gauntlet invocation and mandatory single-slot GPU teardown rules.

**Latest checkpoint:** [MoE lab pause summary (2026-12-18)](research/moe_lab_checkpoint_20261218.md)

**Roadmap / close-out state:** [ROADMAP.md](ROADMAP.md)
