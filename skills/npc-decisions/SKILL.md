---
name: npc-decisions
description: "Choose and debug NPC finite state machines, utility scoring, blackboards and interruptible behavior trees."
---
# npc decisions

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Use a state machine for few exclusive modes, a tree for priority interrupts, utility for competing needs, planning for variable action chains. Halo 2's architecture discussion motivates keeping decisions inspectable. Give each fact a writer, timestamp and scope. In Unreal observe blackboard keys, in Unity or Godot emit change events. Keep long actions nonblocking with start, tick, success, failure and cancellation. Release navigation and animation ownership on abort.
Example utility policy: exclude impossible actions first. Normalize considerations to [0,1], then score by sum(weight × value) / sum(weights) for positive weights. Set a switching margin and minimum commitment except urgent interrupts. Retain the winning reason and runner-up.

## Acceptance checks
Sweep inputs across a threshold and inspect transition count. Interrupt a running task twice, remove its target and confirm cleanup is idempotent. Verify a safe idle when all options fail. Log frame, facts, scores, winner and abort reason.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gamedeveloper.com/programming/gdc-2005-proceeding-handling-complexity-in-the-i-halo-2-i-ai
- https://dev.epicgames.com/documentation/unreal-engine/behavior-tree-in-unreal-engine-overview?application_version=5.9
- https://www.behaviortree.dev/docs/guides/asynchronous_nodes/
- https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter13_Choosing_Effective_Utility-Based_Considerations.pdf
