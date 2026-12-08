"""Core engine for Strategos, Lencioni-Meter, Lumen, and Looking-Glass."""

from __future__ import annotations

import math
from typing import Any

from .models import (
    ForceAllocationReport,
    LencioniMetrics,
    LencioniReport,
    LookingGlassReport,
    LumenReport,
    TerrainObjective,
)


def allocate_force_concentration(
    objectives: list[TerrainObjective],
    budget: float,
) -> ForceAllocationReport:
    """Allocate force to bottleneck terrain maximizing (impact * bottleneck / resistance)."""
    if budget <= 0.0 or not math.isfinite(budget) or not objectives:
        return ForceAllocationReport(total_budget=max(0.0, budget), allocated_budget=0.0)

    scored: list[tuple[float, TerrainObjective]] = []
    for obj in objectives:
        if obj.resistance <= 0.0 or obj.impact <= 0.0 or obj.bottleneck_factor <= 0.0:
            continue
        leverage = (obj.impact * obj.bottleneck_factor) / obj.resistance
        scored.append((leverage, obj))

    scored.sort(key=lambda item: (-item[0], item[1].name))
    remaining = budget
    allocations: list[dict[str, Any]] = []
    for leverage, obj in scored:
        if remaining <= 0.0:
            break
        if remaining >= obj.min_viable_force:
            # Concentrate force rather than diluting below min_viable_force
            grant = min(remaining, max(obj.min_viable_force, round(remaining * 0.6, 4)))
            remaining = round(remaining - grant, 6)
            allocations.append(
                {
                    "name": obj.name,
                    "leverage": round(leverage, 4),
                    "allocated_force": round(grant, 4),
                }
            )

    allocated_total = round(budget - remaining, 4)
    return ForceAllocationReport(
        total_budget=budget,
        allocated_budget=allocated_total,
        allocations=tuple(allocations),
    )


def _clamp01(val: float) -> float:
    if not math.isfinite(val):
        return 0.0
    return max(0.0, min(1.0, val))


def score_lencioni_health(
    metrics: LencioniMetrics,
    healthy_threshold: float = 0.70,
) -> LencioniReport:
    """Score team health across Lencioni's 5 Dysfunctions pillars."""
    pillars = {
        "trust": round(_clamp01(metrics.review_comment_constructiveness), 4),
        "conflict": round(_clamp01(metrics.healthy_debate_ratio), 4),
        "commitment": round(_clamp01(metrics.decision_followthrough_rate), 4),
        "accountability": round(_clamp01(metrics.blocker_ownership_rate), 4),
        "results": round(_clamp01(metrics.goal_attainment_rate), 4),
    }
    overall = round(sum(pillars.values()) / 5.0, 4)
    weakest = min(pillars, key=lambda k: (pillars[k], k))
    return LencioniReport(
        overall_score=overall,
        healthy=overall >= healthy_threshold and pillars[weakest] >= 0.50,
        weakest_pillar=weakest,
        pillar_scores=pillars,
    )


def _norm_edge(a: str, b: str) -> tuple[str, str]:
    x, y = a.strip(), b.strip()
    return (x, y) if x <= y else (y, x)


def audit_conway_isomorphism(
    comm_edges: list[tuple[str, str]],
    arch_edges: list[tuple[str, str]],
    min_alignment: float = 0.70,
) -> LumenReport:
    """Audit Conway's-Law isomorphism between communication and architecture graphs."""
    comm_set = {_norm_edge(a, b) for a, b in comm_edges if a.strip() and b.strip()}
    arch_set = {_norm_edge(a, b) for a, b in arch_edges if a.strip() and b.strip()}

    union = comm_set | arch_set
    if not union:
        return LumenReport(jaccard_alignment=1.0, isomorphic=True)

    inter = comm_set & arch_set
    jaccard = round(len(inter) / len(union), 4)
    missing = tuple(sorted(arch_set - comm_set))
    unused = tuple(sorted(comm_set - arch_set))
    return LumenReport(
        jaccard_alignment=jaccard,
        isomorphic=jaccard >= min_alignment,
        missing_comm_edges=missing,
        unused_comm_edges=unused,
    )


def solve_looking_glass(payoff_matrix: dict[str, dict[str, float]]) -> LookingGlassReport:
    """Solve asymmetric counter-positioning using minimax worst-case payoff."""
    if not payoff_matrix:
        raise ValueError("payoff_matrix must not be empty")

    strategy_scores: dict[str, float] = {}
    worst_counter: dict[str, str] = {}

    for strat, responses in payoff_matrix.items():
        if not responses:
            raise ValueError(f"Strategy {strat!r} has no counter-responses")
        min_resp = min(responses, key=lambda r: (responses[r], r))
        strategy_scores[strat] = float(responses[min_resp])
        worst_counter[strat] = min_resp

    best_strat = max(strategy_scores, key=lambda s: (strategy_scores[s], s))
    return LookingGlassReport(
        best_strategy=best_strat,
        guaranteed_payoff=strategy_scores[best_strat],
        counter_response=worst_counter[best_strat],
        strategy_scores=strategy_scores,
    )
