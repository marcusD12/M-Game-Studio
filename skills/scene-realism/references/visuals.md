# High-end visual direction • 6.1

Define the hero subject, viewing distance, time of day, output display and budget. Keep the approved palette. Spend first on the strongest visible error. A dark party game can benefit from clean silhouettes and readable light pools without any photographic treatment. Work on a copy. Capture each change separately with matching transforms, exposure, seed and simulation time. Never present advice as a rendered feature.

## Reconstruct the visual progression

The supplied 47.7 s alpine reference shows displacement, procedural surfaces, leaf cutouts, instancing, soft shadows, transmission through thin forms, planar reflections, moving water, local mist and glow. Use this sequence to diagnose a new original scene. Never embed the source video in the plugin.

1. At thumbnail size read the peak, cliff lip, waterfall, boat and warm focal point. Break parallel edges. Displace rock silhouettes near the camera, blend to normal detail at distance. Use slope plus sheltered cavities for snow retention and directional erosion. Check for cracks at LOD changes.
2. Scatter trees in correlated patches by altitude, soil moisture and exposure. Keep negative space at the waterline. Vary crown width and age independently of hue. Anchor roots and mask wind at trunks. Preserve alpha coverage across mips and supply previous positions for animated vegetation when supported. Orbit against sky to expose sparkle.
3. Distinguish bark, petals, stone and thin leaves in backlight. Limit transmission to thin tissue. Check under an overcast sky and a low sun. Use a single world wind field with delayed responses in crowns, grasses, lake and spray. Avoid phase-locked waves.
4. Place broad sky fill, sun and local practicals. Check contact at foundations and under boats. Inspect bounce in shadow and gaps in occluders. In Unreal inspect Lumen Scene, Surface Cache and Reflection View before raising quality. Compare with a baked or offline reference at a locked exposure. Verify small emitters and offscreen objects.
5. Give a broad still lake one bounded planar reflection if affordable. Compare against probes with screen traces and optional ray hits. Pan until the lodge leaves frame and watch its reflection. Fade near screen boundaries to a valid fallback. Use shallow-water visibility, depth absorption, scattering, refraction and grazing Fresnel. Constrain refraction at silhouettes. Break reflections with two scales of wind-driven normals. Tie wakes to displacement and let them decay after a stop.
6. Build a waterfall from an accelerating sheet with irregular gaps, thinner strands, contact foam and downwind mist. Drive all layers from one impact mask. Advect foam away from collision points. Delay splash rings, fade particles at depth intersections and darken only splash-exposed stone. Inspect from the side for flat cards. Keep the spray core distinct from distant valley fog.
7. Grade depth in bands. Place low mist near water and lit cloud edges toward the sun. Match cloud shadows to wind. Avoid casting the same extinction twice. Move a bright light across fog and check for ghost trails. Lower history weight selectively or exclude a transient light from the fog injection where supported.
8. Carry a dusk-to-night transition through sky, windows, surface reflections and wet edges. Keep window frames readable before enabling bloom. Test dark adaptation entering the lodge. Inspect highlights and crushed blacks in SDR. For HDR validate actual display output, paper white and peak mapping on a compatible display. Never infer HDR brightness from an SDR PNG.
9. For close-ups separate skin oil from diffuse hue, vary roughness by region, preserve pore scale, use thickness-aware scattering, corneal highlights and a restrained tear line. Test hair anisotropy in a rotating rim light and cloth sheen at grazing angles. Check that distant hair cards retain coverage.
10. Match camera travel and lens. At native resolution first inspect high contrast railings, sparkling snow and moving hair. Compare upscalers with frame generation off. Check velocity, disocclusion and reactive masks on transparent spray before sharpening. Frames created by interpolation need a separate motion review. Keep UI sharp. Add restrained lens effects only after this pass.

## Implementation and evidence

Blender 4.3.2 tested. From scene-realism run `blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/materials.py -- NEW_DIRECTORY`. Use a separate process because the studio clears its temporary scene. Append Material from Surfaces.blend and inspect Surfaces.png. These four procedural starting points use object-space coordinates, assume applied scale and need art tuning. The lake is an opaque reflection swatch. Real water needs the depth and transmission work above. Bake color, roughness and tangent normals for engines where the node network cannot transfer. Use linear data for roughness and normals.

From game-director run `python scripts/director.py suite capture.json --out NEW_DIRECTORY` with Pillow and lossless 8-bit SDR frames beside the JSON. Example

```json
{"schema":1,"build":"baseline","scenario":"locked railing","checks":[{"tool":"sequence","data":{"frames":["01.png","02.png","03.png"],"region":[0,0,64,64]}}]}
```

Frames are chronological. Crop is left, top, exclusive right and bottom. Freeze motion, grain and exposure for a stationary control. Repeat with one variable enabled. Inspect peak_pair and compare peak_delta (mean absolute luma change at the worst transition on a 0–255 scale), brightness_span and near-black/white fractions. Use limits only after establishing a baseline. Motion and legitimate flashes can trigger peaks. Manually scrub pan and reveal tests for trails. Never label this proxy a ghost detector or HDR meter.

Use a repeatable camera path with still, slow pan, rapid turn, reveal and hard cut. Warm up and log CPU/GPU timings separately at fixed internal resolution. Compare frame times with the target (16.67 ms at 60 fps). For expensive effects isolate reflection updates, volumetric resolution, foliage shadow range and overdraw one at a time. Preserve silhouette, contact and readability first. Provide matched stills plus a moving crop and measured cost, or state the missing evidence.

## Research and engine routes

- Unreal water optics https://dev.epicgames.com/documentation/unreal-engine/single-layer-water-shading-model-in-unreal-engine
- Unreal GI and reflection diagnostics https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine
- Fog history https://dev.epicgames.com/documentation/unreal-engine/volumetric-fog-in-unreal-engine
- Exposure https://dev.epicgames.com/documentation/en-us/unreal-engine/auto-exposure-in-unreal-engine
- Material models https://dev.epicgames.com/documentation/unreal-engine/shading-models-in-unreal-engine
- Guerrilla Nubis cloud research https://www.guerrilla-games.com/read/nubis-cubed
- AMD reactive masks https://gpuopen.com/learn/ue-fsr/
- Godot depth reconstruction https://docs.godotengine.org/en/4.5/tutorials/shaders/advanced_postprocessing.html
- Three.js flat reflector https://threejs.org/docs/pages/WaterMesh.html
- Unity projects should check installed pipeline and package support before selecting HDRP water or a custom URP solution. Never migrate pipelines solely for a visual pass.
