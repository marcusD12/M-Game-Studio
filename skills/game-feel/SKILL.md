---
name: game-feel
description: "Tune input response, jumps, acceleration, feedback, hit-stop and controller vibration."
---
# game feel

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Timestamp input, simulation acceptance and first visible response separately. Buffer edge presses by time and consume once. For forgiving platforming allow a short grace period after leaving a ledge, clear it on jump and exclude intentional drops. For target height H and ascent time T use gravity magnitude 2H/T² and launch speed 2H/T under constant gravity, then measure discrete error. Decouple cosmetic hit-stop, shake and haptics from timers and online authority. Provide reduced motion.

## Acceptance checks
Compare a tap just before landing, a press after departure, a held button and a double press at 30, 60 and 120 fps. Verify one action per valid input. Report latency in ms, overshoot, apex and stopping distance.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.maddymakesgames.com/articles/celeste_and_forgiveness/
- https://gafferongames.com/post/fix_your_timestep/
