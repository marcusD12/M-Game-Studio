---
name: game-benchmarks
description: "Benchmark games and detect performance regressions across quality presets."
---
# game benchmarks

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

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
