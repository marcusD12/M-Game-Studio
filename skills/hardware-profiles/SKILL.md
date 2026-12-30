---
name: hardware-profiles
description: "Profile games across target hardware, presets, CPU, GPU and frame pacing."
---
# hardware profiles

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Confirm actual hardware before claiming results. For Marcus use the reported i7-12700KF, RTX 4070 Super and 32 GB RAM as a provisional development profile only. Set target-device budgets and representative low, mid and high scenarios. Record build, drivers, resolution, upscaler, caps, CPU, GPU, VRAM and storage.

## Verify
Repeat identical gameplay routes warm and cold. Check shader compilation, streaming, memory peaks and load times. Profile the limiting subsystem before lowering quality. Simulated presets cannot certify untested GPUs.

## Further reading
https://github.com/wolfpld/tracy/blob/master/README.md

## Local utility
Use contiguous positive frame intervals in milliseconds. Nearest-rank percentiles. Separate warmup and active gameplay. Frame intervals alone cannot identify GPU bottlenecks.

From this skill folder run `python scripts/performance_analyzer.py examples/performance_analyzer.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.

Read episodes in original order with zero-based frame index and elapsed milliseconds. Compare excess duration, contiguous frames and first-use markers.
