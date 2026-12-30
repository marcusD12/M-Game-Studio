# M-Game Studio

A Codex plugin for building and testing original 3D games. Its 100 skills cover scene planning, camera work, animation, lighting, gameplay checks and spatial sound.

![M-Game Studio — an orange supercar on a rain-slick Miami street at sunset](media/miami-studio.webp)

*We created this Miami concept image with the M-Game Studio plugin.*

In a playable game, the engine and its rendering features shape how lighting, reflections and shadows look. Asset quality, graphics settings and target hardware also affect how much detail you can keep at a smooth frame rate.

**We’ll keep updating and improving M-Game Studio and adding new features.**

**[Download 12.0.0](https://github.com/marcusD12/M-Game-Studio/raw/refs/heads/main/versions/12.0.0.zip)** · [All versions](HISTORY.md) · [Listen to Rescue Creek](media/Creek-12.mp3) · [Contribute](CONTRIBUTING.md)

## Try the sound first

![Rescue Creek scene from version 12](media/creek.jpg)

Download and extract the [version 12 package](versions/12.0.0.zip). Open `skills/game-director/scripts/Audition.html` in a browser with Web Audio. Start at low volume with headphones. Play a footstep, move the source from left to right and play it again. Keep the direction fixed and increase the wall control to hear the obstruction filter.

The [15-second stereo mix](media/Creek-12.mp3) follows a listener past running water to a vehicle. The effects are generated. The interactive test uses HRTF panning, distance attenuation and filtering. The [technical notes](skills/game-director/references/river12.md) explain the event timing and the separate geometry needed for the full scene. The standalone audition works without that geometry.

![Paired render from the Creek comparison](media/comparison.jpg)

## Install locally

1. Extract the ZIP to an empty folder. Keep `.codex-plugin`, `plugin.json` and `skills` together. Compare the ZIP's SHA-256 with [the published checksums](SHA256SUMS).
2. For a project-local setup, copy the skill folders you want from `skills/` into `.agents/skills/` in your project. Keep each folder's scripts and references intact. Check for name conflicts first. Start with `game-director` and `scene-realism`.
3. Reopen the project in Codex and check the skills list. Try the brief below. Blender, engine tools and external assets must be supplied separately for tasks that use them.

> Use game-director and scene-realism to plan a rainy footbridge crossing. Give the player one clear goal, place the stream to the left, and tell me how to test the route with audio muted.

## Verify the route

Run `node skills/game-director/scripts/crossing_test.js` from the extracted folder with Node.js. This checks simulation events. Use the audition page for listening tests and `check.html` for the offline audio route.

## License and history

[MIT](LICENSE) covers the project code. External assets retain their own terms. The preview images and audio demonstrate the project. See [release history](HISTORY.md) for the original plugin timestamps and downloadable snapshots.
