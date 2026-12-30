---
name: accessible-localization
description: "Build accessible controls, readable subtitles and Arabic and English localization."
---
# accessible localization

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Use stable string IDs, plural rules and named parameters. Shape Arabic with a supported text renderer and bidirectional layout. Keep mixed player IDs and numbers isolated. Mirror directional navigation where appropriate while preserving spatial game controls. Choose fallback fonts, scalable subtitles, speaker labels, independent audio sliders, redundant hazard cues, remapping and reduced motion. Pseudo-localize before final translation.

## Acceptance checks
Check Arabic with English item names, numbers, punctuation and long lines. Inspect glyph joining, clipping, controller focus order, large text, grayscale and muted play. Seek native language review before claiming translation quality.

Work in the current engine and project when asked to implement. Preserve existing behavior outside scope. Separate observed results from estimates and unrun tests.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://learn.microsoft.com/gaming/accessibility/guidelines
- https://learn.microsoft.com/en-gb/gaming/accessibility/xbox-accessibility-guidelines/104
- https://docs.unity3d.com/ja/Packages/com.unity.localization%401.4/api/UnityEngine.Localization.Pseudo.PseudoLocale.html

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
