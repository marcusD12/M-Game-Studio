---
name: unexpected-play
description: "Stress unusual player inputs, interrupted transitions and multiplayer edge cases."
---
# unexpected play

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Build a state-by-event matrix. Try simultaneous interact, disconnect during load, language change in pause, full inventory, skipped intro, controller swap and retry during results. Use disposable save fixtures and isolated test sessions.

## Verify
Assert one authoritative outcome, recoverable control, valid progress and no stuck timers. Minimize each failure to a repeatable sequence with seed, device, build and expected outcome.

## Reference
https://google.github.io/eng-practices/review/
