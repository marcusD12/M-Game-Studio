---
name: round-flow
description: "Implement minigame state machines, fair scoring, ties, quick rematches and spectator transitions."
---
# round flow

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Define setup, ready, countdown, active, resolve, results and rematch with explicit ownership. Tag input and events with round ID and simulation tick. Collect simultaneous outcomes before applying the tie policy. Commit scores once per round. Reset spawned objects, timers, subscriptions and RNG streams while retaining intended session progress. Handle join-in-progress as a declared spectator or safe spawn. Build a no-input timeout and a cancellation path.

## Acceptance checks
Replay two simultaneous finishes in reversed order, quit during countdown, disconnect the winner and trigger rematch repeatedly. Check one result per round, no stale callbacks and stable object counts.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking?l=english
