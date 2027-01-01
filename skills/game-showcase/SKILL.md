---
name: game-showcase
description: "Produce synchronized gameplay comparison videos and staged graphics wipes from matching replay timelines."
---
# game showcase

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.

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
