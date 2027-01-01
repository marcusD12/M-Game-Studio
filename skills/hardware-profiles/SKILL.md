---
name: hardware-profiles
description: "Identify CPU, GPU, memory or loading bottlenecks from target-device captures and set hardware-specific budgets."
---
# hardware profiles

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Confirm actual hardware before claiming results. Use the current project’s reported hardware only as a provisional target until measured. Keep personal device details in the project notes. Set target-device budgets and representative low, mid and high scenarios. Record build, drivers, resolution, upscaler, caps, CPU, GPU, VRAM and storage.

## Verify
Repeat identical gameplay routes warm and cold. Check shader compilation, streaming, memory peaks and load times. Profile the limiting subsystem before lowering quality. Simulated presets cannot certify untested GPUs.

## Further reading
https://github.com/wolfpld/tracy/blob/master/README.md

## Local utility
Use contiguous positive frame intervals in milliseconds. Nearest-rank percentiles. Separate warmup and active gameplay. Frame intervals alone cannot identify GPU bottlenecks.

From this skill folder run `python scripts/performance_analyzer.py examples/performance_analyzer.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

Read episodes in original order with zero-based frame index and elapsed milliseconds. Compare excess duration, contiguous frames and first-use markers.
