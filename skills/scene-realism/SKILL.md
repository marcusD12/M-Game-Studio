---
name: scene-realism
description: Improve or build 3D game scenes, forest environments, racing visuals, wet materials, believable lighting, locomotion and chase cameras. Use for game graphics implementation or advice in Unity, Unreal, Godot, Three.js and Blender.
---
# Realistic Game

For the 12.0 benchmark, positional audio or paired graphics review follow ../game-director/references/river12.md. For realistic 3D work, vehicle handling, clothing, facial animation or contextual sound, use the relevant section of ../game-director/references/crossing.md. For realism requests cover all 33 settings with the 12.0 planner, apply the supported choices in the actual engine and report evidence and fallbacks. Preserve the requested style, including indie and party games. Use original fictional vehicles without real companies or badges. Keep simulation, sound, contacts and visible reactions synchronized.

For 3D production review follow references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow references/visual-production.md whenever producing visuals.

For environmental life, weather continuity or microscopic realism open ../game-director/references/life.md. Bind shared inputs to the scene and compare onset, persistence and recovery. Preserve the art direction.

For high-end graphics and matched renders consult references/production7.md. Choose the relevant shot test and production pass. For snow studies and paired_render follow the executable studies there.

For AAA visual work, alpine lakes, waterfall rendering, shader look development or temporal image quality, use references/visuals.md before selecting effects. Apply only relevant passes. Preserve user style and gameplay.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.
Forest and racing are optional reference recipes. Skip unrelated passes. For playful games test the core loop and rematch before graphics.
Match the user's scope. For implementation inspect the actual project, engine version, renderer, assets, units, target hardware and frame budget. Preserve controls, gameplay, saves and art direction. When only footage is available give a visible diagnosis and implementation plan. Never imply that a video is editable engine source. Use existing tools and licensed assets, record provenance, and disclose placeholders.

Capture a baseline and save a reversible change set. Lock the camera path, simulation seed, timeline and exposure for comparisons. Choose a profile from the brief or existing assets and state your choice.
- When explicitly stylized, party games prioritize distinct player silhouettes, readable hazards, broad material variation and stable multiplayer performance. Keep fog, grain and camera shake subtle or off.
- Semi-realistic co-op or horror uses localized atmosphere, believable wear, controlled lighting and readable interaction cues.
- Photorealistic exploration and racing prioritize scale, physically based shading, contact, movement and consistent reflections.

Use the relevant passes below. Treat values as starting points for the reference scenes. Adapt them to other settings. For a full showcase use all relevant steps in order, first locking movement and camera across versions.

## Forest progression
1. Keep the plain baseline. Instance 5–6 tree meshes thousands of times where area permits. Use seeded yaw, uniform scale 0.75–1.35, slight tilt and 4–5 m spacing between large trunks. Exclude the trail and camera corridor. Cluster grass, ferns, rocks and deadwood along edges. Use lighter distant meshes. Capture the populated stage with plain colors and shadows disabled.
2. Keep lighting fixed. Use CC0 sources such as Poly Haven when available. Check licenses. Assign base color in sRGB and roughness and normal data as linear maps. Verify normal orientation. Tile ground over 2–3 m and noise-blend muddy tracks into forest litter. Break repetition with dirt, decals and color variation.
3. Replace flat ambient and sky with an overcast HDR environment for both lighting and background. Aim cloud structure down the trail, dim visible sky independently, and match a soft shadow-casting light to the bright sky where required. Check trunk and hoof contact.
4. Darken exposed wet ground. Start near 60% of dry roughness on wet areas, preserving differences between cloth, bark, metal and sheltered surfaces. Mask puddles into depressions and tracks, roughness about 0.03 with tiny ripples. Use thousands of depth-tested camera-local streaks falling around 9 m/s with mild wind. Avoid indoor rain and foreground clutter. Spawn splashes on wet foot contacts. Inspect at phone size.
5. Keep the first 7 m nearly clear. Thicken horizon-tinted fog with distance and in low areas. Drift noise slowly to separate tree layers. Fall back to depth fog with noise if volumes exceed budget.
6. Compare ungraded and graded frames side by side. Apply AgX or ACES once. Preserve shadow detail, cool shadows slightly, warm highlights, add restrained warm fog glow, bloom, vignette and fine grain. Check skin, coat and foliage colors.

## Camera and movement
Start 4.7 m behind and 2.4 m above the subject with 64° vertical FOV. Convert if the engine expects horizontal FOV. Look ahead, damp follow motion independently of frame rate, sweep a sphere toward the desired camera, retract at obstacles and ease back after clearing. Keep shake and blur light and optional. Test turns, steep ground and narrow trees.
Match speed to stride length times stride frequency. Lock planted feet with IK and correct bend targets. Phase body lift, delayed head motion and secondary hair, coat or tail physics. For mounts synchronize rider pelvis with saddle and preserve gait-specific hoof timing. Inspect eight equally spaced side frames over a full stride. Correct sliding, reversed joints and intersections.

## Racing progression
Use the same recorded inputs and vehicle trajectory. Stage these twelve techniques separately for demonstrations.
1. Procedural noise at several scales breaks up asphalt without flickering.
2. Normal mapping adds shading detail to cracks and cliffs. Model silhouette changes.
3. Roughness maps distinguish dry lanes, damp patches and standing water.
4. Ambient occlusion grounds creases and barriers without dirty halos.
5. Soft directional shadows from a low sun establish tire contact. Check bias and distance.
6. A high-poly hero mesh improves curves and wheel arches. Use an original or authorized vehicle and reduce detail at distance.
7. Clear coat adds a second highlight to paint. Separate tires, glass and trim.
8. Planar reflection suits flat wet surfaces. Mask by wetness, limit resolution and exclude recursive passes. For hills use probes or screen-space reflections with offscreen fallback.
9. Volumetric fog separates distant mountains while keeping braking points visible.
10. Motion blur should follow velocity, preserving the HUD, vehicle and turns. Check wheel rotation against speed divided by radius in radians per second.
11. Emissive bloom gives boost flames a bright core and soft halo. Check clipping.
12. ACES filmic tone mapping balances sun, reflections and exhaust. Validate highlights during boost.

## Engine and performance checks
Use Three.js InstancedMesh in spatial batches, Blender Instance on Points for authoring, Unity instancing and LOD Groups, Unreal foliage or hierarchical instances, or Godot MultiMesh in cells. Confirm support in the active render pipeline. Verify exported scale, tangents, materials and animation in the runtime.
Consider baked or dynamic global illumination, parallax occlusion on close surfaces, subsurface scattering on skin or leaves, terrain blending, wind-driven foliage, occlusion culling, temporal anti-aliasing and bounded adaptive exposure only where useful. Check ghosting, popping and exposure shifts.
Measure CPU and GPU frame times, memory, draw calls and slow frames on the same route before and after. At 60 fps allow 16.67 ms per frame. Reduce expensive reflection updates, fog resolution, shadow range or particle overdraw according to measured cost. Retest. Never infer FPS from a still.
Inspect matched frames, rank up to five visible problems, fix one at a time and recapture. For comparison videos or detailed audits use visual-review when available. Report changed files, captures, measured costs and unverified items.

## References
Forest and racing passes adapt the supplied clips and ten prompts. For rendering research see https://www.advances.realtimerendering.com/ and https://pbr-book.org/4ed/contents .

For Higgsfield requests consult ../game-director/references/higgsfield.md for optional 3D setup and shot continuity. Keep local validation independent of cloud services.

For cinematic work apply the integrated 10.4 review in references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

For the rainy forest or a comparison against Forest-103.blend, read references/storm-study.md. Use the existing scene as the input to scripts/storm/refine.py. For other styles keep the production checks and preserve the approved art direction.

## 10.5 motion and surface review

Use the 10.5 path for a skinned character, contact measurement, wind, traceable PBR sets, puddle reflections or WebGL playback. The paired conversion accepts only the 10.4 forest as input. For other scenes adapt the review to the actual subject. See references/canopy.md when relevant.

## Character-only revision

When a player asset is the sole weak point, use an isolated replacement pass. Use the actual skin and ground probes where supported. See references/character-replacement.md for the fitting and evidence workflow.
