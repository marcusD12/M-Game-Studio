# Realistic Game 10.5 • local operations

Run from the game-director directory of the fully materialized plugin. Keep all sibling skills at their packaged paths. Use Python 3.10+ without optimization. The suite reads only named evidence, runs packaged checks and writes a new output directory. Review any external project before running its code. Use a disposable copy for tests. The lab starts only the included Godot scripts on IPv4 loopback. A cloud client that exposes only instructions cannot run the scripts without a local copy. Do not claim engine access based on a file marker.

## Commands
- python scripts/verify.py runs numerical, scenario and regression fixtures without loading a game.
- python scripts/director.py scan PATH_TO_PROJECT --out inventory-01 lists project markers, top-level declared package names and asset counts. It does not install or inspect the contents of dependencies.
- python scripts/director.py lab --repeat 3 --out lab-01 runs 24 four-process sessions and one input probe. Requires godot or godot4 for Godot 4.x. The local fixture verifies one score after three peers each retry. Separate cases inject duplicate host grants and a client fault. A pass means the expected fault classification was observed. It does not prove a user's multiplayer game works.
- python scripts/director.py simulate --seed 6 --out sim-01 exercises a synthetic input ownership model. It has no access to the game.
- python scripts/director.py suite examples/round.json --out round-01 evaluates supplied records.
- python scripts/director.py suite examples/recovery.json --out recovery-01 checks interruption, save continuation, network acknowledgements, evidence coverage and memory.
- blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/blender_inventory.py -- inventory.json inspects the default scene. To inspect an authorized copy put its .blend path after --disable-autoexec before --python-exit-code. Output lists source triangles, UV sets, transforms, material slots and missing external images. This excludes evaluated modifiers and licensing.

Open dashboard.html in the new directory to filter and expand the checks. results.json contains schema, toolkit, scenario and check rows in [name,status,evidence] order. Exit 2 indicates blocked or incomplete evidence. Exit 1 indicates at least one failure without an incomplete check. Exit 0 means no such issues. A measured result has no acceptance threshold. Never use exit 0 as general release approval. Legacy utilities retain their original CLI behavior.

## Evidence contract
Use one suite per build and scenario. Name checks with tool plus file (relative JSON under the suite root) or inline data. Numeric top-level report values can have inclusive upper limits through limits. Require nonempty checks. Keep logs pseudonymous and omit private text, credentials and voice. Use stable IDs as strings. Normalize only fields with known units and types. Keep original logs for diagnosis. Separate incomplete from failure. Mark irrelevant checks outside the suite with a reason.

Tools accept the 10 existing JSON analyzer stems and their sibling examples. Additional tools:
- trace consumes events (array of the game-regression trace objects). timing consumes csv (relative CSV path per player-frustration).
- round is specific to the included one-point finish test. It checks all four roles, integer points 0–1000, r1, award history and final score. For real projects use independent approved rules, tie policy and event IDs. Do not use this fixture as a generic oracle.
- controllers, graph, localization, journey, recovery, memory, network and quality have input examples in the two suites. Use seeds with maps containing graphs identified by seed. Graph keys are reusable, objectives checked individually and states capped at 50,000 per start. Require engine clearance checks separately. Journey returns the failing prefix, not a mathematically minimal reproducer. Network IDs refer to sends and acknowledgements on the same monotonic clock in milliseconds. Close the observation window before evaluating unacknowledged packets. Memory growth alone cannot diagnose leaks.
- Use consistent IDs throughout each controller trace. Numeric 1 and text "1" are ambiguous within the device namespace or within the seat namespace, including after a reconnect. Use distinct labels such as "pad-1" when two sources genuinely differ. Ambiguous evidence returns incomplete.
- Supply spawns, goals, per-node key lists and per-edge requires as arrays of nonblank string labels. Use an array of edge objects per node, each with a string to field. All branches are validated before breadth-first search. Search ends per spawn once every goal has a shortest path or the reachable states are exhausted. The 50,000-state limit applies to expanded states per spawn.
- Network logs require finite nonnegative millisecond numbers for every send and acknowledgement, including unacknowledged sends and duplicates. Each acknowledgement must refer to a known packet and be at or after its send time. Compute the unacknowledged fraction from the missing count divided by sends. Inclusive thresholds accept equality.
- Run python scripts/reliability_test.py for the controller, packet and graph regressions. These are offline checks of supplied evidence.

- image accepts baseline and current local image paths, optional region [left,top,right,bottom] in pixels (exclusive right and bottom), tolerance (0–255 per channel) and max_fraction (0–1). Use Pillow. Capture the same camera and resolution. Protect small HUD regions independently. Never auto-approve a new reference.
- asset accepts file for a local PNG, JPEG, WebP (Pillow), PCM WAV, GLB or glTF. Header and inventory checks do not replace full Khronos validation. Run only on trusted, size-bounded assets.
- localization accepts optional bounds array containing id, text_width, width, text_height, height. Compare named placeholders and actual text measurements. Manually check mixed Arabic, numbers and player names for joining and direction. Pseudo-localization catches expansion only.
- quality uses the supplied weighting, scores 0–4 and evidence labels. Set required and minimum on mandatory criteria. Missing human evidence cannot be replaced with bots. Do not certify a release from the weighted subtotal.

## Evidence integrity in 12.0.6

- Give repeated tools distinct string check IDs. Duplicate IDs invalidate every affected row. When a top-level payload build is supplied, the suite compares it to its build before dispatch. Without a build tag the source cannot be independently attributed. Use one scenario per suite.
- A leave record may omit its seat. A supplied seat must match the device. Use expected_count for the final roster. Match each bounds ID to a key in the base locale. Use integer pixel boxes, numeric tolerances and distinct files across a declared comparison range.
- For controller, map and asset checks put extra context under metadata. Supply require_all_cells as a boolean and total_budget_bytes as an integer. A quality criterion accepts name, weight, rating, evidence, source, human_required, required, minimum and metadata. Unknown options there invalidate the evidence. Keep project context in metadata.

## Routing evaluation

Use python scripts/routing.py --handoffs to export the task pairs in handoffs.md. Each pair tests the lead first, then a different consumer. The lead case tests stopping before the extra request. The transfer case tests both in order. Collect actual choices for fresh prompts separately. Run python scripts/routing.py --handoffs --observed FILE for these IDs only. Duplicate JSON keys are rejected. The standard 800-case mode keeps its previous IDs and unordered comparison. Record the plugin version with observations and recapture if any prompt changes.
python scripts/routing.py emits 800 starter cases to stdout. Capture the output as JSON. These are templates derived from descriptions, not an independent benchmark. Replace paraphrases with real held-out user phrasings before evaluating a host. Never expose expected answers to the evaluated agent. Feed a separate JSON object mapping case IDs to observed workflow name arrays via --observed FILE. Exact-match scoring is diagnostic only. Grade file scope, side effects, actual outcomes and skipped tasks separately. Never run real edits on a live project as a routing test.

## Further references
https://developers.openai.com/blog/eval-skills
https://json-schema.org/understanding-json-schema/reference/numeric
https://docs.godotengine.org/en/stable/classes/class_json.html
https://docs.godotengine.org/en/stable/classes/class_input.html
https://hypothesis.readthedocs.io/en/latest/stateful.html
https://github.com/KhronosGroup/glTF-Validator

## Integrated 3D evidence
Run scene-realism/scripts/scene_check.py inside Blender as described in visual-production.md. Place the resulting JSON, capture folders and suite file under a common evidence directory. Example

```json
{"schema":1,"build":"candidate","scenario":"matched","checks":[{"tool":"scene3d","file":"check.json"},{"tool":"paired_render","data":{"pairs":[{"frame":13,"before":"old/0013.png","after":"revised/0013.png"}]}},{"tool":"sequence","data":{"frames":["revised/0001.png","revised/0038.png","revised/0075.png"]}}]}
```

Add environment, timing and gameplay records from the same build when available. Run director.py suite and review each row independently. Scene warnings fail structural review and need human inspection, including possible false alarms for instances. Missing evidence remains blocked or incomplete. Clean structure is measured only. Never infer FPS, quality or temporal stability from sampled stills. Compare raw renders at fixed sampling and camera. Also feed an identical source into both cleanup versions. Use warmup and repeated alternating trials. Record median, device and limits. Shared box meshes require making a single-user copy before unique mesh edits. Palm leaf batches retain per-tree variation.

## 10.4 stability
Run python scripts/stability_test.py with assertions enabled. Invalid controller identifiers give incomplete evidence. Use nonnegative integer IDs or trimmed nonempty strings, consistently typed, and an integer expected_count. Supply the correct seat on join and action. Check real devices separately.
Localization compares common printf types, precision, positional indices and brace fields. Automatic positions retain order. Named or explicitly numbered fields may move. Escape literal percent signs as %% in format strings. Review ICU, custom templates, rich text and RTL rendering in the target application manually.

Use inclusive minimums for higher-is-better metrics and maximums for lower-is-better metrics. The legacy limits key remains an alias for maximums. Quality coverage uses 0–1 and assessed_percent uses 0–100. Quality score and coverage ceilings now return incomplete. Replace old ceilings with explicit minimums. A partial weighted score needs an explicit coverage floor for threshold evaluation. Require coverage 1 for full review. Missing mandatory evidence blocks a result. A measured result has no passing threshold. No automation verifies the authenticity of supplied evidence.
Example check

```json
{"tool":"quality","data":{"criteria":[{"name":"lighting","weight":1,"rating":3,"evidence":"fixture"}]},"minimums":{"assessed_percent":90,"coverage":1}}
```

This fixture scores 75 and must fail. Preserve failed attempts and rerun into a fresh output directory after fixing evidence. Recheck the affected path and any dependent checks.

## 10.4 integrated review
Read scene-realism/references/visual-production.md in the adjacent skill for camera and subject conventions. A scene3d record with art_review notes remains measured even when numerical ceilings are met. Inspect the flags and retain all failures. Use separate quality criteria for silhouette, surface detail, lighting, motion coherence and timing. Give each a unique name. For final approval use required and human_required with a score floor, full coverage and actual reviewer evidence. Keep technical checks separate and never promote measured, incomplete or blocked to artistic approval. Old structural reports without settings or motion remain readable and give no evidence for those topics.

## Forest replay validation in 10.4

Run python scripts/forest_test.py with Pillow installed. Its fixture() returns example synthetic input. For real footage supply measured runs through a suite job {"tool":"forest_replay","file":"record.json"}. Keep files under the suite directory. Never substitute fixture values for measured evidence.

- Provide integer first, count and fps, a finite nonnegative slip_limit_m chosen for the project, six ordered inclusive [start,end] pairs in wipes and a runs object. Each wipe spans 21 intervals at 30 fps or 42 at 60. Each run must cover the entire range in order. Keys are plain, forest, textures, sky, rain, fog, grade. Each frame has integer frame and layers, an ordered cumulative array excluding plain. For example the textures layer list is ["forest","textures"].
- Store camera as 16 world matrix values, root as three world coordinates, vfov in degrees and pose as a nonempty signature derived from evaluated joint transforms. Quantize consistently before export. Copying expected metadata defeats the check. Measure each pass independently. Feet are an object keyed L and R, each with boolean down and wet and a three-value point in meters. Use a stable planted anchor on static ground. Start before the first landing. Record both feet landing and at least one wet contact. splashes lists sides starting an effect on this frame. Emit once at each wet touchdown from the rain pass onward. Compare each stance against its initial position. Bone roll and moving platforms require separate analysis.
- Optional pixels contains six arrays in wipe order. Supply one object per frame including both ends with frame, before, after and output. Use distinct lossless RGB files, identical dimensions, a left-to-right linear cut and integer band_px for the glow half-width under 10 percent of frame width. Inspect the luminous line, source content and encoded playback manually. Zero pixel_frames means only metadata was supplied. Missing evidence is incomplete. A measured outcome alone cannot certify stability.
- paired_render now accepts first and count together for ordered consecutive coverage. Without them the result covers samples only. Review missing frames, contact errors and stage leaks before accepting any comparison.

For the original benchmark, see ../../scene-realism/references/storm-study.md for offline capture and full-frame checks. Explicitly label the shared transform stream. The wipe check measures boundary matching. It cannot certify the renderer, character or artistic quality.

## 10.5 walking and browser evidence

Use walk_mechanics on contacts.json from the upgraded shot or assess.py after reopening it. It checks actual separation of adjacent bones, the nearest cloth ring to the joint, knee direction, support-point clearance, root pinning and upper branch motion. The supplied limits apply to this shot. A remaining tread-depth note keeps the result measured until reviewed. Never interpret a small support-point error as full sole contact.

Use browser_pacing on the JSON exported by the 10.5 benchmark. The validator recomputes percentiles from raw browser intervals, rejects malformed or contradictory summaries, and marks software or insufficient coverage incomplete. GPU timings are optional. If the device or browser did not provide them, a separate GPU threshold cannot pass. Compare repeated runs per mode on the same renderer, power state, resolution and route.

Example job in a schema 1 suite

    {"schema":1,"build":"10.5.0","scenario":"Forest walking route","checks":[{"file":"contacts.json","tool":"walk_mechanics"},{"file":"capture.json","tool":"browser_pacing"}]}

Run python scripts/field_test.py for synthetic controls. Do not treat generated traces or a valid JSON schema as hardware evidence.

## Character skin and route compatibility

Read ../../scene-realism/references/character-replacement.md for the two Blender exports. Use character_skin with a skin_probe.py file. The report identifies the largest edge extension and its frame, the maximum compression, influence count, invalid sums and missing weights. A project may use the following schema 1 check for a four-influence 80-frame shot.

    {"tool":"character_skin","file":"skin-report.json","minimums":{"frames":80},"maximums":{"max_influences":4,"peak_extension_mm":20}}

Review the ground file separately. The browser_pacing validator recognizes the 10.6 creek-ranger route with 80 poses and requires coverage of at least 75 distinct poses in addition to the general timing checks. The original 10.5 route keeps its 240 poses and previous thresholds. Do not reuse the original walk_mechanics thresholds for a partial shot. Run scripts/skin_test.py and scripts/field_test.py for regression controls.

## 12.0.6 production checks

- Reject negative ticks, repeated map seed identifiers and unknown multiplayer options. Use peers, ticks and optional integer_fields at the top level. Put run metadata outside the payload. Keep identifiers consistent across runs.
- For browser_pacing, retain callback, CPU and GPU samples in submission order. Record zero-based submission IDs when available. Legacy samples must match distinct visits in order. CPU work before the final callback must fit the measured interval span with 2 ms for timer rounding. Treat the last submission as a boundary sample. Capture stalls separately. A plausible trace still needs device provenance.
- Use the returned value of review(plan, index) for the current graphics evidence. Each review is independent, including when a prior result is supplied as the plan.
- Rebuild the Crossing benchmark from its three signed geometry inputs as in river12.md. Enter the cab, release the throttle, lose focus, resume and start without driving. Expect finite speed, idle RPM, a single ignition cue and a usable throttle. Recheck with brake alone and touch input. After reset compare event counts and exported windows. Run node scripts/crossing_test.js for sparse controls, rolling history and the two-contact garment probe. Run scripts/check.html in a Web Audio browser for offline stress and reset checks.

Run from game-director. Use the project's own hardware budgets and show unrun columns. Never extrapolate smoke results into a playable game or visual quality claim.

- python scripts/production_test.py exercises five small scenario groups with injected faults. Run the existing field, skin, realism, integration and stability fixtures separately.
- node scripts/soak_test.js checks 480 wet and dry resets with 864,000 simulation ticks. Heap samples include garbage collection. Do not equate elapsed simulated time with wall time.
- Copy scripts/lifecycle.gd to a disposable empty Godot 4 project with project.godot. Run godot --headless --path PATH --script lifecycle.gd and inspect the exit code and final JSON. It queues 2,000 hierarchies for deletion and checks live and orphan counts at intervals. Static bytes are context only. This does not cover graphics resources.
- The memory analyzer supports maximums.peak_growth_mb above its first sample as well as end growth and peak_mb. Capture a warmed starting point and compare equivalent states. A rising peak alone cannot show retained allocations.
- asset_auditor accepts optional total_budget_bytes for inventory file sizes alongside max_bytes per entry. Runtime residency needs separate measurements including texture formats, mip levels, streamed geometry and shared materials.
- Recovery compares complete non-null subtrees. For nullable top-level fields use save_validator with a nullable array. Avoid duplicate case IDs and JSON keys. Reject truncated saves, reload the last verified checkpoint and compare the following event in a disposable copy.
- Routing diagnostics separate missing, extra, repeated and unknown selections. Analyze held-out prompts, redact fixture labels, keep explicit mandates and compare the actual touched files. No selection is inferred from a template.

### On-device benchmark matrix

For each applicable row fix build, input replay, resolution, device, seed and clock. Capture input-to-action, audio event timing, frame intervals, memory at matched checkpoints, and a camera path with close and distant views. Record cold and warm runs separately. Test at 30, 60 and 120 minutes on target hardware. Repeat with one controlled change, preserving unrelated actions. Pair every synthetic test with a project capture before rating a game.

| Scenario | Primary owner | Required replay and human check |
| --- | --- | --- |
| High-end 3D | scene-realism | Cross an indoor/outdoor streaming boundary twice. Inspect skin, garment intersections, gait, reflections, skyline and LOD transitions at matching frames. |
| Party | local-input | Join four seats, disconnect, reassign, rematch twice. Check that score, sound and haptics fire once and controls stay responsive. |
| Horror | npc-perception | Break sight, cross an occluding door and retreat. Verify last observation, obstruction, directional cues and escape readability. |
| Racing | game-vehicles | Brake and slalom wet and dry, reload a gate. Compare wheel slip, tire contact, stopping distance and engine load against the same replay. |
| Online co-op | online-sessions | Transfer ownership under delay, retry, disconnect and rejoin. Verify no duplicate score or stale control. Measure an actual remote connection separately. |

Compare frame-time percentiles and worst frames to the project budget. Identify CPU, GPU or streaming pressure before changing settings. For GPU pressure compare fog, reflections and shadows individually. For CPU pressure inspect update frequency and object counts. For streaming pressure inspect residency and asset churn. Keep the approved art and accessibility settings. Restore the baseline if a change hurts readability or does not fix the measured issue.

Profile the target player build using Unity Profiler or Unreal Insights allocation traces as applicable. Separate editor overhead and development instrumentation from retail results. A Godot fixture is independent evidence.
- https://docs.unity3d.com/Manual/profiler-profiling-applications.html
- https://dev.epicgames.com/documentation/en-us/unreal-engine/memory-insights-in-unreal-engine
- https://docs.godotengine.org/en/stable/classes/class_performance.html
- https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/cancelScheduledValues
