---
name: advanced-motion
description: "Choose motion matching, retargeting, procedural climbing and synchronized character interactions."
---
# advanced motion

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Validate skeleton hierarchy, retarget pose, unit scale, axes and root motion. Use authored blends for small libraries. For motion matching normalize pose and future trajectory features, minimize weighted squared distance plus transition penalty, then smooth offsets. Exclude incompatible contacts. Anchor hands and feet to reachable world targets with blended IK. For paired interactions synchronize a shared start tick, relative anchors and cancellation. Keep visual facial layers separate from gameplay state.

## Acceptance checks
Capture rapid reversals, stairs, failed vaults, different body sizes and remote playback. Inspect contact drift, popping, joint limits, facial timing and query cost. If the library lacks coverage fall back to authored transitions.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.theorangeduck.com/page/inertialization-transition-cost
- https://dev.epicgames.com/community/learning/tutorials/XOq4/unreal-engine-motion-matching-for-smoother-and-more-realistic-character-animations-based-on-real-time-player-input

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

## 10.5 motion and surface review

Check constraints after mesh deformation and compare the center of the cloth ring to its joint. A passing effector test does not prove a connected mesh. Measure swing clearance independently. See ../scene-realism/references/canopy.md when relevant.
