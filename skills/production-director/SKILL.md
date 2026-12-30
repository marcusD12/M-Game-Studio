---
name: production-director
description: "Review final readiness and deliver a playable game with verified evidence."
---
# production director

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Reconcile the build against the original promise, protected features, performance and release scope. Check user-facing controls, human playtests, asset rights and save paths. Link actual artifacts and distinguish missing evidence from defects.

## Verify
Run a final launch-to-exit path including failure, retry and return. State supported platforms, build identity, tested paths and residual risks. Preserve the last working build. Publishing or purchases require separate authorization.

## Further reading
https://google.github.io/eng-practices/review/

## Package inspection
Export relative paths from a clean staging folder. Compare with required scenes, content bundles, native libraries and licenses. Check path case, encrypted or missing files, debug artifacts, configuration and sensitive data.

## Verify
Launch isolated from the editor, test offline, first run, update and uninstall on supported platforms. Preserve rollback build. A manifest comparison cannot establish runtime success.

## Further reading
https://reproducible-builds.org/specs/source-date-epoch/

## Local utility
Compare relative paths from a required-file manifest and packaged inventory. Report exact missing paths, case mismatches, case collisions and unwanted suffixes. A clean list still needs a launch test.

From this skill folder run `python scripts/build_auditor.py examples/build_auditor.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
