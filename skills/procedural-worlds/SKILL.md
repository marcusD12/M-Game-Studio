---
name: procedural-worlds
description: "Generate seeded terrain, biomes, roads, towns and streamed chunks."
---
# procedural worlds

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.

For high-end graphics and matched renders consult ../scene-realism/references/production7.md. Choose the relevant shot test and production pass. For snow studies and paired_render follow the executable studies there.

## Apply
Separate layout, traversal, dressing and gameplay random streams. Derive a stable seed from world seed, layer, coordinates and generator version. Evaluate shared borders in global space. Build elevation and moisture fields, classify biomes with transition bands, connect settlements with slope-aware routes, then scatter vegetation by spacing and exclusion masks. Stream by predicted movement with separate load and unload radii. Save edits as stable deltas.

## Acceptance checks
Generate adjacent chunks in opposite orders and compare seams and gameplay IDs. Reload with edits. Traverse at maximum speed and inspect stalls and collision readiness. Exclude decoration seeds from gameplay decisions.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-overview-for-unreal-engine
- https://www.redblobgames.com/pathfinding/a-star/introduction.html?_bhlid=7b0128bed84ba6532835495cdfe31a662bd57b3a
