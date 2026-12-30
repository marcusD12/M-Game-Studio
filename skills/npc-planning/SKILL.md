---
name: npc-planning
description: "Build bounded goal-oriented action planning for dynamic NPC goals and fallback actions."
---
# npc planning

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Orkin's F.E.A.R. paper describes using search for action sequences alongside a small state machine. For an original scenario encode facts as immutable keys, actions with preconditions, predicted effects, nonnegative costs and runtime checks. A courier can fetch a key then open a gate or take a longer accessible route. Search by accumulated cost with zero heuristic initially. Cache best cost per state, break ties deterministically and cap expansions per tick. Apply effects to the real world only after success. Replan on invalid facts, with cooldown on repeated failures.

## Acceptance checks
Set fetch+open costs to 2+1 versus detour 5. Verify the cheaper plan wins. Remove the key mid-action and expect detour. Block both routes and expect a bounded wait with a diagnostic. Check two agents claiming one key.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gamedevs.org/uploads/three-states-plan-ai-of-fear.pdf
- https://github.com/crashkonijn/GOAP/blob/master/Package/Documentation/Introduction/Theory.md
