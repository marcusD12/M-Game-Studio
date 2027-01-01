---
name: level-validation
description: "Generate interiors, modular dungeons and balanced competitive maps with reproducible validation."
---
# level validation

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Choose a room graph and critical route before tile decoration. Match socket orientation, width and clearance. Propagate tile constraints, stop on empty domains and backtrack within a fixed budget. Fall back to a known valid layout. Flood fill from every spawn. For gates search state as (room, key set), adding inventory only at accessible pickups. Check objective and exit. Compare shortest travel times, resources and sight lines between competing starts.

## Acceptance checks
Sweep reproducible seeds and save the first failing seed, generator version, graph and constraint log. Test a key behind its own gate and a narrow opening. Revalidate after final collisions. Equal path length alone cannot establish fairness.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://github.com/mxgmn/wavefunctioncollapse/
- https://www.redblobgames.com/pathfinding/a-star/introduction.html?_bhlid=7b0128bed84ba6532835495cdfe31a662bd57b3a
