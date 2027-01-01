# Working together

Read once when multiple disciplines share a deliverable. A focused task can stay with one specialist. Explicit requests, approved behavior, existing assets and project conventions constrain every handoff. Preserve user edits. Scope changes to the task. Avoid generic polish or restyling. Genre, mood, visual style, realism, player count and input model are independent. Keep indie and party games open to any art direction.

## Pick the lead by the result requested

- Creative alternatives go to creative-direction. A playable loop goes to game-direction. Use game-director for cross-system integration or running the local lab. Use workflow-coordination only when dependencies need sequencing. These roles never delegate the same decision back to each other.
- Source selection belongs to asset-intelligence. Inspect an existing mesh with asset-check. Check import and launch with engine-validation.
- game-vehicles owns steering, drivetrain and tire contact. game-physics owns shared world forces and collisions. A camera reads the result and never changes grip. Use the Assetto World research rules in crossing.md for realistic cars. Keep designs original and unbranded.
- game-animation owns locomotion and foot locks. human-motion reviews weight transfer. advanced-motion handles retargeting or synchronized actions. physical-characters owns ragdoll transitions. Only one system moves a root per simulation step.
- game-feel owns response timing. gameplay-polish aligns existing cues. game-audio owns spatial emitters and acoustic paths. adaptive-audio owns mixing and musical state. Never reuse the retired v11 sound or similar substitutes.
- local-input owns physical device seats. online-sessions owns network membership. round-flow owns scoring and reset. social-multiplayer checks peer agreement. Never award again on replay or reconnect.
- visual-review diagnoses visible issues. game-showcase produces synchronized comparisons. game-critic evaluates play. quality-assessment scores supplied evidence. production-gates sets acceptance criteria. production-director reviews release readiness. completion-evidence summarizes results once.

## Join the work

1. Choose one acceptance test, one owner per state or file and one build. Skip unrelated disciplines. Do not turn a question or review into an edit. Use the existing engine when implementing. Keep a reversible baseline.
2. Agree on units, axes, clock, event identity, coordinate space and reset behavior for affected systems. Bind rendering, audio, HUD and camera to the same authoritative state. Deduplicate one-shot effects by event and instance. Clear transient effects on reset. Never create a second simulation to drive presentation.
3. For example, on a wet corner, weather owns road wetness, vehicle dynamics emits wheel contact and slip, effects read contact and material, audio uses the listener pose, camera damping changes only the view. Repeat dry, wet and restart with identical inputs. Verify tires, spray and sound agree. For co-op, replay one join, score, disconnect and rejoin without duplicate rewards.
4. Use actual 3D geometry, materials, lights and perspective for game scenes including stylized work. No flat image animation substitutes. Use ../../scene-realism/references/visual-production.md for visuals. Treat old benchmark scenarios as opt-in fixtures only. Do not default to the forest ranger or reuse old scenes for new projects.
5. Check the changed path, failure or cancel, recovery and an unaffected behavior. Separate plans, fixture results, measured engine runs, exported builds and human tests. Keep offline replays distinct from live gameplay. Report untested behavior and limitations. Use operations.md for integrated evidence. Stop when the requested outcome is verified.

For production audits choose the matching row in operations.md under 12.0.5 production checks. Keep one primary owner and add specialists only for failed or unresolved checks. A code review should identify duplicated state, conflicting clocks, unused dependencies and disposable test code accidentally included in builds. A regression pass alone cannot approve direction, motion or sound quality.
