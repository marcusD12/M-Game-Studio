---
name: software-architecture
description: "Define ownership and boundaries for game systems and scene lifetimes."
---
# software architecture

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Map session, round and frame lifetimes. Assign each mutable fact one authoritative writer. Keep simulation callable independently from rendering and isolate storage or transport at boundaries. Prefer existing conventions. Introduce abstractions only for observed variation.

## Verify
Draw the state path for one feature, reset twice and reconnect. Verify one score commit, no stale references and no UI dependency in core rules.

## Reference
https://www.martinfowler.com/books/refactoring.html
