---
name: multiplayer-performance
description: "Profile multiplayer tick cost, replication load, bandwidth and scaling while preserving session and round rules."
---
# multiplayer performance

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

Distinguish couch from online play. Keep player identities and round state stable.

## Local play
Measure cost per additional seat and verify the input roster survives reconnect. Keep pairing under local-input and tie resolution under round-flow. Avoid adding networking to local games.

## Online play
Measure bytes and tick cost separately for reliable events and interpolated snapshots. Reduce replication by relevance. Retest score agreement under delay. Leave prediction and correction to network-simulation.

## Verify
Replay with latency, jitter, loss and disconnects. Compare scores after rematch, bytes per player and frame cost. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://mp-docs.dl.it.unity3d.com/tools/2.1.0/profiler/
