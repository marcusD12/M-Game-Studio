---
name: production-director
description: "Review final readiness and deliver a playable game with verified evidence."
---
# production director

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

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
