---
name: production-gates
description: "Set project-specific promotion criteria for prototypes, milestones and release builds."
---
# production gates

For 3D production review follow ../scene-realism/references/detail.md. Check every visible corner, subject, middle distance and skyline in matched views before grading the result. Record unresolved defects.


For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Define applicable checks and evidence before testing. Prototype requires a playable loop. A vertical slice adds target-device performance and representative art. Release adds clean install, migration, offline behavior, permissions, asset rights and applicable multiplayer tests.

## Verify
Block a readiness claim on critical failures or unverified required paths. Mark irrelevant checks with reasons. Report build, blockers, owners and next test. Keep external publication separate.

## Reference
https://google.github.io/eng-practices/review/

For cinematic work apply the integrated 10.4 review in ../scene-realism/references/visual-production.md. Use one shot timeline and evidence set across all disciplines. Require visual review of unresolved motion and render warnings before recommending final delivery.

## 10.5 motion and surface review

Use the supplied mechanics and browser checks for the 10.5 route when appropriate. Keep unresolved art flags visible even if numerical bounds pass. See ../scene-realism/references/canopy.md when relevant.
