---
name: progression-rewards
description: "Design unlocks, progression curves and difficulty transitions."
---
# progression rewards

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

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
