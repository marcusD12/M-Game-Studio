---
name: gameplay-analytics
description: "Measure playtest outcomes, match balance, friction and cohorts."
---
# gameplay analytics

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Define each event, unit, eligibility, denominator and deduplication rule. Use minimal local pseudonymous data. Obtain permission for external telemetry. Segment by build, device, map and experience. Distinguish dropped sessions from losses.

## Verify
Reconcile totals against raw rows. Report counts alongside rates and note sample limitations. Swap sides and repeat before blaming a map. Investigate outliers through observation.

## Further reading
https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/

## Local utility
Use one row per match with unique seat or faction labels. Null winner means draw. Rates use all appearances. Compare like formats and rotate players to control for skill.

From this skill folder run `python scripts/balance_analyzer.py examples/balance_analyzer.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.
