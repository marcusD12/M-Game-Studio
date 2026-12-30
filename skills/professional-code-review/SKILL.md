---
name: professional-code-review
description: "Review game code changes for maintainability, correctness and runtime regressions."
---
# professional code review

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Follow input to authoritative state to presentation. Inspect lifecycle, listener cleanup, frame dependence, hot-path allocation, null assets, save compatibility and error paths. Prioritize a reproducible defect over aesthetic preferences.

## Verify
Record severity, file, reproduction, consequence and smallest fix. Test a second scene load and a canceled action. Identify review-only findings separately from executed failures.

## Reference
https://google.github.io/eng-practices/review/
