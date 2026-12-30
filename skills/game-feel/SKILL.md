---
name: game-feel
description: "Tune input response, jumps, acceleration, feedback, hit-stop and controller vibration."
---
# game feel

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Timestamp input, simulation acceptance and first visible response separately. Buffer edge presses by time and consume once. For forgiving platforming allow a short grace period after leaving a ledge, clear it on jump and exclude intentional drops. For target height H and ascent time T use gravity magnitude 2H/T² and launch speed 2H/T under constant gravity, then measure discrete error. Decouple cosmetic hit-stop, shake and haptics from timers and online authority. Provide reduced motion.

## Acceptance checks
Compare a tap just before landing, a press after departure, a held button and a double press at 30, 60 and 120 fps. Verify one action per valid input. Report latency in ms, overshoot, apex and stopping distance.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://www.maddymakesgames.com/articles/celeste_and_forgiveness/
- https://gafferongames.com/post/fix_your_timestep/
