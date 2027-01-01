---
name: npc-perception
description: "Build vision, hearing, last-known-position memory, stealth and believable enemy searches."
---
# npc perception

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
The Alien: Isolation developer account links noise to risk. A secondary analysis separates direction from local sensing. Keep pacing hints coarse and separate from confirmed evidence. Filter sight by radius, dot(forward, normalized offset) >= cos(half angle), then occlusion to visible body samples. Handle zero distance. Hearing events carry location, strength, age and obstruction. Track last observed point, confidence and uncertainty per sense. For positive half-life h use confidence = initial × 2^(-elapsed/h). Investigate reachable samples near that evidence, widen search then return to routine. No hidden target transform updates during search.

## Acceptance checks
Draw rays, heard locations and memory age. Break sight and silently turn behind a wall. Search should follow old evidence until new stimuli arrive. Compare loud and quiet traversal, decoys, expired clues and sensory cooldowns. Test equivalent timing across frame rates.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://blog.playstation.com/?p=127046
- https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
- https://dev.epicgames.com/community/learning/tutorials/586p/ai-perception-theory
