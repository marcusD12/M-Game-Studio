---
name: npc-decisions
description: "Choose and debug NPC finite state machines, utility scoring, blackboards and interruptible behavior trees."
---
# npc decisions

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Use a state machine for few exclusive modes, a tree for priority interrupts, utility for competing needs, planning for variable action chains. Halo 2's architecture discussion motivates keeping decisions inspectable. Give each fact a writer, timestamp and scope. In Unreal observe blackboard keys, in Unity or Godot emit change events. Keep long actions nonblocking with start, tick, success, failure and cancellation. Release navigation and animation ownership on abort.
Example utility policy: exclude impossible actions first. Normalize considerations to [0,1], then score by sum(weight × value) / sum(weights) for positive weights. Set a switching margin and minimum commitment except urgent interrupts. Retain the winning reason and runner-up.

## Acceptance checks
Sweep inputs across a threshold and inspect transition count. Interrupt a running task twice, remove its target and confirm cleanup is idempotent. Verify a safe idle when all options fail. Log frame, facts, scores, winner and abort reason.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gamedeveloper.com/programming/gdc-2005-proceeding-handling-complexity-in-the-i-halo-2-i-ai
- https://dev.epicgames.com/documentation/unreal-engine/behavior-tree-in-unreal-engine-overview?application_version=5.9
- https://www.behaviortree.dev/docs/guides/asynchronous_nodes/
- https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter13_Choosing_Effective_Utility-Based_Considerations.pdf
