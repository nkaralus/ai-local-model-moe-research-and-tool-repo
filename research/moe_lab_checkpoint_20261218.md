# MoE Lab Checkpoint — Paused 2026-12-18

State at `f506b9c` (pushed to `origin/main`). No `llama-server.exe` processes running. `bedrock-forge-2` and `mule-protocol` were not modified.

## Production

- Stays on `qwen-forge-v1`: `12` `local_locked` branches, zero mutations to Forge repos.

## LFM2-8B-A1B (~1B active) — closed

- Closed at `v5`: `4/11` branches at `1.0`, ~5.5 GB peak VRAM.
- Capacity ceiling on nested JSON.

## DeepSeek-Coder-V2-Lite-Instruct (16B-A2.4B) — best contender

- `forge-v1`: `6/11` branches at `1.0`, `0` at `0.0`.
- `forge-v2` (`DeepSeek-Coder-V2-Lite-Instruct-forge-v2-mixed-IQ3_M.gguf`, 200-row replay, 132 tasks, 12 samples/branch). Source: [`benchmarks/deepseek_coder_v2_lite_forge_v2_20261218.json`](../benchmarks/deepseek_coder_v2_lite_forge_v2_20261218.json), session `gauntlet-20261218T073610`.

| Branch | Pass@1 | Pass after retry | GBNF forced-token rate | Avg latency (ms) |
|---|---|---|---|---|
| `mesh_mirror` | 1.0 | 1.0 | 0.0352 | 884.7 |
| `compile_geo_archetype` | 1.0 | 1.0 | 0.0107 | 730.4 |
| `compile_geo` | 1.0 | 1.0 | 0.0205 | 756.5 |
| `compile_geo_part` | 1.0 | 1.0 | 0.0240 | 1766.9 |
| `paint_pbr` | 0.9167 | 0.9167 | 0.7244 | 1727.3 |
| `anim_controller_graph` | 1.0 | 1.0 | 0.4581 | 2465.0 |
| `anim_procedural_cycle` | 0.4167 | 0.4167 | 0.0252 | 3612.3 |
| `anim_keyframe_track` | 0.0833 | 0.0833 | 0.5314 | 5207.9 |
| `mesh_auto_uv` | 1.0 | 1.0 | 0.0199 | 760.6 |
| `mesh_bevel_chamfer` | 0.0 | 0.0 | 0.0179 | 6547.1 |
| `mesh_extrude_taper` | 0.8333 | 0.8333 | 0.3288 | 1758.8 |

- Tally: `6/11` at `1.0` (`mesh_mirror`, `compile_geo_archetype`, `compile_geo`, `compile_geo_part`, `anim_controller_graph`, `mesh_auto_uv`), `1/11` at `0.0` (`mesh_bevel_chamfer`).
- Weak branches: `anim_keyframe_track`, `anim_procedural_cycle`, `mesh_bevel_chamfer`.
- Peak VRAM delta ~8.06 GB (9.9 GB loaded vs 2.58 GB baseline). Teardown clean.

## Next step when resuming

Decide between:
1. Promoting a specific `DeepSeek` branch (for example the six at `1.0`, or `paint_pbr` / `mesh_extrude_taper` at 0.83–0.92) alongside `qwen-forge-v1`.
2. Running `v3` to target `anim_keyframe_track`, `anim_procedural_cycle` and `mesh_bevel_chamfer`.
