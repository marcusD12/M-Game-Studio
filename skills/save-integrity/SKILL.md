---
name: save-integrity
description: "Build resilient checkpoints, data migration, backup recovery and cloud save conflict handling."
---
# save integrity

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Separate machine settings from progress. Store schema version, stable item IDs, checkpoint ID and revision. Validate ranges and references before applying state. Write to a temporary sibling, flush, read back and validate, then use a platform-supported atomic replacement with a last-known-good backup. Chain migrations on copies. Preserve unknown future versions untouched. For divergent cloud saves retain both and offer meaningful progress details before destructive selection.

## Acceptance checks
Use disposable fixtures to interrupt each save phase, simulate full storage, truncated files, stale cloud copies, offline edits and old versions. Check progression and inventory survive migration without duplication and recovery never overwrites the only valid copy.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://partner.steamgames.com/doc/features/cloud?l=czech&language=english
