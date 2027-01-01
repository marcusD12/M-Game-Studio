---
name: development-recovery
description: "Protect working builds, progress and user edits during changes."
---
# development recovery

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Inspect status and distinguish pre-existing edits. Preserve a reversible patch and necessary untracked assets, metadata and disposable save fixtures before risky changes. Capture the working baseline and restore instructions. Avoid destructive bulk resets.

## Verify
Run old and new scenarios. Restore only affected assistant edits on a regression. Verify the baseline behavior and user changes survived. Rehearse save migration on copies.

## Further reading
https://www.martinfowler.com/books/refactoring.html

## Local utility
Compare post-load snapshots from disposable save fixtures to expected top-level fields. Does not open live saves or execute migrations.

From this skill folder run `python scripts/save_validator.py examples/save_validator.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

Null is rejected by default for checked fields. Declare exceptions in the nullable list.
