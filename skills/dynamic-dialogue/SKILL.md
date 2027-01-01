---
name: dynamic-dialogue
description: "Implement reactive dialogue, conditions, interruptions and repetition limits."
---
# dynamic dialogue

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Give lines stable IDs, conditions, priority, cooldown, specificity, localization key and fallback. Rank valid lines by urgency then novelty. Resume or discard interrupted speech explicitly. Commit consequential choices exactly once and separate narrative state from rendered text.

## Verify
Run a dialogue tree with missing flags, changed order and save reload. Check subtitles, mixed-language names, skipped lines, cycles and inaccessible choices.

## Further reading
https://www.inklestudios.com/ink/web-tutorial/

## Local utility
Use chronological lines. Flag exact repeats per speaker after case and whitespace normalization within the preceding window of lines. Review intentional refrains manually.

From this skill folder run `python scripts/dialogue_auditor.py examples/dialogue_auditor.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

Use ignore_punctuation=true optionally to detect repeated lines with changed punctuation. Review intentional pauses and punctuation-only barks separately.
