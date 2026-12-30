---
name: level-validation
description: "Generate interiors, modular dungeons and balanced competitive maps with reproducible validation."
---
# level validation

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Choose a room graph and critical route before tile decoration. Match socket orientation, width and clearance. Propagate tile constraints, stop on empty domains and backtrack within a fixed budget. Fall back to a known valid layout. Flood fill from every spawn. For gates search state as (room, key set), adding inventory only at accessible pickups. Check objective and exit. Compare shortest travel times, resources and sight lines between competing starts.

## Acceptance checks
Sweep reproducible seeds and save the first failing seed, generator version, graph and constraint log. Test a key behind its own gate and a narrow opening. Revalidate after final collisions. Equal path length alone cannot establish fairness.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://github.com/mxgmn/wavefunctioncollapse/
- https://www.redblobgames.com/pathfinding/a-star/introduction.html?_bhlid=7b0128bed84ba6532835495cdfe31a662bd57b3a

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
