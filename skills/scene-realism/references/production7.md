# Graphics production • 7.0

Preserve the chosen aesthetic. Pick the most visible defect at actual game distance and implement one reversible pass in the available engine. Avoid automatic pipeline migrations. Never budget against generated frames. Record engine version, device, display, internal and output resolution, exposure, seed, camera path and time. Separate capability guidance, offline examples and executed runtime features.

## Research to original shot tests

The suggested shots are original exercises. The sources document specific techniques or presentation choices, without implying identical internal implementations.

### Red Dead Redemption 2
Rockstar discussed clouds, fog and indirect sky light together. Move a cloud over a snowfield. Check whether shaded ground retains sky tint and haze at sunset.
https://www.advances.realtimerendering.com/s2019/index.htm

### Alan Wake 2
NVIDIA documents full ray tracing. Move a flashlight across wet floorboards. Compare shadow attachment, light behind a door and residual trails at a fixed exposure.
https://www.nvidia.com/en-eu/geforce/news/alan-wake-2-dlss-3-5-full-ray-tracing-out-this-week/

### Cyberpunk 2077
Ray Reconstruction replaces conventional denoising stages in supported configurations. Pan past colored lettering on puddles and inspect reflection detail after the sign exits frame.
https://developer.nvidia.com/blog/generate-groundbreaking-ray-traced-images-with-next-generation-nvidia-dlss

### Horizon Forbidden West
Guerrilla describes voxel clouds visible from ground and flight. Fly through the cloud boundary, checking parallax, depth ordering and flicker in sunlit edges.
https://www.guerrilla-games.com/read/nubis-cubed

### Death Stranding 2
The PC team describes ultrawide support and multiple reconstruction options. Match a ridge walk across aspect ratios. Inspect outer edges for missing terrain and unstable hair.
https://blog.playstation.com/2026/02/24/death-stranding-2-pc-specs-detailed-out-march-19

### Forza Horizon 5
Use the official photography guide to study composition. Repeat a low tracking shot with fixed focal length. Rotate the key and verify the clear coat highlight flows over panels.
https://forza.net/news/forza-photo-guide

### The Last of Us Part II
Naughty Dog discusses character render targets for surface effects. Mask damp patches around cuffs, inspect the same pose under rotating light and verify effects persist across detail levels.
https://www.naughtydog.com/blog/naughty_dog_at_siggraph_2020

### Avatar Frontiers of Pandora
Massive describes ray-traced light under canopy and through openings. Walk from dense leaves to a bright clearing. Inspect shadow detail and GI lag after opening a door.
https://www.massive.se/article/snowdrops-ray-tracing-shines-a-light-on-pandora/

### Microsoft Flight Simulator 2024
Xbox describes small modeled terrain features. Descend from skyline to runway and inspect the handoff from coarse terrain to scattered pebbles.
https://news.xbox.com/en-us/2024/09/19/microsoft-flight-simulator-2024-preview/

## Production passes

1. Skyline and virtual geometry. Establish distant color bands and hero silhouettes first. Identify high-density static meshes in a capture. In supported Unreal projects test Nanite on one material family, retaining collision and fallback meshes. Inspect displaced bounds, thin surfaces, streaming stalls and masked overdraw. For other engines cluster by locality, use screen-size LOD with hysteresis and preload the next cell. Verify fast turns and teleport.
2. Scans. Capture licensed objects from overlapping angles in diffuse light with a scale marker. Remove baked shadows, repair missing undersides, calibrate units, bake high-to-low normals with matching tangent basis and author roughness separately. Check under a moving key. Keep unique landmarks and rotate reusable pieces only where orientation permits.
3. Cities and rooms. Generate stable parcel IDs, road setbacks, facade bays and floor heights from a persistent seed. Reserve door and stair clearance before furnishing. Use inexpensive parallax rooms for distant windows, swap to real rooms before crossing a threshold. Test corners, night silhouettes and unintended repetition. Exclude impossible sightlines and disconnected doors.
4. Weather. Store snow depth and wetness separately. Integrate precipitation times exposure less melt, drainage and evaporation over elapsed seconds. Clamp to material capacity. Shelter under roofs, run water downhill and retain tracks across chunk reloads. Compress powder, displace damp sand and add gloss to wet mud. Reduce disturbance with age. Check replay at two frame rates.
5. Ocean. Blend long directional swells and short ripples. Use shoaling near decreasing depth, add breakers near steep crests and advect decaying foam. Switch to underwater absorption by optical path length. Project filtered caustics only on submerged lit receivers with depth fade. Test half-submerged cameras, moving hulls and refraction leaks. Use scrolling normal layers and baked caustics as a lower tier.
6. Vehicle. Layer a tinted base, filtered metallic flakes and smooth neutral clear coat. Give windshield glass thickness or an explicit thin approximation, keep the cabin readable, and test at grazing angles. Separate paint transfer, scratches, exposed primer and geometry dents. Attach damage in local coordinates and verify it survives LOD changes.
7. Digital humans. Use neutral and expressive poses in a rotating key light. Inspect eyelid closure, tear line, iris depth, lip compression, jaw and cheek deformation. Drive wrinkle normals from expression weights. Preserve pore scale. Simulate hair guides and cloth proxies with pinned roots and collision margins. Reset velocities on teleports. Inspect shoulders in fast turns, wet clumping and strand-to-card transitions.
8. Destruction. Fracture by material and structural seams, anchor supports and group fragments. Trigger large motion first with contact dust, then fine debris. Cap active collision bodies and settle fragments. Preserve cover silhouettes when effects scale down. Test close walls and repeated impacts.
9. Fire and smoke. Tie emission, expanding gases, buoyancy and soot to a shared timeline. Let the light peak briefly before the smoke dominates. Match wind to vegetation. Use a localized fluid volume for hero shots and cached flipbooks for distance. Check light leaking through walls and excessive overdraw when entering smoke.
10. Light transport. Lock a converged offline reference and compare diffuse bounce, glass, reflection visibility and near-contact shadows separately. Check unsupported materials. Start from raster plus probes, then trace only the costly visual error. Enable neural reconstruction only on supported builds with valid depth, motion and exposure inputs. Compare cuts, reveals and HUD with frame generation disabled, then repeat with it enabled. Keep a tested fallback.
11. Cost. Warm up and repeat a fixed path. Compare CPU, GPU and presentation times separately. At 60 Hz one interval is 16.67 ms. For GPU pressure isolate one variable such as trace distance or volume resolution. For CPU pressure inspect streaming and active debris. Retain the cheaper variant when the extra detail is imperceptible in motion. Report actual hardware and unresolved defects.

## Executable studies

From scene-realism run `blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/snow.py -- NEW_DIR` in a fresh process. Optionally append a JSON file of [x meters, y meters, yaw radians] triples inside an outer list. Local forward is +Y. The five-meter patch has a Foot pressure shape key. Compare Before.png and After.png and edit Snow.blend. This is offline deformation with a fixed sun and camera. For runtime, stamp a tiled height texture at foot contacts, refresh normals and retain a low-resolution mask outside the camera radius.

From game-director run `python scripts/director.py suite capture.json --out NEW_DIR` with Pillow. Place PNGs beside capture.json. Example

```json
{"schema":1,"build":"snow","scenario":"matched","checks":[{"tool":"paired_render","data":{"pairs":[{"frame":1,"before":"Before.png","after":"After.png"}]}}]}
```

Append more frame records for motion. Optional gpu_ms per pair is [before,after] measured in milliseconds, supplied for every pair or none. Region is optional on data as [left,top,right,bottom] with exclusive ends. Peak MAE is the largest frame mean absolute RGB byte difference. Brightness change is signed luma change. Alpha is ignored. Positive GPU delta means a slower candidate. Only set limits for an approved budget or protected crop. A higher difference can be intentional. Inspect the peak pair and the sequence manually. Check matched transforms and seeds independently.

## Technical references

- Nanite Virtualized Geometry in Unreal Engine https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine
- Chaos Destruction - Geometry Collections https://dev.epicgames.com/community/learning/tutorials/yrXz/unreal-engine-chaos-destruction-geometry-collections
- Niagara Fluids https://dev.epicgames.com/community/learning/paths/mZ/niagara-fluids
- Hair Physics in Unreal Engine - Overview https://dev.epicgames.com/documentation/unreal-engine/hair-physics-in-unreal-engine-overview
- Panel Cloth Editor Overview https://dev.epicgames.com/documentation/unreal-engine/panel-cloth-editor-overview
- Procedural Content Generation Overview for Unreal Engine https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-overview-for-unreal-engine
- Shading Models in Unreal Engine https://dev.epicgames.com/documentation/unreal-engine/shading-models-in-unreal-engine
- Chapter 2. Rendering Water Caustics https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-2-rendering-water-caustics
