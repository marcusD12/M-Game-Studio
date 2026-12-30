---
name: advanced-motion
description: "Choose motion matching, retargeting, procedural climbing and synchronized character interactions."
---
# advanced motion

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Validate skeleton hierarchy, retarget pose, unit scale, axes and root motion. Use authored blends for small libraries. For motion matching normalize pose and future trajectory features, minimize weighted squared distance plus transition penalty, then smooth offsets. Exclude incompatible contacts. Anchor hands and feet to reachable world targets with blended IK. For paired interactions synchronize a shared start tick, relative anchors and cancellation. Keep visual facial layers separate from gameplay state.

## Acceptance checks
Capture rapid reversals, stairs, failed vaults, different body sizes and remote playback. Inspect contact drift, popping, joint limits, facial timing and query cost. If the library lacks coverage fall back to authored transitions.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.theorangeduck.com/page/inertialization-transition-cost
- https://dev.epicgames.com/community/learning/tutorials/XOq4/unreal-engine-motion-matching-for-smoother-and-more-realistic-character-animations-based-on-real-time-player-input

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

## 10.5 motion and surface review

Check constraints after mesh deformation and compare the center of the cloth ring to its joint. A passing effector test does not prove a connected mesh. Measure swing clearance independently. See ../scene-realism/references/canopy.md when relevant.
