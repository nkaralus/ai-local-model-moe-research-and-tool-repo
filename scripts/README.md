# Scripts & Evaluation Contract

## Read-Only Gauntlet Invocation

- Evaluation is executed against `mule-protocol` (`3f293a5`) in **read-only** mode.
- Never modify `mule-protocol`, `engine-telemetry-bus`, or `bedrock-forge-2` from scripts in this repository.
- Record outputs conforming to [`../benchmarks/schema.json`](../benchmarks/schema.json).

## Mandatory Single-Slot GPU Teardown

- Target hardware is a single RTX 5070 (12 GB VRAM / ~11.4 GB usable).
- Before and after every benchmark or quantization run, enforce a **mandatory single-slot GPU teardown** to **0 `llama-server` PIDs** so no stale server holds VRAM.
