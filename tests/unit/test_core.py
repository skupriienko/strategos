"""Unit tests for Strategos, Lencioni-Meter, Lumen, Looking-Glass, and license guard."""

from __future__ import annotations

import hashlib
import hmac

import pytest

from strategos_sun_tzu_lencioni import (
    LencioniMetrics,
    TerrainObjective,
    allocate_force_concentration,
    audit_conway_isomorphism,
    check_license,
    score_lencioni_health,
    solve_looking_glass,
)


def test_allocate_force_concentration_prioritizes_leverage() -> None:
    objs = [
        TerrainObjective("low_prio", impact=2.0, bottleneck_factor=1.0, resistance=4.0),
        TerrainObjective("chokepoint", impact=10.0, bottleneck_factor=3.0, resistance=2.0),
    ]
    rep = allocate_force_concentration(objs, budget=10.0)
    assert 0.0 < rep.allocated_budget <= 10.0
    assert rep.allocations[0]["name"] == "chokepoint"
    assert rep.allocations[0]["allocated_force"] > rep.allocations[1]["allocated_force"]


def test_score_lencioni_health_healthy_and_weakest() -> None:
    rep = score_lencioni_health(
        LencioniMetrics(
            review_comment_constructiveness=0.85,
            healthy_debate_ratio=0.75,
            decision_followthrough_rate=0.90,
            blocker_ownership_rate=0.80,
            goal_attainment_rate=0.95,
        )
    )
    assert rep.healthy is True
    assert rep.weakest_pillar == "conflict"


def test_audit_conway_isomorphism() -> None:
    rep = audit_conway_isomorphism(
        comm_edges=[("teamA", "teamB"), ("teamB", "teamC")],
        arch_edges=[("teamB", "teamA"), ("teamC", "teamB")],
    )
    assert rep.isomorphic is True
    assert rep.jaccard_alignment == 1.0


def test_solve_looking_glass_minimax() -> None:
    matrix = {
        "flank": {"defend_center": 3.0, "defend_flank": 1.0},
        "feint": {"defend_center": 2.0, "defend_flank": 2.5},
    }
    rep = solve_looking_glass(matrix)
    assert rep.best_strategy == "feint"
    assert rep.guaranteed_payoff == 2.0


def test_license_guard_modes(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("STRATEGOS_ENFORCE_LICENSE", raising=False)
    assert check_license().authorized is True

    monkeypatch.setenv("STRATEGOS_ENFORCE_LICENSE", "1")
    monkeypatch.delenv("STRATEGOS_LICENSE", raising=False)
    assert check_license().authorized is False

    secret = "strat-secret"
    payload = "strategos_live_org1"
    sig = hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()
    monkeypatch.setenv("STRATEGOS_SIGNING_SECRET", secret)
    assert check_license(f"{payload}.{sig}").authorized is True
    assert check_license(f"{payload}.bad").authorized is False
