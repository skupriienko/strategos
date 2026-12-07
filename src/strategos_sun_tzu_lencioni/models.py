"""Data models for Strategos, Lencioni-Meter, Lumen, and Looking-Glass."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class TerrainObjective:
    """Bottleneck terrain objective for Sun Tzu force-concentration."""

    name: str
    impact: float
    bottleneck_factor: float
    resistance: float
    min_viable_force: float = 1.0


@dataclass(frozen=True, slots=True)
class ForceAllocationReport:
    """Result of allocating force budget to bottleneck terrain."""

    total_budget: float
    allocated_budget: float
    allocations: tuple[dict[str, Any], ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return {
            "total_budget": self.total_budget,
            "allocated_budget": self.allocated_budget,
            "allocations": list(self.allocations),
        }


@dataclass(frozen=True, slots=True)
class LencioniMetrics:
    """PR-review & team-interaction signals for 5-Dysfunctions scoring."""

    review_comment_constructiveness: float  # 0..1 (Trust)
    healthy_debate_ratio: float  # 0..1 (Conflict)
    decision_followthrough_rate: float  # 0..1 (Commitment)
    blocker_ownership_rate: float  # 0..1 (Accountability)
    goal_attainment_rate: float  # 0..1 (Results)


@dataclass(frozen=True, slots=True)
class LencioniReport:
    """Result of Lencioni 5-Dysfunctions team health scoring."""

    overall_score: float
    healthy: bool
    weakest_pillar: str
    pillar_scores: dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class LumenReport:
    """Result of Conway's-Law communication-to-architecture isomorphism audit."""

    jaccard_alignment: float
    isomorphic: bool
    missing_comm_edges: tuple[tuple[str, str], ...] = field(default_factory=tuple)
    unused_comm_edges: tuple[tuple[str, str], ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return {
            "jaccard_alignment": self.jaccard_alignment,
            "isomorphic": self.isomorphic,
            "missing_comm_edges": [list(e) for e in self.missing_comm_edges],
            "unused_comm_edges": [list(e) for e in self.unused_comm_edges],
        }


@dataclass(frozen=True, slots=True)
class LookingGlassReport:
    """Result of asymmetric counter-positioning minimax payoff solver."""

    best_strategy: str
    guaranteed_payoff: float
    counter_response: str
    strategy_scores: dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
