# Scripts & Evaluation Contract

## Read-Only Gauntlet & Telemetry Isolation

- Evaluation is executed against `mule-protocol` (`421fa16`) in **read-only** mode.
- Never modify `mule-protocol`, `engine-telemetry-bus`, or `bedrock-forge-2` from scripts in this repository.
- **Telemetry Isolation Guardrail:** `mule_protocol.gauntlet_bench` logs `record_branch_event(..., ai_family="local_qwen", model_tier="q1_adapter")`. To prevent polluting production `local_qwen / q1_adapter` telemetry, always set `FORGE_BUS_DB=C:\Users\Nkara\ai-local-model-moe-research-and-tool-repo\benchmarks\gauntlet_telemetry.sqlite` and pass `--db C:\Users\Nkara\ai-local-model-moe-research-and-tool-repo\benchmarks\gauntlet_telemetry.sqlite` on every `moe-lab` Gauntlet run.
- Record outputs conforming to [`../benchmarks/schema.json`](../benchmarks/schema.json).

## Mandatory Single-Slot GPU Teardown

- Target hardware is a single RTX 5070 (12 GB VRAM / ~11.4 GB usable).
- Before and after every benchmark or quantization run, enforce a **mandatory single-slot GPU teardown** to **0 `llama-server` PIDs** so no stale server holds VRAM.
