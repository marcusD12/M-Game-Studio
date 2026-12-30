---
name: npc-perception
description: "Build vision, hearing, last-known-position memory, stealth and believable enemy searches."
---
# npc perception

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
The Alien: Isolation developer account links noise to risk. A secondary analysis separates direction from local sensing. Keep pacing hints coarse and separate from confirmed evidence. Filter sight by radius, dot(forward, normalized offset) >= cos(half angle), then occlusion to visible body samples. Handle zero distance. Hearing events carry location, strength, age and obstruction. Track last observed point, confidence and uncertainty per sense. For positive half-life h use confidence = initial × 2^(-elapsed/h). Investigate reachable samples near that evidence, widen search then return to routine. No hidden target transform updates during search.

## Acceptance checks
Draw rays, heard locations and memory age. Break sight and silently turn behind a wall. Search should follow old evidence until new stimuli arrive. Compare loud and quiet traversal, decoys, expired clues and sensory cooldowns. Test equivalent timing across frame rates.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://blog.playstation.com/?p=127046
- https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
- https://dev.epicgames.com/community/learning/tutorials/586p/ai-perception-theory
