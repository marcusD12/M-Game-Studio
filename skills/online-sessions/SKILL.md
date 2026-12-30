---
name: online-sessions
description: "Design Steam lobbies, invitations, matchmaking, reconnects and host migration."
---
# online sessions

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Decide dedicated authority or listen host by cost, persistence and fairness. Separate discovery from transport and simulation. Match build, rules, region and capacity. Reserve a slot, connect, sync a versioned snapshot then acknowledge readiness. Use timeouts and idempotent retries. Lobby ownership alone cannot restore simulated state. If migration is supported, elect one successor, transfer a consistent checkpoint, increment session epoch and reject old commands. Otherwise return everyone cleanly to the lobby.

## Acceptance checks
Test invitations from cold launch, full room, mismatched build, dropped connection during load, absent host and duplicate reconnect. Confirm scores and ownership converge or display a recoverable error.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking?l=english
- https://partner.steamgames.com/doc/features/multiplayer/networking?l=english&language=english
- https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine
