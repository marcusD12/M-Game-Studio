---
name: gameplay-analytics
description: "Measure playtest outcomes, match balance, friction and cohorts."
---
# gameplay analytics

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Define each event, unit, eligibility, denominator and deduplication rule. Use minimal local pseudonymous data. Obtain permission for external telemetry. Segment by build, device, map and experience. Distinguish dropped sessions from losses.

## Verify
Reconcile totals against raw rows. Report counts alongside rates and note sample limitations. Swap sides and repeat before blaming a map. Investigate outliers through observation.

## Further reading
https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/

## Local utility
Use one row per match with unique seat or faction labels. Null winner means draw. Rates use all appearances. Compare like formats and rotate players to control for skill.

From this skill folder run `python scripts/balance_analyzer.py examples/balance_analyzer.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.
