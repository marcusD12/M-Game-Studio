---
name: multiplayer-performance
description: "Build local and networked game rounds and optimize multiplayer synchronization."
---
# multiplayer performance

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

Distinguish couch from online play. Keep player identities and round state stable.

## Local play
For local play pair devices independently, handle reconnects, simultaneous wins and reset all timers. Avoid adding networking to local games.

## Online play
For online play validate authoritative scores, separate reliable round events from interpolated snapshots, and limit replication by relevance. Predict only where corrections can be reconciled.

## Verify
Replay with latency, jitter, loss and disconnects. Compare scores after rematch, bytes per player and frame cost. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://mp-docs.dl.it.unity3d.com/tools/2.1.0/profiler/
