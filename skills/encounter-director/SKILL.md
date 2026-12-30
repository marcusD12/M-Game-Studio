---
name: encounter-director
description: "Pace co-op encounters, controlled difficulty and recovery intervals using observable player pressure."
---
# encounter director

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Booth's Left 4 Dead slides use survivor intensity to pace population. Build an original loop: buildup, short peak, wind-down, recovery. Track normalized damage, isolation and recent threats per active player. Smooth pressure with alpha = 1 - exp(-dt/tau) for positive tau. A maximum protects the most stressed teammate. Compare against a percentile for larger groups. Use separate enter and exit thresholds, dwell times and a hard concurrency cap. Stop new threats before timing recovery. Choose only reachable unseen entries with enough warning. Keep competitive rules symmetric unless explicitly designed otherwise.

## Acceptance checks
Replay seeded traces for quiet, sustained distress, separated players and late joins. Compare phase durations, active counts and time to relief. If no valid spawn exists, defer. Avoid increasing hidden damage to force a target win rate.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf
- https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
