---
name: network-simulation
description: "Implement server authority, prediction, interpolation, reconciliation and bounded lag compensation."
---
# network simulation

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Sequence input commands with ticks. On the authoritative side validate ownership, legal transitions, time bounds and cooldowns. Predict owned movement locally. When a snapshot acknowledges sequence k, restore the authoritative state, discard inputs through k and replay remaining inputs without repeating one-shot effects. Interpolate remote snapshots behind current time using observed jitter. Cap extrapolation. For competitive hit tests bound history queries by the game fairness policy. Keep nondeterministic rigid bodies under one authority.

## Acceptance checks
Run latency, loss, reordering and duplication profiles. Log correction percentiles, buffer underflows, bandwidth and divergent outcomes. Simulate stale packets after respawn. Verify no duplicate scoring, item use or impossible movement.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html?source=post_page---------------------------
- https://gafferongames.com/post/snapshot_interpolation/
- https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
