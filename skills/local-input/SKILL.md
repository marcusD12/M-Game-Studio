---
name: local-input
description: "Build couch multiplayer, controller pairing, remapping and device disconnect recovery."
---
# local input

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Map hardware to persistent local slots on explicit join. Distinguish shared keyboard action sets from independent pads. Each slot owns its bindings, UI focus and color-independent marker. Reserve cancel and pause actions. On unplug clear held inputs and show a reclaim prompt without swapping seats. Keep gameplay and menu maps mutually exclusive. Persist bindings by profile with a safe reset.

## Acceptance checks
Try simultaneous joins, a duplicate join, hot unplug during movement, reconnect in reverse order and keyboard-only navigation. Check one device never moves a second player accidentally or confirms through an opening menu.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://docs.unity3d.com/ja/Packages/com.unity.inputsystem%401.4/api/UnityEngine.InputSystem.PlayerInput.html
- https://learn.microsoft.com/gaming/accessibility/guidelines

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
