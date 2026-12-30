---
name: npc-teams
description: "Coordinate NPC squads, roles and shared objectives without identical behavior."
---
# npc teams

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Build a group board with known tasks, confidence, capability requirements and expiring leases. Score eligible assignments by travel time, suitability and existing commitment. Allocate scarce roles first with stable ID tie breaks. Keep individual sensing local. Share only events that have actually propagated. Example: in a co-op repair room one bot carries parts, another operates a lever, and an idle bot yields space. Interrupts release reservations even if the actor despawns.

## Acceptance checks
Remove the assigned carrier, block a route and delay a message. Assert eventual reassignment, no duplicate exclusive claims and no permanent waiting cycle. Compare cost of event-driven updates against constant polling.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gameaipro.com/GameAIProOnlineEdition2021/GameAIProOnlineEdition2021_Chapter12_Squad_Coordination_in_Days_Gone.pdf
- https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter13_Choosing_Effective_Utility-Based_Considerations.pdf
