---
name: game-lighting
description: "Light game levels and select shadows, GI or ray tracing."
---
# game lighting

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.

For high-end graphics and matched renders consult ../scene-realism/references/production7.md. Choose the relevant shot test and production pass. For snow studies and paired_render follow the executable studies there.

For AAA visual work, alpine lakes, waterfall rendering, shader look development or temporal image quality, use ../scene-realism/references/visuals.md before selecting effects. Apply only relevant passes. Preserve user style and gameplay.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

Establish subject, key light, fill and contact. Check the target renderer.

## Optional stylization
Use flat or baked light and contact blobs when clarity benefits. Keep hazards readable in shadow.

## Optional fidelity techniques
Compare probes, baked GI and dynamic solutions such as Lumen where supported. Use path tracing as an offline reference when appropriate.

## Verify
Inspect interiors, exteriors and moving subjects for leaks, noise and GPU cost. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?pubDate=20250317

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

## 10.5 motion and surface review

Compare nearby occlusion in standing water and reflected silhouettes before accepting a sky-only fallback. Match the color on horizon rays with the atmospheric attenuation on distant geometry. See ../scene-realism/references/canopy.md when relevant.
