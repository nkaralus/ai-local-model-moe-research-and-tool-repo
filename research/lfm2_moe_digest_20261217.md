# LFM2-8B-A1B MoE Quantization & QLoRA Digest (2026-12-17)

## 1. Round 1–2 Baseline `Q4_K_M` Winners (RTX 5070 12 GB)

- **Winner:** `LFM2-8B-A1B-Q4_K_M.gguf` (`4.70 GB`, `9357 MiB` peak VRAM) — `sb.compile_geo_archetype = 1.0` (`3.59` req/s), `sb.compile_geo = 0.8333` (`2.27` req/s), `sb.mesh_mirror = 0.0` (`CONTRACT`).
- **Runner-up:** `Granite 4.0 Tiny` (`Q4_K_M`, `8168 MiB`) — `sb.compile_geo_archetype = 0.8333`, `0.0` on `mesh_mirror` and `compile_geo`.
- **OLMoE-1B-7B (`Q4_K_M`, `6869 MiB`):** `0.0833` on `compile_geo_archetype`, `0.0` on `mesh_mirror` and `compile_geo`.
- **Ornith 1.5 9B (`Q4_K_M`, `9269 MiB`):** `0.0` across all 3 (`EXTRA_TEXT` / `NO_JSON`).

## 2. Mixed-Precision `LFM2-8B-A1B-mixed-IQ3_M.gguf` & `imatrix` Heat Map (`b469035`)

- **Quantization:** `4808.79 MiB` (`4.8369 BPW`) -> `3680.47 MiB` (`3.7019 BPW`), `5162 MiB` peak VRAM (`mesh_mirror`/`compile_geo*`).
- **`imatrix` Heat Map Findings:** All 10 hottest tensors are `ffn_gate_inp` (layers 16–23, `2.15e3`–`7.39e3`) and `blk.20/22` `shortconv.in_proj` (`~2.0e3`). **Zero `IQ3_S` `ffn_exps` tensors appear in the top 10 hottest**, validating [`recipes/lfm2-8b-a1b.txt`](../recipes/lfm2-8b-a1b.txt).

## 3. QLoRA `v1` -> `v2` -> `v3` -> `v4` -> `v4.1` Comparison (Isolated to `benchmarks/gauntlet_telemetry.sqlite`)

| Branch | Zero-Shot | `v1` (`loss=0.295`) | `v2` (`loss=4.719`) | `v3` (`loss=1.471`) | `v4` (`loss=0.725`) | `v4.1` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `sb.compile_geo_archetype` | `1.0000` | `0.0000` | `0.7500` | `1.0000` | `0.5000` | *paused (7268 MiB free < 8.5 GB)* |
| `sb.compile_geo` | `1.0000` | `0.0000` | `0.8333` | `0.9167` | `1.0000` | *paused* |
| `sb.anim_procedural_cycle` | `1.0000` | `1.0000` | `0.0000` | `0.9167` | `1.0000` | *paused* |
| `sb.mesh_auto_uv` | `1.0000` | `0.5000` | `0.0000` | `1.0000` | `0.0833` | *paused* |
| `sb.mesh_bevel_chamfer` | `0.4167` | `0.0000` | `0.0000` | `1.0000` | `1.0000` | *paused* |
| `sb.paint_pbr` | `0.3333` | `0.0000` | `0.1667` | `0.9167` | `0.0000` | *paused* |
| `sb.compile_geo_part` | `0.0000` | `0.0000` | `0.0000` | `0.5000` | `0.0833` | *paused* |
| `sb.mesh_extrude_taper` | `0.0000` | `0.0000` | `0.0000` | `0.3333` | `0.3333` | *paused* |
| `sb.mesh_mirror` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | *paused* |
| `sb.anim_controller_graph` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | *paused* |
| `sb.anim_keyframe_track` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | *paused* |

- **Peak VRAM:** `v1` (`8297–8462 MiB`), `v2` (`7228–7444 MiB`), `v3` (`7837 MiB`), `v4` (`7042 MiB`).

## 4. Live Baseline & Telemetry Note

- **`qwen-forge-v1` live baseline:** `sb.mesh_mirror = 1.0`, `sb.compile_geo_archetype = 1.0`, `sb.compile_geo = 1.0` (`12/12`, post-prompt-fix 12:03 PM run).
- **19:26–19:30 Telemetry Leak:** Earlier `LFM2` sweeps logged under `local_qwen / q1_adapter` before `benchmarks/gauntlet_telemetry.sqlite` isolation was enforced.

## 5. `v5` Capacity-Wall Verdict (`2ac8939`)

- **No schema/verifier mismatch:** `lfm2_forge_sft_v5.jsonl` matches the Gauntlet verifier contract.
- **1B-active-parameter capacity wall:** `LFM2-8B-A1B` (~1B active) still scores `0.0` on 3 branches due to structural execution limits:
  - `sb.mesh_mirror`: drops required `about` argument (`WRONG_VALUE:about`).
  - `sb.anim_controller_graph`: breaks JSON brace nesting (`NO_JSON`).
  - `sb.anim_keyframe_track`: flattens timestamp dicts into flat arrays (`WRONG_VALUE:tracks`).
- **Next pivot:** Move to a **>2B active parameter** MoE candidate fitting 12 GB VRAM under mixed-precision `IQ3_M`/`IQ4_XS` (`DeepSeek-Coder-V2-Lite-Instruct`, `16B-A2.4B`, MIT, ~9.2 GB; or `Moonlight-16B-A3B-Instruct`, `16B-A3B`, Apache 2.0, ~9.8 GB).
