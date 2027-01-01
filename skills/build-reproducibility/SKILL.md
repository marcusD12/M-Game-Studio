---
name: build-reproducibility
description: "Make game builds repeatable and diagnose inconsistent packaging."
---
# build reproducibility

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Record source revision, engine, compiler, SDK, target, flags, dependency locks, asset importer settings and seed. Separate generated caches and credentials. Use stable ordering and reproducible timestamps where supported.

## Verify
Build twice from clean isolated directories. Compare manifests and hashes, isolate timestamps, signatures and generated metadata. Distinguish functional equivalence from byte identity. Launch the packaged result.

## Reference
https://reproducible-builds.org/specs/source-date-epoch/
