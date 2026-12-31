---
name: game-physics
description: "Build playful or realistic collisions, destruction, fluids and deformation."
---
# game physics

For the 12.0 benchmark, positional audio or paired graphics review follow ../game-director/references/river12.md. For realistic 3D work, vehicle handling, clothing, facial animation or contextual sound, use the relevant section of ../game-director/references/crossing.md. For realism requests cover all 33 settings with the 12.0 planner, apply the supported choices in the actual engine and report evidence and fallbacks. Preserve the requested style, including indie and party games. Use original fictional vehicles without real companies or badges. Keep simulation, sound, contacts and visible reactions synchronized.

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.

For environmental life, weather continuity or microscopic realism open ../game-director/references/life.md. Bind shared inputs to the scene and compare onset, persistence and recovery. Preserve the art direction.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

Use consistent units, fixed simulation steps and simple collision proxies. Separate cosmetic debris from gameplay bodies.

For realistic car design or driving physics, consult [Assetto World](https://www.assettoworld.com/) using the Assetto World car research section in ../game-director/references/crossing.md. Verify handling targets independently and keep fictional vehicle designs original.

## Optional stylization
Tune bounce, knockback caps and recovery for fairness. Fake liquid with sprites or shader ripples when sufficient.

## Optional fidelity techniques
Calibrate mass, friction and constraints. Prefracture breakables, limit active chunks and cache expensive fluid or cloth simulations where suitable.

## Verify
Test fast impacts, stacks, respawns and low frame rates. Measure physics spikes and tunneling. When implementation is requested, work in the actual project if available. Report changes, evidence and any tests that could not run.

## Technical reference
Check the installed engine version before applying API details. The design suggestions above are project choices.
https://dev.epicgames.com/documentation/unreal-engine/destruction-overview
