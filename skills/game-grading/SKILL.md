---
name: game-grading
description: "Tune game color grading, exposure, bloom and post-processing."
---
# game grading

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.

For AAA visual work, alpine lakes, waterfall rendering, shader look development or temporal image quality, use ../scene-realism/references/visuals.md before selecting effects. Apply only relevant passes. Preserve user style and gameplay.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

Capture an ungraded baseline. Apply one output transform and protect UI.

## Optional stylization
Preserve palette separation and outlines. Disable photoreal effects by default for pixel art.

## Optional fidelity techniques
Control highlights with filmic mapping, bound exposure changes and use subtle glow.

## Verify
Compare matched frames and dark-to-light motion. Check clipping, ghosting and player identification. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://dev.epicgames.com/documentation/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine?application_version=5.9

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.
