---
name: network-simulation
description: "Implement server authority, prediction, interpolation, reconciliation and bounded lag compensation."
---
# network simulation

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Sequence input commands with ticks. On the authoritative side validate ownership, legal transitions, time bounds and cooldowns. Predict owned movement locally. When a snapshot acknowledges sequence k, restore the authoritative state, discard inputs through k and replay remaining inputs without repeating one-shot effects. Interpolate remote snapshots behind current time using observed jitter. Cap extrapolation. For competitive hit tests bound history queries by the game fairness policy. Keep nondeterministic rigid bodies under one authority.

## Acceptance checks
Run latency, loss, reordering and duplication profiles. Log correction percentiles, buffer underflows, bandwidth and divergent outcomes. Simulate stale packets after respawn. Verify no duplicate scoring, item use or impossible movement.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html?source=post_page---------------------------
- https://gafferongames.com/post/snapshot_interpolation/
- https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine
