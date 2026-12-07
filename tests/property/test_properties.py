"""Property-based invariant tests for allocation budget, clamping, and Jaccard."""

from __future__ import annotations

from strategos_sun_tzu_lencioni import (
    LencioniMetrics,
    TerrainObjective,
    allocate_force_concentration,
    audit_conway_isomorphism,
    score_lencioni_health,
)


def test_property_allocated_never_exceeds_budget() -> None:
    objs = [
        TerrainObjective(f"t{i}", impact=float(i + 1), bottleneck_factor=2.0, resistance=1.0)
        for i in range(6)
    ]
    for budget in (1.0, 5.0, 20.0):
        rep = allocate_force_concentration(objs, budget=budget)
        assert rep.allocated_budget <= budget + 1e-6


def test_property_lencioni_clamps_out_of_range_inputs() -> None:
    rep = score_lencioni_health(LencioniMetrics(2.5, -1.0, 0.5, 1.0, 0.8))
    assert 0.0 <= rep.overall_score <= 1.0
    assert rep.pillar_scores["trust"] == 1.0
    assert rep.pillar_scores["conflict"] == 0.0


def test_property_conway_jaccard_symmetric_and_bounded() -> None:
    r1 = audit_conway_isomorphism([("a", "b")], [("a", "b"), ("b", "c")])
    r2 = audit_conway_isomorphism([("a", "b"), ("b", "c")], [("a", "b")])
    assert r1.jaccard_alignment == r2.jaccard_alignment
    assert 0.0 <= r1.jaccard_alignment <= 1.0
