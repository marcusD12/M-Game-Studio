---
name: game-economy
description: "Model currencies, acquisition, sinks and upgrade affordability."
---
# game economy

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
For each currency record opening stock, earn events, spending, conversion, caps and refund policy. Use closing = opening + sources - sinks with explicit floor and rounding rules. Compare low, median and high skill cohorts. Log seeded scenarios and change one variable at a time.

## Verify
Check duplicate rewards, negative balances, infinite conversion loops, unreachable goals and mandatory grinding. Count unsuccessful runs when reporting time to goal. Validate assumptions against real play before tuning.

## Further reading
https://machinations.io/docs/framework-basics

## Local utility
Simulate independent reward rolls each turn, then pay the fixed cost down to a zero floor. Count first hits after payment. Compare reward schedules on identical seeds.

From this skill folder run `python scripts/economy_simulator.py examples/economy_simulator.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.
