---
name: proximity-voice
description: "Implement optional proximity or team voice with player controls and safe fallback."
---
# proximity voice

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Separate capture, encoding, transport, jitter buffering and positional playback. Require microphone permission and a clear transmit state. Offer push-to-talk, mute, block and volume controls. Route only to eligible listeners by channel and game rules. Apply smooth distance attenuation and wall filtering. Stop capture on logout, device removal or disabled voice. Avoid storing voice recordings by default. Keep gameplay possible without voice.

## Acceptance checks
Check denied permission, absent devices, reconnects, muted peers, spectators and team changes. Verify departed listeners stop receiving audio. Measure dropouts and delay under simulated loss using authorized test audio.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://partner.steamgames.com/doc/features/voice?l=english&language=arabic
- https://partner.steamgames.com/doc/features/multiplayer/networking?l=english&language=english
