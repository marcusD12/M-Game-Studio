---
name: player-frustration
description: "Measure gameplay friction, downtime, retries and repeated obstacles."
---
# player frustration

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Before changing anything, identify the player's goal and preserve approved behavior. Keep the project's voice and intentional difficulty. Prioritize a specific frustration or broken promise over generic polish. Never infer style from genre. For implementation verify the affected path, failure or cancel, and retry when applicable. State what was observed and what remains untested. Do not equate simulated review with human playtesting.

Keep genre, art style, mood, perspective, physics, player count, network mode, fidelity, audience and production scope independent. Party, co-op and indie imply no visual style. Follow explicit choices, then existing art. If unspecified use reversible neutral placeholders and keep final style open. Preserve mixed styles and pixel art. Polish alone never authorizes restyling.

## Apply
Map failure to the next controllable moment. Split time into necessary challenge, loading, animation, menu work and involuntary waiting. Separate first run from repeat attempts and active players from spectators. Set project-specific targets before measuring.

## Verify
Compare medians, slow cases and counts under the same conditions. Preserve intentional tension. Check party membership, settings and control after retry. Use the optional timing script below for exported records.

## Reference
https://learn.microsoft.com/en-in/gaming/accessibility/xbox-accessibility-guidelines/116

## Optional timing report
Run python scripts/timing.py events.csv from this skill directory using Python 3.9+. Supply one completed interval per row with header metric,cohort,start_ms,end_ms. Use a monotonic clock per interval, e.g. retry,returning,100,2700. Group comparable devices, builds and network conditions separately. Report aborted attempts separately to avoid survivorship bias. The script reports nearest-rank p95 and median in ms. Small groups cannot establish a stable tail. No personal identifiers needed.
