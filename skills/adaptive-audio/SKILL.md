---
name: adaptive-audio
description: "Design interactive music, state transitions, audio priorities and spatial mixing."
---
# adaptive audio

For the 12.0 benchmark, positional audio or paired graphics review follow ../game-director/references/river12.md. For realistic 3D work, vehicle handling, clothing, facial animation or contextual sound, use the relevant section of ../game-director/references/crossing.md. For realism requests cover all 33 settings with the 12.0 planner, apply the supported choices in the actual engine and report evidence and fallbacks. Preserve the requested style, including indie and party games. Use original fictional vehicles without real companies or badges. Keep simulation, sound, contacts and visible reactions synchronized.

Never reuse the v11 Crossing-Audio mix, its synthesis or similar-sounding substitutes. Use distinct, high-quality recorded or generated Foley with spatial placement. If a cue is unavailable keep it silent, flag it, and source an appropriate replacement. Respect the project's existing audio direction.

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Use original or appropriately licensed cues. Map play states to layers, transition windows and exit rules. Quantize transitions to authored markers where present. Allow urgent warnings to bypass musical timing. Apply hysteresis so rapidly changing danger cannot restart tracks. Limit overlapping voices per category, duck ambience under speech, route spatial signals through distance and occlusion, and provide visual equivalents. Retain independent music, dialogue and effects controls.

## Acceptance checks
Replay repeated state changes, pause, reload, overlapping warnings and device changes. Check for clicks, late cues, clipping and stuck ducking. Test with music disabled and critical cues muted.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.audiokinetic.com/download/documents/WwiseProjectAdventure_en.pdf
- https://learn.microsoft.com/en-gb/gaming/accessibility/xbox-accessibility-guidelines/104
