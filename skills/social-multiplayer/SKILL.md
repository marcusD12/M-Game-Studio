---
name: social-multiplayer
description: "Design friend-group and spectator interactions or check peer agreement on supplied roster and gameplay snapshots."
---
# social multiplayer

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Design complementary roles with optional overlap and nonverbal cues. Keep lobby membership through rematches. Define revival, vote, spectator visibility, ping cooldown and reconnect policy. Make humorous event summaries opt-in and grounded in actual events.

## Verify
Test friends joining late, an absent teammate, voice disabled and no host. Verify muted users, hidden information, control transfers and one agreed score. Measure inactive time per seat.

## Further reading
https://partner.steamgames.com/doc/features/multiplayer/networking

## Local utility
Compare canonical gameplay snapshots or stable state IDs at acknowledged ticks. Exclude cosmetic particles and interpolation. Logs must cover the same roster period.

From this skill folder run `python scripts/multiplayer_validator.py examples/multiplayer_validator.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

Declare integer_fields for integral top-level scores. Invalid or empty snapshots are incomplete. Keep large IDs as strings. Compare rules independently of peer agreement.
