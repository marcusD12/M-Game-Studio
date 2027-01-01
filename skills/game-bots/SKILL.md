---
name: game-bots
description: "Create fair replacement players and evaluate learned agents against scripted game bots."
---
# game bots

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Start with a deterministic rules baseline via the same legal input actions as players. Limit observations to player-visible state. Tune reaction delay, aim error and planning horizon separately. For online substitution transfer control at an authoritative tick, preserving inventory, score and cooldowns. Consider ML-Agents only with a repeatable simulation and measurable benefit. Define normalized observations, action masks, terminal conditions and reward. Hold out maps and seeds. Check reward exploits and retain a scripted fallback if inference exceeds budget.

## Acceptance checks
Compare success, idle time, illegal actions and frame cost across difficulty levels and unseen maps. Disconnect and reconnect during an action and verify one controlling actor. Report training only if it ran. Never infer player enjoyment from win rate.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://github.com/unity-technologies/ml-agents/blob/develop/com.unity.ml-agents/Documentation~/Training-ML-Agents.md
- https://github.com/Unity-Technologies/ml-agents/blob/develop/com.unity.ml-agents/Documentation~/Package-Limitations.md
- https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter13_Choosing_Effective_Utility-Based_Considerations.pdf
