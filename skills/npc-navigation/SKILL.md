---
name: npc-navigation
description: "Implement navmesh or grid navigation, local steering, dynamic obstacle handling and stuck recovery."
---
# npc navigation

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Choose grids for discrete movement and navmeshes for continuous walkable surfaces. Bake per radius, slope, step height and clearance. For four-way A* use Manhattan distance times the least step cost. Use zero if shortcuts invalidate that bound. Separate path corridors from local velocity selection. Prioritize collision avoidance over formation. Assign off-mesh traversal to a single controller. Monitor progress along path while commanded to move. Retry locally, then repath, then report unreachable with bounded backoff. Stagger expensive queries.

## Acceptance checks
Run narrow passages in opposite directions, closing doors, an isolated destination, moving platforms and disconnected islands. Compare a small path cost against uniform-cost search. Measure path latency and repaths per second. Inspect projected endpoints for wrong floors.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.redblobgames.com/pathfinding/a-star/introduction.html?_bhlid=7b0128bed84ba6532835495cdfe31a662bd57b3a
- https://github.com/recastnavigation/recastnavigation/blob/main/DetourCrowd/Include/DetourCrowd.h
- https://www.red3d.com/cwr/steer/gdc99/
