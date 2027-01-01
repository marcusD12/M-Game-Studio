---
name: encounter-director
description: "Pace co-op encounters, controlled difficulty and recovery intervals using observable player pressure."
---
# encounter director

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Booth's Left 4 Dead slides use survivor intensity to pace population. Build an original loop: buildup, short peak, wind-down, recovery. Track normalized damage, isolation and recent threats per active player. Smooth pressure with alpha = 1 - exp(-dt/tau) for positive tau. A maximum protects the most stressed teammate. Compare against a percentile for larger groups. Use separate enter and exit thresholds, dwell times and a hard concurrency cap. Stop new threats before timing recovery. Choose only reachable unseen entries with enough warning. Keep competitive rules symmetric unless explicitly designed otherwise.

## Acceptance checks
Replay seeded traces for quiet, sustained distress, separated players and late joins. Compare phase durations, active counts and time to relief. If no valid spawn exists, defer. Avoid increasing hidden damage to force a target win rate.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf
- https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
