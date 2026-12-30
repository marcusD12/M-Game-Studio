# The storm walk in 10.4

Use the storm walk to diagnose realistic 3D production. Preserve the project's individual style across all genres. Apply relevant techniques elsewhere only when the shot or gameplay calls for them. The 10.3 scene is a separate user asset. The plugin does not include that file.

## What to check first

1. Reopen a copy in a clean process. Check scale, origin, tangent orientation, the path and the top two corners at the nearest and furthest camera positions. Lock the camera, frame numbers, avatar motion and world time before comparing lighting. Keep a plain color capture without shadows. Evaluate material changes under that same light.
2. Check construction from silhouette inward. Start with a recognizable garment cut, shoulder width, strap path, knee clearance, boot sole and attached hardware. A narrow edge highlight should move with a seam. Check the garment in profile over a full stride. Model compression near cuffs, elbows and belt. Inspect attachment slip between pack and upper body. Use cloth simulation only after collision proxies fit. Pin shoulder seams and allow free hems to move. Cache the simulation before duplicating a shot. The sample uses shaped geometry and lagged motion.
3. Treat each ground sample as a measurement in meters. Use one UV scale for both sides of a noise mask. At the join, blend albedo, roughness and normal data with that same mask. Place water below raised areas, vary wetness by exposure and keep reflected light coherent with the visible sky. Compare standing water and damp mud under a moving highlight. Verify reflected geometry and shelter separately. The included reflection probe is a sky contribution for this view. It does not resolve nearby occluders.
4. Vary vegetation density at the patch level before randomizing individual leaves. Keep the route clear. Check crown transitions, texture shimmer, frond intersections, roots and the entire skyline in motion. Switch from detailed clusters to lighter geometry by projected size in the target engine. Keep stable seeds. Check shadows and camera motion at every transition.
5. For a walking character test both lateral drift and vertical clearance. Evaluate the collision surface with the exact render triangulation. Preserve both the grounding contact and the knee pole when the root moves. The sample measures one center point under each ankle. Long boots, heel roll and slopes also require heel and toe tests. Review splash timing at the actual contact location. Measure the overlap of wet and dry anchors before enabling mixed-surface effects.
6. Treat a simulation, a fast preview, an offline still and a gameplay build as distinct evidence. Inspect high-contrast frame pairs and watch at speed. Run actual frame timings on a named device before claiming playable frame rates. Profile render thread, GPU, texture residency and high-percentile frame times independently.

## Reproduce the study

Use Blender 4.3.2 and a fresh destination. From the scene-realism folder, run the following command on the separate original 10.3 study. Keep automatic execution disabled. The script creates an editable scene and a first-frame render.

    blender -b --disable-autoexec Forest-103.blend --python-exit-code 1 -P scripts/storm/refine.py -- new-study

The scripts expect the specific trail, vegetation and scene units in that input. For another project use the checklist and adapt the scene bindings deliberately. Keep the prior file. Opening Forest-104.blend already provides the revised shot. Do not apply the conversion twice.

The shader setup generates tileable PBR maps. Source colors are stored in sRGB. Scalars and normal maps use Non-Color. Dominant-axis UVs approximate local meters. Inspect seams, scale after instancing and normal orientation. Blender's supplied forest.exr by Greg Zaal, Poly Haven, CC0, is required when building. The saved shot packs the image. Sky darkening and the cooler color treatment are artistic adjustments. The environment is a forest photograph, not measured storm lighting. Flight of rain is a moving, periodically wrapped 3D streak field over an exposed trail. Roof collisions and shelter tests remain outside this fixture.

### Scan replacement

For verified local CC0 scans, append a dash and the path to a JSON manifest after the destination. Each key must appear in the surface palette. Example shape follows. Replace the illustrative filenames, scale and credit with the measured, authorized inputs.

    {"mud":{"source":"https://polyhaven.com/a/muddy_tracks","license":"CC0","credit":"REPLACE WITH VERIFIED CREATOR","tile_m":2.5,"normal_space":"OpenGL","base":"albedo.png","rough":"roughness.png","normal":"normal_gl.png"}}

Use separate square, power-of-two PNG or JPEG files under the manifest directory. Prepare 256–4096 px tiles. For this fixture prepare the two trail layers at 2.5 m per tile. The validator checks declarations, never ownership or actual scan scale. Check licenses, daylight baked into the base color, seams under raking light, roughness polarity, neutral normals and a 10 m calibration strip before accepting scans. Avoid double tire tracks and excessive darkness from baked ambient occlusion.

### Motion and verification

To render the side study, run Blender as above on Forest-104.blend with scripts/storm/stride_sheet.py and a new output directory. It isolates the character in a disposable process and never saves the changes. Inspect eight samples from a single stride. Frame 1 starts in stance.

For an offline 3D diagnostic movie, set TOOL to the absolute path of scripts/storm and DIRECTOR to the adjacent game-director/scripts directory. Use an empty output folder, Python 3 with Pillow and NumPy, FFmpeg and a C++17 compiler with OpenMP. Allow at least 5 GB of free storage. Use the export only on the matching study and read locally generated intermediate files.

    blender -b --disable-autoexec Forest-104.blend --python-exit-code 1 -P "$TOOL/export_walk.py" -- route
    cd route
    python "$TOOL/contacts.py" .
    g++ -O3 -std=c++17 -fopenmp "$TOOL/replay.cpp" -o replay
    OMP_NUM_THREADS=4 ./replay 1 240 all
    sh "$TOOL/encode.sh" "$DIRECTOR" result

The renderer shares a single evaluated transform stream across seven passes, reuses geometry buffers, uses depth-tested rain, samples the environment and approximates shading, occlusion, reflections and the final film curve. It culls distant instances, uses a perspective camera, and has no path tracing, full directional shadow maps, lens blur or game simulation. It is an offline sequence check. View the native Blender scene for detailed lighting. The 240-frame clip uses 30 fps and six left-to-right wipes of 21 frame intervals each. Adjacent runs must have specific frame numbers and all endpoints must match. The verification reads packed stage files before compression. Source layer declarations come from the render schedule. Do not infer stage content or artistic quality from matching records alone. Review the decoded movie, motion and every transition.

## Research and candidate assets

- [Sébastien Lagarde — Thin films and puddles](https://seblagarde.wordpress.com/2013/04/14/water-drop-3b-physically-based-wet-surfaces/)
- [Blender — Reducing noise and preserving highlights](https://docs.blender.org/manual/en/5.4/render/cycles/optimizations/reducing_noise.html)
- [Blender — Tangent normals and matching UVs](https://docs.blender.org/manual/en/5.2/render/shader_nodes/displacement/normal_map.html)
- [Poly Haven — Forest Floor, candidate scan](https://polyhaven.com/a/forest_floor)
- [Poly Haven — Muddy Tracks, candidate scan](https://polyhaven.com/a/muddy_tracks)
- [Poly Haven — Xanderklinge, candidate lighting](https://polyhaven.com/a/xanderklinge)
- [Blender — World lighting and backgrounds](https://docs.blender.org/manual/en/5.0/render/lights/world.html)
- [Guerrilla — Procedural placement in Horizon](https://www.guerrilla-games.com/read/gpu-based-procedural-placement-in-horizon-zero-dawn)
- [Blender — Adaptive sampling](https://docs.blender.org/manual/id/5.0/render/cycles/render_settings/sampling.html)
- [GPU Gems — Vegetation shading in Crysis](https://developer.nvidia.com/gpugems/gpugems3/part-iii-rendering/chapter-16-vegetation-procedural-animation-and-shading-crysis)
- [Epic — Motion blur and simulation timing](https://dev.epicgames.com/documentation/unreal-engine/setting-up-motion-blur?lang=en-US)
- [Blender 4.3 — Principled surfaces](https://docs.blender.org/manual/en/4.3/render/shader_nodes/shader/principled.html)
- [Garg and Nayar — Rain streaks](https://cave.cs.columbia.edu/Statics/publications/pdfs/Garg_TOG06.pdf#page=1)
- [Eurographics — Dynamic cloth wrinkles](https://diglib.eg.org/items/b49d82b6-969d-4928-9f0c-77822f573bd3)
- [Kovar et al. — Footskate cleanup](https://pages.cs.wisc.edu/~kovar/footskateCleanup.pdf#page=3)
- [Epic — Distance matching and stride warping](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-in-lyra-sample-game-in-unreal-engine)
- [GPU Gems — Photorealism in virtual botany](https://developer.nvidia.com/gpugems/gpugems2/part-i-geometric-complexity/chapter-1-toward-photorealism-virtual-botany)
- [Poly Haven — Asset licensing](https://polyhaven.com/license)
- [Blender — Packing external data](https://docs.blender.org/manual/en/3.6/files/blend/packed_data.html)
- [Blender — Bilateral filter](https://docs.blender.org/manual/id/4.0/compositing/types/filter/blur/bilateral_blur.html)
- [Blender — Ray type controls](https://docs.blender.org/manual/en/latest/render/shader_nodes/input/light_path.html)
- [Blender — Environment importance sampling](https://docs.blender.org/manual/en/latest/render/cycles/world_settings.html)
- [Epic — Virtual texturing budgets](https://dev.epicgames.com/documentation/unreal-engine/streaming-virtual-texturing-in-unreal-engine)
- [Epic — Foliage and temporal reconstruction](https://dev.epicgames.com/documentation/unreal-engine/temporal-super-resolution-frequently-asked-questions-for-unreal-engine?lang=en-US)
- [LearnOpenGL — Specular IBL](https://learnopengl.com/PBR/IBL/Specular-IBL)
- [Poly Haven — Rough Linen, candidate scan](https://polyhaven.com/a/rough_linen)
