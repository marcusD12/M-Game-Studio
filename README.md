# M-Game Studio

[![Stars](https://img.shields.io/github/stars/marcusD12/M-Game-Studio)](https://github.com/marcusD12/M-Game-Studio/stargazers) [![Forks](https://img.shields.io/github/forks/marcusD12/M-Game-Studio)](https://github.com/marcusD12/M-Game-Studio/forks) [![License](https://img.shields.io/github/license/marcusD12/M-Game-Studio)](https://github.com/marcusD12/M-Game-Studio/blob/main/LICENSE) [![Latest release](https://img.shields.io/github/v/release/marcusD12/M-Game-Studio)](https://github.com/marcusD12/M-Game-Studio/releases/latest) [![Release asset downloads](https://img.shields.io/github/downloads/marcusD12/M-Game-Studio/total)](https://github.com/marcusD12/M-Game-Studio/releases)

[Install](#quick-start) · [100 skills](docs/catalog.md) · [Compatibility](#engine-compatibility) · [Roadmap](ROADMAP.md) · [Discussions](https://github.com/marcusD12/M-Game-Studio/discussions)

A Codex plugin for building and testing original 3D games. Its 100 skills cover scene planning, camera work, animation, lighting, gameplay checks and spatial sound.

![M-Game Studio — an orange supercar on a rain-slick Miami street at sunset](media/miami-studio.webp)

*We created this Miami concept image with the M-Game Studio plugin.*

![Neon Avenue — a gold sports car on a rain-slick boulevard beneath an elevated train and a holographic koi](media/neon-avenue.webp)

**Neon Avenue · Gameplay visual target**

Both images are concept art showing the visual quality we’re aiming for during gameplay. Actual graphics depend on the engine, assets, graphics settings and target hardware. On Neon Avenue, for example, the detail in the wet-road reflections and the number of pedestrians on screen will depend on what the game can render at your target frame rate.

**Are third-party AI tools worth using for 3D assets?** They can save time on early prototypes and background props like street stalls and planters. Try one asset in your engine first. Include the time it takes to clean up the mesh, fix textures and test performance when deciding whether the tool is worth the cost. Check the asset’s license before shipping.

**We’ll keep updating and improving M-Game Studio and adding new features.**

**[Download 12.0.1](https://github.com/marcusD12/M-Game-Studio/raw/refs/heads/main/versions/12.0.1.zip)** · [All versions](HISTORY.md) · [Listen to Rescue Creek](media/Creek-12.mp3) · [Contribute](CONTRIBUTING.md)

The downloads badge counts GitHub release assets only. Direct ZIP downloads from this repository are excluded.

**New in 12.0.1** · [Vehicle research and testing](skills/game-director/references/crossing.md#assetto-world-car-research) covers how to check handling targets and compare acceleration, braking and cornering under repeatable conditions. Assetto World is a reference source. No third-party car mods are bundled.

## Quick start

Extract the [full repository](https://github.com/marcusD12/M-Game-Studio/archive/refs/heads/main.zip). From its root, run one command with the path to your existing project. Requires Python 3.9+.

```powershell
py -3 install.py "C:\Games\MyProject"
```

On macOS or Linux use `python3 install.py "$HOME/Games/MyProject"`. Reopen the project in Codex. The installer checks the archive and stops if a skill name is already in use.

[Manual setup, upgrades and troubleshooting](docs/installation.md) · [Search all skills](docs/catalog.md)

## Choose a workflow

| Goal | Start with | What to check |
| --- | --- | --- |
| Build a playable round | [Round flow](skills/round-flow/SKILL.md) and [local input](skills/local-input/SKILL.md) | Every player can join, finish and restart. |
| Improve a scene | [Scene realism](skills/scene-realism/SKILL.md) and [lighting](skills/game-lighting/SKILL.md) | Compare the same camera pose before and after. |
| Tune vehicle handling | [Vehicles](skills/game-vehicles/SKILL.md) and [physics](skills/game-physics/SKILL.md) | Measure braking on two surfaces at the same speed. |
| Diagnose stutter | [Engine validation](skills/engine-validation/SKILL.md) and [hardware profiles](skills/hardware-profiles/SKILL.md) | Replay a fixed route and inspect frame intervals. |

## Engine compatibility

The skills guide development in your existing tools. Editor versions and packaged builds still need testing on your hardware.

| Environment | Included support | What you supply |
| --- | --- | --- |
| Unity | [C# frame capture](skills/engine-validation/examples/FrameCapture.cs) | A GameObject in a test scene and the Unity editor |
| Godot 4 | [GDScript frame capture](skills/engine-validation/examples/FrameCapture.gd) | A Node in a test scene and the Godot editor |
| Unreal Engine | Scene, camera and material guidance | Your project and engine-specific implementation |
| Blender | [Scene inventory script](skills/game-director/scripts/blender_inventory.py) | Blender and a scene to inspect |
| Three.js and browser projects | Visual guidance and standalone Web Audio examples | A browser, plus your renderer and geometry for a full scene |

[Frame capture instructions](skills/engine-validation/examples/README.md) · [Audio implementation](skills/game-director/references/river12.md)

## Example prompts

**Party game** · Use round-flow and local-input to prototype a four-player ferry race. Disconnect one controller mid-round and check that the other players can still finish.

**Horror** · Use psychological-tension and game-audio to stage a power failure in a hotel. Place a cart behind a closed door and give players a visual clue when audio is muted.

**Racing** · Use game-vehicles and game-camera to test a wet Miami hairpin. Compare stopping distances from 60 km/h and keep the chase camera clear of the barrier.

**Adventure** · Use game-director and scene-realism to plan a rainy footbridge crossing. Give the player one clear goal, place the stream to the left, and tell me how to test the route with audio muted.

## Try spatial audio

![Rescue Creek scene from version 12](media/creek.jpg)

Download and extract the [version 12 package](versions/12.0.1.zip). Open `skills/game-director/scripts/Audition.html` in a browser with Web Audio. Start at low volume with headphones. Play a footstep, move the source from left to right and play it again. Keep the direction fixed and increase the wall control to hear the obstruction filter.

The [15-second stereo mix](media/Creek-12.mp3) follows a listener past running water to a vehicle. The effects are generated. The interactive test uses HRTF panning, distance attenuation and filtering. The [technical notes](skills/game-director/references/river12.md) explain the event timing and the separate geometry needed for the full scene. The standalone audition works without that geometry.

![Paired render from the Creek comparison](media/comparison.jpg)

## Verify the route

Run `node skills/game-director/scripts/crossing_test.js` from the extracted folder with Node.js. This checks simulation events. Use the audition page for listening tests and `check.html` for the offline audio route.

## License and history

[MIT](LICENSE) covers the project code. External assets retain their own terms. The preview images and audio demonstrate the project. See [release history](HISTORY.md) for the original plugin timestamps and downloadable snapshots.

