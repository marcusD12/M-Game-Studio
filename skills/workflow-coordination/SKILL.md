---
name: workflow-coordination
description: "Order dependencies and coordinate game production work without overwrites."
---
# workflow coordination

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Write a small task graph with affected files, inputs, owner, ready condition and acceptance test. Schedule high-risk dependencies first. Use one writer per scene. Keep generated changes separate from hand-authored assets. Work sequentially unless parallel work is authorized.

## Verify
Validate contracts at each merge, preserve user edits and record only the delta in project notes. Stop repeated retries that produce no new evidence.

## Further reading
https://google.github.io/eng-practices/review/

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
