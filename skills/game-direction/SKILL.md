---
name: game-direction
description: "Design and implement the core playable loop, rules and win conditions for an original indie, party or realistic game."
---
# game direction

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

Identify the core verb, player count, controls, win or loss condition and replay incentive. Use existing project conventions. For a new project pick the simplest suitable engine available. When asked to build, implement a playable slice before art passes. Include start, play, outcome and clean restart. Test at least one win, loss or tie where applicable, plus consecutive restarts.

## Optional stylization
Optional mechanic for any art style, try a single-button dash between shrinking safe zones. Signal each collapse with a pattern, sound and anticipation. Distinguish players by silhouette, marker or pattern even in monochrome. Support the requested inputs, simultaneous actions and fair spawns. Keep eliminated players engaged and skip long resets. For pixel art use a consistent grid and integer scaling.

## Optional fidelity techniques
For a realistic game prototype movement, scale, camera and the central interaction in a greybox first. Add one representative finished area, then expand. For hybrids specify which layers get realistic treatment.

## Verify
Check if players can identify the objective, recover from mistakes and want a rematch. Report observed playtests separately from design hypotheses. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://docs.godotengine.org/en/stable/getting_started/first_3d_game/

## Production choices
Record the brief in one sentence, then list open decisions. A dark photorealistic party game can have slapstick physics. A cute solo game can have strict physics. Keep visual fidelity separate from hardware budget. Apply only relevant workflows.
- Prototype focuses on the fastest playable test of the risky mechanic. Defer art commitments.
- Indie prioritizes a small finishable feature set, licensed reusable assets and simple tooling. Any visual style is valid.
- Advanced isolates costly systems in a profiled vertical slice before expansion.
- Production requires build, regression, save migration, accessibility, licensing and release evidence. No external publication without authorization.
For a design request map each intended player experience to a mechanic, an emergent behavior and an observable playtest question. For implementation deliver a working path through the loop before polishing. Select relevant specialist skills by their descriptions, without forcing a fixed pipeline.
https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/
