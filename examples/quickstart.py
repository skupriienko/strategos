"""Quickstart example for strategos."""

from strategos import (
    LencioniMetrics,
    TerrainObjective,
    allocate_force_concentration,
    audit_conway_isomorphism,
    score_lencioni_health,
    solve_looking_glass,
)


def main() -> None:
    alloc = allocate_force_concentration(
        objectives=[
            TerrainObjective(
                name="checkout-latency", impact=9.0, bottleneck_factor=1.5, resistance=2.0
            ),  # noqa: E501
            TerrainObjective(name="docs-polish", impact=3.0, bottleneck_factor=0.8, resistance=1.0),
        ],
        budget=10.0,
    )
    assert alloc.allocated_budget <= 10.0  # noqa: S101

    health = score_lencioni_health(LencioniMetrics(0.9, 0.85, 0.8, 0.85, 0.9))
    assert health.healthy is True  # noqa: S101

    conway = audit_conway_isomorphism(
        comm_edges=[("team-a", "team-b")],
        arch_edges=[("team-a", "team-b")],
    )
    assert conway.isomorphic is True  # noqa: S101

    lg = solve_looking_glass(
        {"harden": {"attack": 5.0, "idle": 3.0}, "ignore": {"attack": -4.0, "idle": 4.0}}
    )  # noqa: E501
    assert lg.best_strategy == "harden"  # noqa: S101
    print("strategos quickstart passed:", lg.best_strategy, health.overall_score)


if __name__ == "__main__":
    main()
