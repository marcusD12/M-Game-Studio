---
name: npc-planning
description: "Build bounded goal-oriented action planning for dynamic NPC goals and fallback actions."
---
# npc planning

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Orkin's F.E.A.R. paper describes using search for action sequences alongside a small state machine. For an original scenario encode facts as immutable keys, actions with preconditions, predicted effects, nonnegative costs and runtime checks. A courier can fetch a key then open a gate or take a longer accessible route. Search by accumulated cost with zero heuristic initially. Cache best cost per state, break ties deterministically and cap expansions per tick. Apply effects to the real world only after success. Replan on invalid facts, with cooldown on repeated failures.

## Acceptance checks
Set fetch+open costs to 2+1 versus detour 5. Verify the cheaper plan wins. Remove the key mid-action and expect detour. Block both routes and expect a bounded wait with a diagnostic. Check two agents claiming one key.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.gamedevs.org/uploads/three-states-plan-ai-of-fear.pdf
- https://github.com/crashkonijn/GOAP/blob/master/Package/Documentation/Introduction/Theory.md
