---
name: procedural-worlds
description: "Generate seeded terrain, biomes, roads, towns and streamed chunks."
---
# procedural worlds

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.

For high-end graphics and matched renders consult ../scene-realism/references/production7.md. Choose the relevant shot test and production pass. For snow studies and paired_render follow the executable studies there.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Separate layout, traversal, dressing and gameplay random streams. Derive a stable seed from world seed, layer, coordinates and generator version. Evaluate shared borders in global space. Build elevation and moisture fields, classify biomes with transition bands, connect settlements with slope-aware routes, then scatter vegetation by spacing and exclusion masks. Stream by predicted movement with separate load and unload radii. Save edits as stable deltas.

## Acceptance checks
Generate adjacent chunks in opposite orders and compare seams and gameplay IDs. Reload with edits. Traverse at maximum speed and inspect stalls and collision readiness. Exclude decoration seeds from gameplay decisions.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-overview-for-unreal-engine
- https://www.redblobgames.com/pathfinding/a-star/introduction.html?_bhlid=7b0128bed84ba6532835495cdfe31a662bd57b3a
