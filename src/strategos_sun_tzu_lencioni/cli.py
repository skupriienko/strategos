"""CLI entrypoint for strategos-sun-tzu-lencioni."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import (
    allocate_force_concentration,
    audit_conway_isomorphism,
    score_lencioni_health,
    solve_looking_glass,
)
from .license_guard import check_license
from .models import LencioniMetrics, TerrainObjective


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="strategos-sun-tzu-lencioni",
        description="Strategic Engineering & Team Topology Engine",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_f = sub.add_parser("allocate-force", help="Allocate force to bottleneck terrain")
    p_f.add_argument("--terrain-json", required=True, type=Path)
    p_f.add_argument("--budget", required=True, type=float)

    p_l = sub.add_parser("lencioni-score", help="Score Lencioni 5-Dysfunctions health")
    p_l.add_argument("--metrics-json", required=True, type=Path)

    p_lu = sub.add_parser("lumen-audit", help="Audit Conway's-Law isomorphism")
    p_lu.add_argument("--topology-json", required=True, type=Path)

    p_lg = sub.add_parser("looking-glass", help="Solve Looking-Glass minimax payoff")
    p_lg.add_argument("--payoff-json", required=True, type=Path)

    p_lic = sub.add_parser("check-license", help="Check commercial license status")
    p_lic.add_argument("--token", default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run CLI and return POSIX exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "allocate-force":
        raw = json.loads(args.terrain_json.read_text(encoding="utf-8"))
        objs = [
            TerrainObjective(
                name=str(x["name"]),
                impact=float(x["impact"]),
                bottleneck_factor=float(x["bottleneck_factor"]),
                resistance=float(x["resistance"]),
                min_viable_force=float(x.get("min_viable_force", 1.0)),
            )
            for x in raw
        ]
        res = allocate_force_concentration(objs, budget=args.budget)
        print(json.dumps(res.to_dict(), indent=2))
        return 0

    if args.command == "lencioni-score":
        raw = json.loads(args.metrics_json.read_text(encoding="utf-8"))
        m = LencioniMetrics(
            review_comment_constructiveness=float(raw["review_comment_constructiveness"]),
            healthy_debate_ratio=float(raw["healthy_debate_ratio"]),
            decision_followthrough_rate=float(raw["decision_followthrough_rate"]),
            blocker_ownership_rate=float(raw["blocker_ownership_rate"]),
            goal_attainment_rate=float(raw["goal_attainment_rate"]),
        )
        l_res = score_lencioni_health(m)
        print(json.dumps(l_res.to_dict(), indent=2))
        return 0 if l_res.healthy else 1

    if args.command == "lumen-audit":
        raw = json.loads(args.topology_json.read_text(encoding="utf-8"))
        comm = [(str(e[0]), str(e[1])) for e in raw.get("comm_edges", [])]
        arch = [(str(e[0]), str(e[1])) for e in raw.get("arch_edges", [])]
        lu_res = audit_conway_isomorphism(comm, arch)
        print(json.dumps(lu_res.to_dict(), indent=2))
        return 0 if lu_res.isomorphic else 1

    if args.command == "looking-glass":
        raw = json.loads(args.payoff_json.read_text(encoding="utf-8"))
        lg_res = solve_looking_glass(raw)
        print(json.dumps(lg_res.to_dict(), indent=2))
        return 0

    if args.command == "check-license":
        status = check_license(token=args.token)
        print(json.dumps(status.to_dict(), indent=2))
        return 0 if status.authorized else 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
