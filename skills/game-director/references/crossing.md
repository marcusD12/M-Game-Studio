# Realistic Game 12.0 • shared gameplay and presentation

Use this route whenever the user asks for realism. Keep their art direction, original 3D production, and existing engine. Indie, AAA, horror and party describe different concerns. Keep stylization, production budget, assistance and handling separately selectable. A dark party game can have exaggerated steering and natural lighting. Improve the visible or playable result before adding features. Never deliver a flat mockup as gameplay.

## Set a baseline and implement

1. Record platform, display, input, framerate budget, camera axis, target shot, approved assets, route and current faults. Use the existing environment. For new scenes use actual 3D meshes, lights, depth-aware weather, original designs, physically meaningful scale and rigged movement. Keep existing forest, contact, region and temporal reviews.
2. Run the planner in the scripts folder. Select one of indie, stylized, realistic, aaa or cinematic. The five plans cover every item from the user's graphics checklist. Treat each request as an intent to map to the actual renderer. For example, an engine with virtual shadow maps may have no conventional cascades. Mark that decision with its reason and inspect equivalent transitions. Honor user overrides and accessibility. Never force lens effects, a crowded wilderness or an artificial style.
3. Identify real capabilities before adding flags. Change project settings, material graphs, runtime behavior and assets as needed. Read back settings and re-render. When a facility is absent, apply the indicated fallback, label it and test the result. The planner does not install graphics SDKs or change an engine. Keep a path-traced reference separate from gameplay. Compare native, temporal upscaling and generated frames separately, checking latency with frame generation disabled and enabled. Prefer the actual supported upscaler for the target device. The DLSS row records alternatives by their real names. Check UI, thin leaves, wheel spokes, hair and transparency at normal speed and frame by frame.
4. Save matched stills plus continuous motion and frame timings. Check shadow stability, ground contact, reflections, deformation, silhouette, readable expression, road wear and the least detailed region including upper corners. Rank five visible flaws, change the biggest first and repeat the same view. Undo unsuccessful fixes. Keep source, build, viewport, weather, elapsed time and camera history comparable. Treat controls and audio as player-facing quality. Cover cancel, repeated input, respawn, pause, recovery and no-sound play.
5. For gameplay runs compare CPU and GPU intervals, 1% lows, input latency, VRAM and streaming stalls on target hardware after warm-up. Keep the high-quality picture if it fits. Otherwise try distant detail, cloud sampling, mirror frequency or population cost before compromising hero contact, readable silhouettes or input timing. Preserve settings across launches and allow reset.

Example commands from game-director/scripts with Python 3.10+ and Node 18+

```sh
python realism.py realistic
python realism.py aaa --caps af csm volume decals ssr sss ao hdr planar
python realism.py aaa --caps af ssr fsr --review evidence/index.json
python realism_test.py
node crossing_test.js
```

For the review command, index.json can begin with a single capture. The path is relative to that index. Match the requested value to the generated plan. Supply the actual observed result even when it differs. Use failed for a known failed result.

```json
{"profile":"aaa","settings":{"af":{"state":"captured","requested":"16x","device":"enter measured device","build":"revision","route":"wet bend","observed":"describe observed filtering","file":"road.png"},"crowd":{"state":"na","requested":"context","reason":"uninhabited trail"}}}
```

Evidence states are captured, blocked, failed and na. Omitted entries remain unverified. Missing, blocked or failed rows return status 2. Invalid evidence raises an error. Frame generation selected with --enable fg and --caps fg needs positive base_fps, presented_fps and latency_ms in the capture record. A file digest proves only which bytes were indexed. Review the content independently. Leave the older browser_pacing validator restricted to its original routes. Crossing traces have a distinct version and cannot certify 10.6 or vice versa.

## One simulation, several consumers

Use creek.js directly with CommonJS or as a classic browser script. Advance step(state,input) in fixed dt increments independent of display refresh. Buffer short press edges. demo(tick) covers 1,800 ticks. Use the sample player in river12.md. Call its tick once per simulation tick. Always preserve the same contact time and id for sound, effects and gameplay. A missed render must not duplicate a contact.

### Character

Use grounded foot phases and adjust stride or clip rate to measured root travel. Check slip on mud and stairs, turning, hand grip, seat transfer, rain on hair, gaze, blink, cheek, jaw, asymmetric expressions and dialogue. Capture a side sequence of eight frames including planted contact. Use real facial deformation targets on supporting assets. performance.js face(mesh,pose,weight) binds blink, horizontal gaze, brow and jaw, returning unsupported names. Apply pose.head to the neck using the rig's own neutral pose. Preserve dialogue and authored acting by masking the appropriate channels. The sample timing is a test driver. For real scenes use attention, intent, exertion and performance capture. Test eyelid penetration, intersections, eye moisture, inner mouth, teeth, lashes, roughness and skin response in changing light.

Use performance.js strip(pin,length,count) to make a Z-up seam chain. Advance the returned function at 120 Hz with pin, acceleration from wind, wet fraction and an array of body spheres [x,y,z,r]. Bind returned points to garment bones or mesh weights. When available use the engine garment solver with thickness, friction, stretch, bending, pinned seam, collision and self-contact. Verify sprint, crouch, entering a car, teleport, cloth settling and transitions between simulation and cheaper rigs. The wet strip is a constrained approximation. The bundled hooded ranger only uses secondary waist movement. It has no facial target set and no separate simulated garment.

#### Cloth contact study

Use the supplied scarf breakdown as a motion reference. At the opening an end clears the awning. Around 8.3–9.6 seconds one horn catches a fold, the cloth bridges the pair and the ends keep moving. In the later close-up the unsupported fabric still ripples. The overlay labels 7,488 linked points. Treat this as a reference count, never a universal quality target or proof of a real-time solve.

1. For a close-up use a two-sided cloth surface with measured dimensions, mass per area, directional stretch, shear, bend resistance, hem and friction. Separate simulation topology from render detail. Bind fringe and embroidery to the moving surface. Check both faces under backlight.
2. Share scene time, gravity, wind and animation transforms. Drive aerodynamic loads from relative air velocity and surface orientation. Reduce wind behind the awning. Test departure from its edge with a contact surface and an unpinned scarf. A permanent seam pin would invalidate a free-flight test.
3. Sweep the animated awning edge and each tapered horn proxy between poses. Use substeps or continuous contacts for fast motion. Include thickness and self-contact. Check for tip tunneling, sticky points, excessive stretch and trapping between collision proxies. Let the contact region slow while momentum carries the tips. Test that lifting or withdrawing the obstacle releases the cloth.
4. Compare a fixed-camera replay against wind off, one obstacle removed, moving head, wet fabric and reset. Inspect eight frames across first contact and a second view behind the obstacle. Log gap, strain, contact duration, settling, time per step and transition pops. Scale solver resolution by screen coverage and measured device cost. For cinematic playback identify any baked cache explicitly.
5. The bundled strip regression covers a moving seam, gust, wet damping, two rounded proxies and recovery. It tests point clearance only. A complete scarf requires surface collisions, self-contact and project-level verification.

### Sound

Use performance.js spatial(emitter,listener,rightAxis,obstruction) for relative pan, distance and obstruction. Pass the resulting array to actor(Creek,state)'s returned function with type, unique event id, positional array, material and confirmed hit flag. Keep one receiver per actor or sound source. Use dedicated impact receivers for projectile contacts that persist after death. Use engine geometry for occlusion, room portals and late reverb where available. The event helper reports attenuation. The Crossing player uses head-related transfer functions for selected sources, with a filtered exterior bus. Full room propagation needs engine geometry.

| Event | Authority and variation |
| --- | --- |
| idle | state, activity, fatigue and breathing opportunities, suppress chatter during dialogue |
| footstep | grounded foot contact, boot, surface, wetness, load and gait |
| aggro | only on awareness transition, rearm with calm |
| attack | committed swing or discharge, even on a miss |
| hit | confirmed successful contact, distinguish block and glancing contact |
| death | one terminal transition, stop living loops and recreate emitter on respawn |
| impact | each distinct bullet contact, material and direction independent of hit confirmation |

Driver layers include starter, idle, throttle, splashes, door and cabin filter. Use original or licensed source recordings or naturalistic generated Foley. The former synthetic mixer is retired. The combat events are isolated routing fixtures, with no combat samples in the peaceful demo. Provide mix controls, dynamic range, captions and directional alternatives. Test stereo, mono and small speakers. Preserve quiet intervals.

### Vehicles

Use Assetto Corsa as a reference for observable handling and feedback only. Create original manufacturer-free bodies, clusters, trim, wheels, tire lettering, sounds, liveries and identifiers. Inspect reflections and cockpit details for real badges. Never import game assets, proprietary physics data or exact replicas with removed logos.

Creek uses a low-speed guided model, friction budget shared with lateral acceleration, two forward ratios, rolling drag, slip proxy, pitch spring and a bounded lane offset. It cuts between on-foot and chase views. It does not implement a free-driving simulator. For vehicle production split four wheels from the chassis and rig wheel hubs, brakes, tire deflection and steering. Use per-wheel load, slip ratio and angle, combined-force limits, aligning torque, tire temperature and pressure, contact material, spring travel, damper velocity, anti-roll coupling, gearbox, clutch, differential, brake balance, aero and assist state when supported. Calibrate using licensed measurements. Match braking distance, constant-radius balance, lift-off response, lane change, bumps and recovery. Vary just one parameter at a time. Drive spray, skid audio, marks and vehicle pitch from these same contacts. Keep assists and camera smoothing independent of steering physics.

#### Assetto World car research

For realistic road and race cars, consult [Assetto World](https://www.assettoworld.com/) alongside Assetto Corsa. Select a comparable vehicle by intended use, drivetrain, era and mass class. Record the exact listing URL, creator and revision when visible. If inaccessible, report the gap, use available independent sources and never invent listing details.

- Visuals. Study stance, track width relative to body width, tire sidewall, wheel travel and cockpit sightlines. Translate these observations into an original unbranded design. Use public references only. Do not copy or redistribute mod meshes, textures, sounds or physics files.
- Handling. Treat mod figures as leads. Separate listed figures, independently verified measurements and tuning assumptions. Check units, trim, tires and surface against published specifications or instrumented tests before accepting targets. Never infer tire curves, damping or friction from images or peak power.
- Test the original setup on the same course with fixed inputs and timestep. Compare 0–100 km/h time, 100–0 km/h braking distance, steady cornering and slalom recovery where appropriate. Log speed, slip and suspension travel where available. Repeat on wet pavement for wet handling. Report target, measured result, conditions and remaining discrepancies. Mark unrun checks unverified.

## Research and provenance

- User's [graphics chapter list](https://www.youtube.com/watch?v=DSi6wwsLIJk) and supplied sound image define coverage.
- [Epic scalability](https://dev.epicgames.com/documentation/unreal-engine/scalability-reference-for-unreal-engine) and [NVIDIA DLSS](https://developer.nvidia.com/rtx/dlss) inform renderer-specific decisions and checks.
- [Panel cloth](https://dev.epicgames.com/documentation/unreal-engine/panel-cloth-editor-overview) and [morph targets](https://dev.epicgames.com/documentation/unreal-engine/morph-target-previewer) describe production facilities distinct from these portable examples.
- [Wwise Project Adventure](https://www.audiokinetic.com/download/documents/WwiseProjectAdventure_en.pdf#page=72) informs material-driven footstep selection.
- [Assetto Corsa](https://assettocorsa.gg/assetto-corsa/) is the user's driving reference. [Chrono vehicle tire models](https://api.projectchrono.org/wheeled_tire.html) distinguishes tire model families and assumptions. All constants in this demonstration are illustrative.
