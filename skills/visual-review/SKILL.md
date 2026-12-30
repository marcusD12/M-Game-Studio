---
name: visual-review
description: Inspect game screenshots and gameplay videos, rank visual defects, verify animation, and produce synchronized before-and-after renders or wipe videos for game graphics work.
---
# Realistic Game visual review

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.

For high-end graphics and matched renders consult ../scene-realism/references/production7.md. Choose the relevant shot test and production pass. For snow studies and paired_render follow the executable studies there.

For AAA visual work, alpine lakes, waterfall rendering, shader look development or temporal image quality, use ../scene-realism/references/visuals.md before selecting effects. Apply only relevant passes. Preserve user style and gameplay.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.
Judge intentional stylization against its own goals. Check readability, feedback and fairness before surface detail.
For footage, sample the start, every transition, motion extremes and ending. Inspect at native size and intended display size. Separate compression artifacts from probable engine defects. Give timestamps and image locations. Do not infer frame rate performance, shader implementation or hidden geometry from appearance alone.

For a project, capture the final gameplay viewpoint before edits. Rank the five most distracting visible problems by gameplay impact, prominence and persistence. Give location, evidence, likely cause, proposed change and acceptance test. Report fewer if fewer are supported. Check contact shadows, repeated patterns, scale, wetness, distant layers, clipping, silhouette, animation and UI readability. Check turns and occlusion in motion. For a gait review show eight side frames across a cycle without repeating the endpoint. Track a planted foot against a fixed ground mark.

When editing is requested, change only the highest-ranked outstanding defect. Recapture with identical lens, pose, time, seed, resolution and exposure. Compare crops and the whole frame. Keep the change only if it improves the target without unacceptable regressions. Otherwise undo only your own change and try a different method. Repeat down the list. Preserve the original and a record of accepted changes.

## Showcase
Record transforms and animation times once. Replay at fixed time steps with identical weather seeds and temporal warmup. Render cumulative passes separately. For forest use plain, full forest, textures, sky lighting, rain and wetness, fog, then grade. For racing use the requested stages of the same drive. Disable later effects and clear their history buffers in earlier passes. Include a matched ungraded/graded still pair.
For each transition composite synchronized frames A and B. Over 0.7 seconds move the dividing position from left to right across the width, showing B to the left and A to the right. Add a narrow luminous line and subtle falloff only during the sweep. At 30 fps use 21 frame intervals, at 60 use 42. Do not crossfade or offset the character. Inspect first, middle and last frames of every wipe for leaks and alignment. Verify exported duration, dimensions and playback. Keep silent unless audio is requested.
Inspect the actual final render before calling visual work complete. Deliver comparisons, remaining defects and measured performance if available. If rendering is unavailable state what remains unverified and give the exact capture needed.

## Reference
The five-defect review and eight-frame test come from the supplied guide. Wipe editing reference at https://docs.blender.org/manual/id/5.0/video_editing/edit/montage/strips/transitions/wipe.html

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

For the seven-pass forest follow ../game-director/references/operations.md for forest_replay. Inspect outside the glow band on all lossless transitions, then review the line and encoded motion. Label isolated pairs as samples.

For realistic forest revisions see ../scene-realism/references/storm-study.md. Compare matched frames, upper corners and a moving crop of the trail. Keep offline study evidence separate from runtime claims.

## 10.5 motion and surface review

Check the horizon, upper canopy and moving puddle highlights. Separate static subpixel flicker from disocclusion, then inspect full-speed playback. Ask for the target-machine measurement only if it cannot be obtained directly. See ../scene-realism/references/canopy.md when relevant.

## Character-only revision

Use a locked camera and identical pose, then inspect behind the shoulders, both profiles, and moving shadows. Report residual intersections. See ../scene-realism/references/character-replacement.md for the fitting and evidence workflow.
