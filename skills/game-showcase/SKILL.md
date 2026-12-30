---
name: game-showcase
description: "Produce synchronized gameplay comparison videos and staged graphics wipes."
---
# game showcase

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

Record deterministic inputs, transforms and timestamps before switching passes.

## Optional stylization
Show blockout, silhouettes, palette, feedback and polish while retaining identical gameplay.

## Optional fidelity techniques
Show geometry, materials, lighting, weather and grade with identical subject placement.

## Verify
Inspect alignment, wipe boundaries, export resolution and playback. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://docs.blender.org/manual/id/5.0/video_editing/edit/montage/strips/transitions/wipe.html

## Showcase
Record transforms and animation times once. Replay at fixed time steps with identical weather seeds and temporal warmup. Render cumulative passes separately. For forest use plain, full forest, textures, sky lighting, rain and wetness, fog, then grade. For racing use the requested stages of the same drive. Disable later effects and clear their history buffers in earlier passes. Include a matched ungraded/graded still pair.
For each transition composite synchronized frames A and B. Over 0.7 seconds move the dividing position from left to right across the width, showing B to the left and A to the right. Add a narrow luminous line and subtle falloff only during the sweep. At 30 fps use 21 frame intervals, at 60 use 42. Do not crossfade or offset the character. Inspect first, middle and last frames of every wipe for leaks and alignment. Verify exported duration, dimensions and playback. Keep silent unless audio is requested.
Inspect the actual final render before calling visual work complete. Deliver comparisons, remaining defects and measured performance if available. If rendering is unavailable state what remains unverified and give the exact capture needed.

For Higgsfield requests consult ../game-director/references/higgsfield.md for optional 3D setup and shot continuity. Keep local validation independent of cloud services.

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

## 10.5 motion and surface review

For the storm walk, use the upgraded geometry exporter with the skinned rig. Keep motion previews and native offline frames clearly labeled. Avoid using rigid-transform replays for animated surfaces. See ../scene-realism/references/canopy.md when relevant.
