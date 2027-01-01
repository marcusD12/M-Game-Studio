---
name: player-frustration
description: "Measure gameplay friction, downtime, retries and repeated obstacles."
---
# player frustration

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Map failure to the next controllable moment. Split time into necessary challenge, loading, animation, menu work and involuntary waiting. Separate first run from repeat attempts and active players from spectators. Set project-specific targets before measuring.

## Verify
Compare medians, slow cases and counts under the same conditions. Preserve intentional tension. Check party membership, settings and control after retry. Use the optional timing script below for exported records.

## Reference
https://learn.microsoft.com/en-in/gaming/accessibility/xbox-accessibility-guidelines/116

## Optional timing report
Run python scripts/timing.py events.csv from this skill directory using Python 3.9+. Supply one completed interval per row with header metric,cohort,start_ms,end_ms. Use a monotonic clock per interval, e.g. retry,returning,100,2700. Group comparable devices, builds and network conditions separately. Report aborted attempts separately to avoid survivorship bias. The script reports nearest-rank p95 and median in ms. Small groups cannot establish a stable tail. No personal identifiers needed.
