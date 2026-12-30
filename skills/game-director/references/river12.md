# Realistic Game 12.0 • spatial audio and paired rendering

For a realism brief, use crossing.md with this revision. Preserve style, performance, accessibility and existing gameplay. Use 3D assets, lighting, depth-aware effects and genuine render captures. In games of any style, exclude the retired Crossing-Audio mix, its v11 synthesizer, derived clips and similar synthetic substitutes. Never use a simple oscillator, generic noise layer or chiptune stand-in for a missing real-world source. Leave missing sounds silent, record the gap and source distinct appropriate Foley. Respect all other project-specific audio exclusions.

## Run locally

In game-director/scripts, Audition.html is standalone with actor12.js, foley1.js and foley2.js. Open the HTML with scripts beside it in a Web Audio browser. Choose each event at low monitoring level. Change direction, distance and obstruction, then replay. Listen on headphones, small speakers and mono. No server, microphones or credentials needed. check.html runs the separate 15-second route through an OfflineAudioContext at 48 kHz. node crossing_test.js exercises simulation and latches without playing audio. The live renderer needs the original three geometry files. With extracted Creek Ranger 10.6 or Rescue Creek 11 geometry run:

    python build_creek12.py PATH_TO_FOLDER_WITH_SHOT_JS NEW_EMPTY_PATH

Give a new output directory that does not exist. The script validates shot.js, truck.js and skin.js before copying. Use only these geometry packages. Never copy older sound or controller scripts. The separate Rescue-Creek-12.zip already includes this scene, so opening index.html there suffices. The plugin itself includes all sound cues, player logic and shader source. The large Tripo and forest geometry stays in the scene archive.

## Sound implementation

The three foley scripts hold original generated effects encoded as MP3 for offline decoding. Use separate sample layers. These are sound design assets, not authenticated location recordings. The main player uses stereo rain, a moving listener relative to a fixed brook, seven edited boot contacts, latch and door, starter, idle, throttle and tire splash. Engine layers follow load and RPM. They approximate a single low-speed vehicle. For production, measure pitch against tachometer input and crossfade multiple real load and speed recordings. Match new surfaces with separate takes. Test transition to a cabin, interruption, mute, pause, re-entry and a held ignition input.

Load foley0.js, foley1.js, creek.js and spatial12.js as classic scripts. From a user gesture resume AudioContext and await creekSound(context). Call tick(simulationState) after each fixed step. For offline rendering schedule tick(state, elapsedSeconds) with monotonically increasing times. Use reset() before a new live run. Suspend the context on pause. Keep one-shot impacts separate from footsteps, stream and engine loops. The seven foot takes vary with alternating lateral position, and wet or muddy cues use different playback rates. No fight sounds fire from peaceful route ticks.

For actors load foley1.js, foley2.js and actor12.js. Await fieldVoices(context, destination), call emitter() once per living actor and give projectiles separate emitters. Send emit(type, uniqueId, [right,up,negativeForward], options) in listener-relative metres. For a world-space engine use the camera basis once. Options include wall from 0 to 1, confirmed for a valid hit and at in context seconds. Compute obstruction from scene rays or portals in the target engine. The audition slider simulates this input. The supplied spatializer uses HRTF panning with distance attenuation. A filter approximates obstruction. It does not simulate full room acoustics.

Use idle for canine breathing, footstep for boots, aggro for warning with calm to rearm, attack for a lunging movement, hit for a confirmed padded strike, death for a fall on leaves and impact for a projectile hitting wood. Substitute appropriate new samples for other species and surfaces. Dedupe per contact. The demo limits concurrent actor samples to 24 and retires the oldest. Use priority stealing in a busy production mix.

## Visual review

Select Play route, pause and use Show baseline or Save pair. The paired output holds tick, projection, route, geometry and resolution constant. The left half disables the new lighting and effects. The right half includes them. Both use the current camera and audio system. Compare changes individually during production. Save look stores exposure, warmth and color locally when browser storage is permitted. Recall retrieves that look. Save run exports diagnostic settings and intervals. Keep each mode and resolution in a separate run. Readback stalls the renderer. Never claim gaming FPS from the pair export. Rerun warm hardware trials without capture.

river12.js and walk.js apply two low-amplitude directional Gerstner components to trail water, approximate caustic highlights and ripples, moving rain computed by GPU instance ID, a bounded footprint history, softer shadow filtering, leaf backlighting and camera damping. The rain uses depth testing with a limit of 5300 instances on software and 9800 in the standard profile. The approximation has no particle collisions. Full ocean dynamics, underwater transport, independent wheels, facial performance on the ranger, true garment simulation and native engine ray tracing still need separate assets or engine support. The planner tracks the 33 graphics decisions and retains existing profiles. Keep optional effects proportionate to the game.

## Sources and production rights

The user's [graphics comparison](https://www.youtube.com/watch?v=DSi6wwsLIJk) and [incremental rendering study](https://www.youtube.com/watch?v=YKhldkWFodg) guided the paired review. See crossing.md for additional production references. No video or game audio was sampled. The release includes edited Sound-generated Foley and no music. Preserve provenance for every future replacement.
