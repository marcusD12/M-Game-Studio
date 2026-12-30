---
name: build-reproducibility
description: "Make game builds repeatable and diagnose inconsistent packaging."
---
# build reproducibility

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Record source revision, engine, compiler, SDK, target, flags, dependency locks, asset importer settings and seed. Separate generated caches and credentials. Use stable ordering and reproducible timestamps where supported.

## Verify
Build twice from clean isolated directories. Compare manifests and hashes, isolate timestamps, signatures and generated metadata. Distinguish functional equivalence from byte identity. Launch the packaged result.

## Reference
https://reproducible-builds.org/specs/source-date-epoch/
