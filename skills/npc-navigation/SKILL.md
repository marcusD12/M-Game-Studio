---
name: npc-navigation
description: "Implement navmesh or grid navigation, local steering, dynamic obstacle handling and stuck recovery."
---
# npc navigation

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Choose grids for discrete movement and navmeshes for continuous walkable surfaces. Bake per radius, slope, step height and clearance. For four-way A* use Manhattan distance times the least step cost. Use zero if shortcuts invalidate that bound. Separate path corridors from local velocity selection. Prioritize collision avoidance over formation. Assign off-mesh traversal to a single controller. Monitor progress along path while commanded to move. Retry locally, then repath, then report unreachable with bounded backoff. Stagger expensive queries.

## Acceptance checks
Run narrow passages in opposite directions, closing doors, an isolated destination, moving platforms and disconnected islands. Compare a small path cost against uniform-cost search. Measure path latency and repaths per second. Inspect projected endpoints for wrong floors.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.redblobgames.com/pathfinding/a-star/introduction.html?_bhlid=7b0128bed84ba6532835495cdfe31a662bd57b3a
- https://github.com/recastnavigation/recastnavigation/blob/main/DetourCrowd/Include/DetourCrowd.h
- https://www.red3d.com/cwr/steer/gdc99/
