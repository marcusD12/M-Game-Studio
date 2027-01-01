---
name: game-regression
description: "Compile, launch, automate gameplay checks and isolate regressions in game projects."
---
# game regression

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Inspect build scripts and engine version. Use project-native tests first. Separate pure logic tests, scene integration and packaged launch smoke tests. Run a fixed seed from boot through start, input, outcome and restart. Capture errors, frame, input trace and environment. Compare stable screenshot regions at fixed resolution, masking nondeterministic content. Reproduce the smallest failure, change one cause and rerun that case plus adjacent tests. Bound retries and retain logs.

## Acceptance checks
Check missing references, controller-only menu, checkpoint reload, repeated scene changes, disconnected player and shutdown. Report exact commands, build identity, pass/fail/blocked counts and unresolved issues. Compilation cannot establish a playable build.

## Further reading
These sources inform the workflow. Treat specific parameters and exercises as design proposals. Confirm APIs against the project version.
- https://dev.epicgames.com/documentation/en-us/unreal-engine/write-cplusplus-tests-in-unreal-engine
- https://docs.unity3d.com/es/2021.1/Manual/com.unity.test-framework.html
- https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine

## Optional trace checker
If local Python 3.9+ is available, run python scripts/check_trace.py trace.jsonl from this skill directory. Export one session as ordered JSON lines with nonnegative integer tick, event and nonempty string IDs. Use one namespace across the session. Example:
```jsonl
{"tick":0,"event":"observed","actor":"a","target":"b","point":[2,0,1]}
{"tick":1,"event":"last_known","actor":"a","target":"b","point":[2,0,1]}
{"tick":2,"event":"claim","task":"lever","actor":"a"}
{"tick":3,"event":"release","task":"lever","actor":"a"}
{"tick":4,"event":"score","round":"r1","award":"finish-a"}
```
Emit observed only for genuine evidence updates. Use last_known for the raw evidence position in meters, never the predicted search destination. Normalize lease expiry as release and identify each award uniquely within a round. A nonzero exit indicates invalid data or an invariant violation. This checks exported events only. Missing instrumentation can hide errors.
