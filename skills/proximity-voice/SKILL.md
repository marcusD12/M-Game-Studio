---
name: proximity-voice
description: "Implement optional proximity or team voice with player controls and safe fallback."
---
# proximity voice

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Separate capture, encoding, transport, jitter buffering and positional playback. Require microphone permission and a clear transmit state. Offer push-to-talk, mute, block and volume controls. Route only to eligible listeners by channel and game rules. Apply smooth distance attenuation and wall filtering. Stop capture on logout, device removal or disabled voice. Avoid storing voice recordings by default. Keep gameplay possible without voice.

## Acceptance checks
Check denied permission, absent devices, reconnects, muted peers, spectators and team changes. Verify departed listeners stop receiving audio. Measure dropouts and delay under simulated loss using authorized test audio.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://partner.steamgames.com/doc/features/voice?l=english&language=arabic
- https://partner.steamgames.com/doc/features/multiplayer/networking?l=english&language=english
