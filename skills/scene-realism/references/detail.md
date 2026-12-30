# v10 • Inspect the whole 3D frame

For each job choose the requested aesthetic and actual 3D workflow. Prioritize visible defects before adding detail elsewhere. A beginner benchmark remains a benchmark until a human evaluates it at the intended size. Preserve the user's reference, focal length, transform, exposure, seed and clock. Do not equate release numbers, polygon counts or passing software tests with art quality.

## A four-view review
Inspect the start, an early view, middle and end plus a moving pass. Compare raw and processed frames. Check all corners, mid-ground, silhouettes, foreground contacts and reflections. For a camera move follow each building with a separate box per sample when testing a specific feature. A fixed rectangle tests that part of the screen and may include other subjects. Preserve intentional negative space, depth blur and style. Mark missing views unverified. Keep an issue list with frame, object, cause, fix and remaining limitation.

## Build from silhouette to contact
1. Establish a skyline using varied roof heights, setbacks and street widths. Break continuous horizons. Build every visible return wall and roof. Use reference scale. Check the reflected view too.
2. Repeat a coherent floor height and bay spacing. Include unlit glazing, mullions, floor slabs, corner returns, balcony rails, parapets, equipment, maintenance paths and justified night accents. Keep egress and headroom plausible. Review a diagonal view. Hide backfaces only if cast shadows and reflections permit.
3. Base occupation on room groups. Offset curtains and vary emission by use. Avoid randomly floating rectangles, homogeneous brightness and building-wide glow. Model rooms at close range. The bundled tower study uses layered glass-like panels, blind details and light variation. These are shallow facades without furnished rooms.
4. At street height inspect door clearances, reveals, canopy supports, curb drainage, moving people, parked vehicles and lighting spill. At vehicle range examine body seams, glass depth, wheel clearance, brake hardware, reflection breakup and paint highlights. Flag proxies explicitly. Do not claim production-ready traffic from simple meshes.
5. For each important surface check scale, edge wear, roughness and normal detail under rotating light. Confirm material rights and source. Test wind response, skeletal movement and collisions if the scene requires them. Check for sudden detail changes in motion, subpixel sparkle and texture crawl. Assess actual performance separately from offline render cost.
6. Reuse repeating geometry or group opaque solids by block and material. Keep local bounds for culling. Compare draw counts, memory and timings on the target engine before introducing runtime proxy levels. Replace distant microgeometry with silhouette-preserving proxies only at tested transition distances. Never strip a skyline simply because it is far away.

## Dashboard
Run the adjacent game-director scripts/director.py suite with a fresh output directory and this example under the same evidence folder as the frames.

```json
{"schema":1,"build":"boulevard","scenario":"upper right","checks":[{"tool":"regions","data":{"samples":[{"name":"tower","frame":13,"box":[375,12,478,162],"file":"renders/0013.png"}]}}]}
```

Boxes use integer left, top, exclusive right and bottom in 8-bit SDR pixels, minimum 32 × 32. Use different sample names per subject. Each sample has 16 tiles. After median and Gaussian smoothing, quiet tiles have fewer than 4% of pixels with a two-pixel luma change of 14 or more. This heuristic can flag flat areas. Noise, foliage and overexposure can mislead it. Always examine the underlying image. Optional limits.max_quiet_tiles is a project-specific regression threshold only. Default is measured. Run scripts/region_test.py for fixture checks. Use scene3d, paired_render and sequence alongside regional review.

## Research basis
Epic's City Sample shows rule-based placement of city content. The Blender study uses its own seeded system. Epic's HLOD approach informs distant proxy choices. The bundled renderer groups static solids by tower and material, without an engine HLOD implementation. Blender linked copies share mesh edits. Make a unique copy before modifying one instance.

- https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration
- https://dev.epicgames.com/documentation/unreal-engine/hierarchical-level-of-detail-in-unreal-engine
- https://docs.blender.org/manual/en/5.0/scene_layout/object/editing/duplicate_linked.html
