---
name: game-bots
description: "Create fair replacement players and evaluate learned agents against scripted game bots."
---
# game bots

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Start with a deterministic rules baseline via the same legal input actions as players. Limit observations to player-visible state. Tune reaction delay, aim error and planning horizon separately. For online substitution transfer control at an authoritative tick, preserving inventory, score and cooldowns. Consider ML-Agents only with a repeatable simulation and measurable benefit. Define normalized observations, action masks, terminal conditions and reward. Hold out maps and seeds. Check reward exploits and retain a scripted fallback if inference exceeds budget.

## Acceptance checks
Compare success, idle time, illegal actions and frame cost across difficulty levels and unseen maps. Disconnect and reconnect during an action and verify one controlling actor. Report training only if it ran. Never infer player enjoyment from win rate.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://github.com/unity-technologies/ml-agents/blob/develop/com.unity.ml-agents/Documentation~/Training-ML-Agents.md
- https://github.com/Unity-Technologies/ml-agents/blob/develop/com.unity.ml-agents/Documentation~/Package-Limitations.md
- https://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter13_Choosing_Effective_Utility-Based_Considerations.pdf
