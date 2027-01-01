---
name: software-architecture
description: "Define ownership and boundaries for game systems and scene lifetimes."
---
# software architecture

Preserve approved behavior and art direction. Use real 3D for scenes. Verify changes and recovery in the target project. Label untested claims. For shared work follow ../game-director/references/integration.md once. For visual production see ../scene-realism/references/visual-production.md.

## Apply
Map session, round and frame lifetimes. Assign each mutable fact one authoritative writer. Keep simulation callable independently from rendering and isolate storage or transport at boundaries. Prefer existing conventions. Introduce abstractions only for observed variation.

## Verify
Draw the state path for one feature, reset twice and reconnect. Verify one score commit, no stale references and no UI dependency in core rules.

## Reference
https://www.martinfowler.com/books/refactoring.html
