---
name: asset-intelligence
description: "Source, inspect and unify licensed assets within the project budget."
---
# asset intelligence

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Inventory owned and project assets first. Compare free licensed resources, procedural variants, custom Blender work and generation before paid acquisition. Rank candidates on silhouette, unit scale, palette, UVs, rig, collider, draw cost, memory, rights and editability. Disqualify unresolved commercial rights for release.

## Verify
Import a representative asset in a sandbox scene. Compare close and distant views, animation and a collision test. Record measured import cost, attribution and provenance. Avoid bulk purchases and duplicating equivalent assets.

## Further reading
https://google.github.io/eng-practices/review/

## Local utility
Supply exported logical asset paths and a separate inventory. Check missing paths, blank licensing records and size budget. Does not verify rights or inspect binary meshes.

From this skill folder run `python scripts/asset_auditor.py examples/asset_auditor.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.
