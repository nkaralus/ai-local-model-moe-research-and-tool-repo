# MoE Lab Roadmap — Close-Out State (2026-12-18)

MoE Lab is **paused and archived**. See also the pause summary: [`research/moe_lab_checkpoint_20261218.md`](research/moe_lab_checkpoint_20261218.md).

## Production: untouched

- `bedrock-forge-2` at `62c67b2` (current `HEAD` `9721937` is a docs-only ROADMAP commit on top of it) and `mule-protocol` at `134165a` remain on `qwen-forge-v1`.
- `data/branch_routing.json` in `mule-protocol` has **12** `local_locked` branches (`issue_hunter` plus 11 `studio_build.*`).
- Zero mutations to either repo from this lab.

## Disk cleanup: completed

- 23 files (173.75 GB) removed from `C:\Users\Nkara\models\moe-lab\`: F16 GGUF intermediates, merged safetensors shards, and superseded quants.
- `C:` free space restored to `199.75 GB` (was `26.00 GB`).
- `moe-lab\` is now `28.32 GB`.
- The HF cache (`%USERPROFILE%\.cache\huggingface`) was not touched. It still holds the DeepSeek BF16 base and the LFM2 base.

## Artifacts kept on disk (`C:\Users\Nkara\models\moe-lab\`)

| Artifact | Size |
|---|---|
| `quants\DeepSeek-Coder-V2-Lite-Instruct-forge-v1-mixed-IQ3_M.gguf` | 7.141 GB |
| `quants\DeepSeek-Coder-V2-Lite-Instruct-forge-v2-mixed-IQ3_M.gguf` | 7.141 GB |
| `quants\deepseek-coder-v2-lite.imatrix`, `quants\lfm2-8b-a1b.imatrix`, `quants\granite-4.0-tiny.imatrix` | 0.17 GB total |
| DeepSeek `v1` / `v2`: `lora_adapter_before_merge` and `checkpoint-54` / `checkpoint-50` (under `deepseek-v2-lite-sft-v1\` and `deepseek-v2-lite-sft-v2\`) | about 2.7 GB each dir |
| LFM2 `v5`: `lora_adapter_before_merge`, `checkpoint-54`, `checkpoint-108` (under `lfm2-8b-a1b-sft-v5\`) | 0.10 GB |
| `LFM2-8B-A1B-Q4_K_M.gguf` | 4.698 GB |
| `quants\LFM2-8B-A1B-mixed-IQ3_M.gguf` | 3.596 GB |

Sizes are binary GB. GGUF files are not committed to this repo (`*.gguf`, `*.sqlite`, `*.db` are excluded).

## Model verdicts

### `LFM2-8B-A1B` (~1B active): closed at `v5`
- 4/11 branches at `1.0`, ~5.5 GB peak VRAM.
- Capacity ceiling on deeply nested schemas.

### `DeepSeek-Coder-V2-Lite-Instruct` (16B-A2.4B): top contender
- `forge-v1`: 6/11 branches at `1.0`, 0 at `0.0`.
- `forge-v2` (200-row GBNF-aligned replay), benchmarked at `f506b9c`: 6/11 at `1.0`, 1/11 at `0.0` (`mesh_bevel_chamfer`). Weak branches: `anim_keyframe_track` (0.083), `anim_procedural_cycle` (0.417), `mesh_bevel_chamfer` (0.0). Full scoreboard in the checkpoint note and [`benchmarks/deepseek_coder_v2_lite_forge_v2_20261218.json`](benchmarks/deepseek_coder_v2_lite_forge_v2_20261218.json).

## Resume checklist (when reopening MoE Lab)

1. Review `benchmarks/deepseek_coder_v2_lite_forge_v2_20261218.json` and decide whether to promote any `DeepSeek` branches into `mule-protocol/data/branch_routing.json`.
2. If continuing training, rebuild merged weights from the kept `lora_adapter_before_merge` adapters plus the cached HF base weights.
3. Keep all sweeps isolated to `benchmarks/gauntlet_telemetry.sqlite` (set `FORGE_BUS_DB` and pass `--db`; see `scripts/run_isolated_gauntlet.py`).
