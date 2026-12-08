# strategos Technical Specification

**Package:** `strategos` (`strategos`) · **Version:** `0.1.1`

## Problem Statement

Engineering teams spread effort thinly across non-bottleneck work and drift away from architectural communication boundaries.

## Architecture & Modules

- `engine.py` — `allocate_force_concentration`, `score_lencioni_health`, `audit_conway_isomorphism`, `solve_looking_glass`.
- `models.py` — `TerrainObjective`, `ForceAllocationReport`, `LencioniMetrics`, `LencioniReport`, `LumenReport`, `LookingGlassReport`.

## Invariants & Verification

- Allocated budget never exceeds total `budget`.
- Conway isomorphism computes exact Jaccard alignment between communication and architecture edge sets.
