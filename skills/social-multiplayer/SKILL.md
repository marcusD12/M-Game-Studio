---
name: social-multiplayer
description: "Design friend-group sessions, cooperative tasks, spectators and social feedback."
---
# social multiplayer

For game worlds, demonstrations, stills and cinematics use actual 3D geometry, materials, light and camera perspective, including stylized projects. Never substitute flat illustration, sprites or image warping for a 3D scene. Follow ../scene-realism/references/visual-production.md whenever producing visuals.
Preserve the user's art direction, approved features and project edits. Genre never dictates style. Identify the player's goal and the specific frustration or opportunity. Verify the affected path and recovery when possible. State what remains untested. Keep original work distinct from reference material.

## Apply
Design complementary roles with optional overlap and nonverbal cues. Keep lobby membership through rematches. Define revival, vote, spectator visibility, ping cooldown and reconnect policy. Make humorous event summaries opt-in and grounded in actual events.

## Verify
Test friends joining late, an absent teammate, voice disabled and no host. Verify muted users, hidden information, control transfers and one agreed score. Measure inactive time per seat.

## Further reading
https://partner.steamgames.com/doc/features/multiplayer/networking

## Local utility
Compare canonical gameplay snapshots or stable state IDs at acknowledged ticks. Exclude cosmetic particles and interpolation. Logs must cover the same roster period.

From this skill folder run `python scripts/multiplayer_validator.py examples/multiplayer_validator.json` with Python 3.9+. Replace the synthetic example with a separate matching project export. JSON output contains findings. A successful process means analysis completed, not that the project passed. Keep inputs local and review flags in context.

For integrated evidence use game-director and its references/operations.md. Keep fixture, engine, packaged and human tests separate.

Declare integer_fields for integral top-level scores. Invalid or empty snapshots are incomplete. Keep large IDs as strings. Compare rules independently of peer agreement.
