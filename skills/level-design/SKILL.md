---
name: level-design
description: "Block out routes, landmarks, encounters, sightlines and balanced maps."
---
# level design

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Draw a directed route graph with each gate, return shortcut, viewpoint, encounter and rest. Establish one clear spatial anchor at each confusing junction. Compare fast exposed routes against slower protected ones. Use contrast, elevation and sound sparingly. Read references/levels.md for ten exercises.

## Verify
Walk both directions at actual camera height. Disable markers for a diagnostic pass. Test every spawn, required ability and return state. Check route time, exposure, dead ends, accessibility cues and shortcuts after unlocking.

## Further reading
https://book.leveldesignbook.com/process/blockout/wayfinding

## Local utility
Rectangular four-way grid with spawn S, exit E, floor . and wall #. Reports unreachable exits per spawn and floor unreachable from every spawn. Validate jumps and clearance separately in engine.

From this skill folder run `python scripts/map_validator.py examples/map_validator.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

require_all_cells=true also rejects orphan floor tiles. Default success tests exit access only.
