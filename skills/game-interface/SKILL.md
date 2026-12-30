---
name: game-interface
description: "Create game-specific HUDs, menus, settings, character selection, lobbies and results."
---
# game interface

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Derive typography, shapes, sound and motion from the selected world. Sketch the navigation path from boot to play and back. Give each screen one focus owner, explicit directional links and predictable back behavior. Restore previous focus after modals. Separate HUD, scene and input layers. Keep score and warnings legible across split-screen, ultrawide and safe areas. Preview resolution changes with timed revert.

## Acceptance checks
Complete a match and change settings without a mouse. Try rapid navigation, long names, missing avatars, empty lists and paused transitions. Inspect screenshots for focus loss, overlay overlap and hidden gameplay.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://learn.microsoft.com/gaming/accessibility/guidelines
- https://docs.unity3d.com/cn/2022.3/Manual/UIE-Runtime-Event-System.html
