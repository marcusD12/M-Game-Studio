---
name: game-direction
description: "Design and build original fun indie games, party minigames, realistic games or hybrids. Choose art direction and implement a playable loop."
---
# game direction

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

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
