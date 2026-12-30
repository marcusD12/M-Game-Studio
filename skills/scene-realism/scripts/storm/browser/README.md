# Storm walk • Realistic Game 10.5

Extract the entire folder and open index.html in a recent desktop browser with WebGL 2 and hardware acceleration. Keep walk.js and shot.js beside the page. Allow the local geometry to load. No server, account, installation or internet connection is needed. The page sends no telemetry.

Press Play for the eight-second loop. Pause freezes the view. Restart returns to the first camera sample. A fixed 30 Hz source animation can be presented more than once at high refresh rates. Rendering runs on each browser callback. This is a fixed 3D camera benchmark, with no free-roam controls.

## Measure a device

1. Choose an internal render resolution and Scene reflections. Keep this page visible and the computer on the same power profile. Avoid background downloads, recording and other GPU workloads.
2. Select Run benchmark. Eight seconds of warm-up precede 24 seconds of capture. Switching tabs cancels the run. Save results writes a local JSON file with renderer details when available. It may identify the device.
3. Run again at the same resolution using Sky reflections. Repeat both modes at least three times, alternating order. Compare frame-interval percentiles and GPU times separately. Each mode changes reflection work only. Do not mix browser versions, resolution or device profiles.
4. An incomplete or highly undersampled run cannot establish sustained frame rate. A 60 Hz refresh interval is 16.67 ms. The callback interval includes browser scheduling and synchronization. CPU submission time measures JavaScript command submission. GPU queries cover rendering work and can be unavailable or invalidated. Neither is input latency. Browser results do not establish Unity or Unreal performance.

A software renderer starts at 800 × 500 in Sky mode and can be extremely slow. Reopen with hardware acceleration for target measurements. If the scene fails to load, verify all three files were extracted, try a current browser with WebGL 2 and check its graphics settings.

## Rendering

Source geometry, poses and camera transforms come from the revised Blender shot. This browser profile uses instanced meshes, conservative view and distance culling, 512 px material arrays, animated joint surfaces, vertex wind, a directional shadow map and optional 640 × 400 planar reflections. Shadow and reflection passes simplify the understory. Sky mode uses the HDR environment. Fog, wetness and exposure are approximations. The offline video uses a separate CPU renderer with ray intersections and temporal filtering.

The five surface sets and sky are CC0 assets from Poly Haven at https://polyhaven.com/license

- Muddy Tracks by Amal Kumar – https://polyhaven.com/a/muddy_tracks
- Forest Floor by eye-candy.xyz – https://polyhaven.com/a/forest_floor
- Bark Brown 02 by Rob Tuytel – https://polyhaven.com/a/bark_brown_02
- Mossy Rock by Rob Tuytel – https://polyhaven.com/a/mossy_rock
- Rough Linen by colormass and Rico Cilliers – https://polyhaven.com/a/rough_linen
- Overcast Soil (Pure Sky) by Jarod Guest and Sergej Majboroda – https://polyhaven.com/a/overcast_soil_puresky

The default hardware route uses full branch fans and a 1536 px shadow map. If SwiftShader, llvmpipe or another recognized software rasterizer is detected, the test uses thinner leaf clusters, fewer ground instances, a smaller shadow map and 320 × 200 scene reflections. This diagnostic tier can skip most poses on a slow host. Its reports are marked as software. They cannot be combined with hardware results.
