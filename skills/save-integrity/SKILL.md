---
name: save-integrity
description: "Build resilient checkpoints, data migration, backup recovery and cloud save conflict handling."
---
# save integrity

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Separate machine settings from progress. Store schema version, stable item IDs, checkpoint ID and revision. Validate ranges and references before applying state. Write to a temporary sibling, flush, read back and validate, then use a platform-supported atomic replacement with a last-known-good backup. Chain migrations on copies. Preserve unknown future versions untouched. For divergent cloud saves retain both and offer meaningful progress details before destructive selection.

## Acceptance checks
Use disposable fixtures to interrupt each save phase, simulate full storage, truncated files, stale cloud copies, offline edits and old versions. Check progression and inventory survive migration without duplication and recovery never overwrites the only valid copy.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://partner.steamgames.com/doc/features/cloud?l=czech&language=english
