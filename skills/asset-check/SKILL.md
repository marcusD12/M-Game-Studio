---
name: asset-check
description: "Validate game assets, UVs, topology, imports and usage rights."
---
# asset check

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

Record source, creator, license, permitted distribution and attribution. Flag unresolved rights. Verify scale, axes, pivots, naming and collision.

## Optional stylization
Check sprite filtering, atlas bleed, consistent pixel density, palette and silhouette.

## Optional fidelity techniques
Inspect UV stretch, tangent seams, rig weights, texel density, texture compression and LOD transitions.

## Verify
Reimport a sample into the target runtime and compare at gameplay distance. Record memory cost. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://docs.blender.org/manual/en/latest/editors/uv/overlays.html
