# Character replacement and continuity

Keep the original scene. Work in a copy and retain the prior rig for animation transfer and rollback. When the character is the sole concern, lock the shot, terrain, weather, exposure, grade, truck or other props, and frame number. Set a budget for the intended camera and device. Keep deliberately simple styles intact.

## Build and fit

- Start from the approved silhouette and wardrobe. For a third-person trail shot inspect the back of the hood, strap tension, shoulder width, hips, leg separation and the ground line of the boots. Inspect front and profile independently. Check seams and folded fabric in neutral light before the final grade.
- Reuse owned geometry first. When generating with Tripo, request one complete clothed adult, clear gaps around arms and legs, a relaxed symmetric pose, readable surface details and individual material channels. Confirm task completion, export and decode support before claiming an asset is integrated. Preserve the source, UVs and vertex order. Verify units, up axis, normals, physical scale, skin indices, and color space. Textures and topology still need art inspection.
- Fit rest landmarks for this particular asset. Use measured hip, knee, ankle, shoulder, elbow and wrist points. Transfer the approved motion through rest-to-pose matrices. Drive a hood and pack from the torso with restrained delayed rotation. Hold hands clear of the pockets. Preserve the actual world trajectory. Keep the low-detail fallback out of the color, shadow and reflection passes whenever the replacement is visible.
- Correct influence boundaries on mesh neighbors. The optional NumPy function smooth_skin(weights, edges, editable, iterations=4, step=.5, limit=4) in scripts/smooth_skin.py returns a copy. Feed normalized vertex-by-joint weights, integer edge pairs and a Boolean vertex mask. Pin soles, equipment and unrelated garments. Keep only the edges that may share weight. Weld matching UV seam positions only after confirming they belong to the same piece. Check the result again after pruning and quantization. No global weld or automatic rig fitting is performed.
- Check animated poses in both the authoring application and runtime. Use consistent inverse binds, normalized weights and the same frame clock. Check straps, underarms, cuffs and hood edges while turning. A profile still cannot establish movement quality. Keep high resolution maps optional and measure runtime costs before approving a shipping asset.

## Evaluate a Blender export

Run from the scene-realism folder, substituting the project filename, mesh and actual first and last frame. Both commands read input without saving the scene. Write to fresh paths. A controlled Blender 4.3 example follows.

    blender -b --disable-autoexec Creek-Ranger.blend --python-exit-code 1 -P scripts/skin_probe.py -- "Ranger | Rain shell" 1 80 skin-report.json
    blender -b --disable-autoexec Creek-Ranger.blend --python-exit-code 1 -P scripts/contact_patch.py -- "Ranger | Rain shell" Trail sole-vertices.json ground.json

The first command requires one fixed-topology armature modifier with vertex groups, render and viewport evaluation aligned, and accurate scene units. It compares all evaluated edge lengths with the rest mesh and checks weight sums. Reject reordered indices. Absolute edge change is sensitive to mesh density. Inspect the reported worst edge and adjacent frames. Treat the 20 mm counter as a diagnostic specific to human-scale motion. Supply project bounds explicitly.

The second accepts world-Z ground and a JSON object with integer first and last fields and patches mapping labels to nonempty lists of unique vertex indices. Select tread vertices on the final topology. The reference package contains sole-vertices.json for its specific mesh. Rebuild the lists after any topology change. Use a single ground layer within one metre above and below each vertex. Stairs, bridges or moving platforms need surface selection and a local contact frame. Negative gap means penetration. Check heel strike, flat support, toe-off and swing separately. Correct only the violating frames, then recheck the full sequence. Measure horizontal slip and knee response separately. No face rig, cloth simulation, full collision coverage or performance verdict follows from these checks.

## Regression scope

Keep the legacy forest inputs and its 240-frame analyses available. For Ranger use character_skin on skin-report.json and browser_pacing on the hardware capture. The 80-pose browser benchmark exports version 10.6 and route creek-ranger. The regular 10.5 browser still exports its original schema. Do not mix their timing records or interpret a short capture as a performance pass.
