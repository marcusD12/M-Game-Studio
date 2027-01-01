---
name: round-flow
description: "Implement minigame state machines, fair scoring, ties, quick rematches and spectator transitions."
---
# round flow

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Define setup, ready, countdown, active, resolve, results and rematch with explicit ownership. Tag input and events with round ID and simulation tick. Collect simultaneous outcomes before applying the tie policy. Commit scores once per round. Reset spawned objects, timers, subscriptions and RNG streams while retaining intended session progress. Handle join-in-progress as a declared spectator or safe spawn. Build a no-input timeout and a cancellation path.

## Acceptance checks
Replay two simultaneous finishes in reversed order, quit during countdown, disconnect the winner and trigger rematch repeatedly. Check one result per round, no stale callbacks and stable object counts.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking?l=english
