---
name: online-sessions
description: "Design Steam lobbies, invitations, matchmaking, reconnects and host migration."
---
# online sessions

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Decide dedicated authority or listen host by cost, persistence and fairness. Separate discovery from transport and simulation. Match build, rules, region and capacity. Reserve a slot, connect, sync a versioned snapshot then acknowledge readiness. Use timeouts and idempotent retries. Lobby ownership alone cannot restore simulated state. If migration is supported, elect one successor, transfer a consistent checkpoint, increment session epoch and reject old commands. Otherwise return everyone cleanly to the lobby.

## Acceptance checks
Test invitations from cold launch, full room, mismatched build, dropped connection during load, absent host and duplicate reconnect. Confirm scores and ownership converge or display a recoverable error.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking?l=english
- https://partner.steamgames.com/doc/features/multiplayer/networking?l=english&language=english
- https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine
