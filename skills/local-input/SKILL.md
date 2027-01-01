---
name: local-input
description: "Build couch multiplayer, controller pairing, remapping and device disconnect recovery."
---
# local input

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Map hardware to persistent local slots on explicit join. Distinguish shared keyboard action sets from independent pads. Each slot owns its bindings, UI focus and color-independent marker. Reserve cancel and pause actions. On unplug clear held inputs and show a reclaim prompt without swapping seats. Keep gameplay and menu maps mutually exclusive. Persist bindings by profile with a safe reset.

## Acceptance checks
Try simultaneous joins, a duplicate join, hot unplug during movement, reconnect in reverse order and keyboard-only navigation. Check one device never moves a second player accidentally or confirms through an opening menu.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://docs.unity3d.com/ja/Packages/com.unity.inputsystem%401.4/api/UnityEngine.InputSystem.PlayerInput.html
- https://learn.microsoft.com/gaming/accessibility/guidelines
