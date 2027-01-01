---
name: game-benchmarks
description: "Design repeatable gameplay routes and compare matched performance captures across builds or presets."
---
# game benchmarks

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

Record build, hardware, resolution, settings, seed and route. Warm up and repeat a representative trace three times when feasible.

## Optional stylization
Stress the busiest party round with all players and effects. Check controller response and repeated restart allocations.

## Optional fidelity techniques
Stress dense geometry, streaming boundaries and reflective weather. Record CPU and GPU timings separately.

## Verify
Report median and p95/p99 frame times, memory peaks and missed budget frames against 1000 / target FPS in ms. Separate measured data from estimates. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://docs.unity3d.com/kr/current/Manual/frame-timing-manager-counter-reference.html
