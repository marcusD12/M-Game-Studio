---
name: physical-characters
description: "Tune active ragdolls, physical animation, impacts and recovery."
---
# physical characters

For the 12.0 benchmark, positional audio or paired graphics review follow ../game-director/references/river12.md. For realistic 3D work, vehicle handling, clothing, facial animation or contextual sound, use the relevant section of ../game-director/references/crossing.md. For realism requests cover all 33 settings with the 12.0 planner, apply the supported choices in the actual engine and report evidence and fallbacks. Preserve the requested style, including indie and party games. Use original fictional vehicles without real companies or badges. Keep simulation, sound, contacts and visible reactions synchronized.

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.

For high-end graphics and matched renders consult ../scene-realism/references/production7.md. Choose the relevant shot test and production pass. For snow studies and paired_render follow the executable studies there.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Create simple body proxies, sensible mass ratios and joint limits. Disable conflicting adjacent contacts. Drive joints toward animation using bounded torque proportional to angle error minus damping times relative angular velocity. Start with low gains and increase gradually at a fixed timestep. Blend limbs by impact strength. Select face-up or face-down recovery, test capsule clearance and transfer root ownership once. For online games replicate authoritative state transitions and interpolate cosmetics.

## Acceptance checks
Drop on slopes, push into corners, interrupt recovery and vary frame rate. Watch for energy gain, explosive joints, tunneling and double root movement. Reduce constraint complexity or use authored knockdowns on limited hardware.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-driven-animation-in-unreal-engine
- https://gafferongames.com/post/fix_your_timestep/

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

## 10.5 motion and surface review

Test corrective folds and strap attachment across a complete gait. Inspect heel roll, sleeve bends, pack lag, knee poles and tread corners separately. See ../scene-realism/references/canopy.md when relevant.

## Character-only revision

Test the actual deformed contact surfaces after changing a boot or garment. Preserve soft ground tolerances separately from hard surfaces. See ../scene-realism/references/character-replacement.md for the fitting and evidence workflow.
