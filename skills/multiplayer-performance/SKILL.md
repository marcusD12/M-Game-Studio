---
name: multiplayer-performance
description: "Build local and networked game rounds and optimize multiplayer synchronization."
---
# multiplayer performance

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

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
