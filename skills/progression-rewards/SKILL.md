---
name: progression-rewards
description: "Design unlocks, progression curves and difficulty transitions."
---
# progression rewards

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Map each unlock to a new decision or expression. Separate skill gates from resource requirements. Provide a usable starting build and a way to recover from poor choices. Compare optional challenge, alternative paths and endgame continuation.

## Verify
Track stage attempts, quits, retries and completions by skill band. Inspect drops around unlocks. Test a returning player, an unlucky streak and progression without optional purchases.

## Further reading
https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/

## Local utility
Ordered stage cohorts. Flag increases in failure fraction over the previous stage when both samples meet the minimum. Keep quits and retries separately tagged. This is a descriptive screen.

From this skill folder run `python scripts/difficulty_analyzer.py examples/difficulty_analyzer.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

Thresholds use exact rational comparisons from decimal input. Compare adjacent sufficiently sampled stages.
