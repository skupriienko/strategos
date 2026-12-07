"""Mutation-killing tests for Lencioni veto, Conway drift, and Looking-Glass errors."""

from __future__ import annotations

import pytest

from strategos_sun_tzu_lencioni import (
    LencioniMetrics,
    audit_conway_isomorphism,
    score_lencioni_health,
    solve_looking_glass,
)


def test_mutation_single_low_pillar_marks_team_unhealthy() -> None:
    # Average is (1.0*4 + 0.2)/5 = 0.84 >= 0.70, but weakest pillar < 0.50!
    rep = score_lencioni_health(LencioniMetrics(0.2, 1.0, 1.0, 1.0, 1.0))
    assert rep.overall_score >= 0.70
    assert rep.healthy is False
    assert rep.weakest_pillar == "trust"


def test_mutation_conway_drift_reports_missing_and_unused() -> None:
    rep = audit_conway_isomorphism(
        comm_edges=[("a", "c")],
        arch_edges=[("a", "b")],
        min_alignment=0.70,
    )
    assert rep.isomorphic is False
    assert rep.missing_comm_edges == (("a", "b"),)
    assert rep.unused_comm_edges == (("a", "c"),)


def test_mutation_empty_payoff_matrix_raises() -> None:
    with pytest.raises(ValueError):
        solve_looking_glass({})
