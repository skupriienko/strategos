# strategos

![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/strategos/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/strategos/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

Engineering teams waste capacity when effort is spread thinly across non-bottleneck work and when team communication drifts from software architecture. `strategos` quantifies Sun Tzu bottleneck force-concentration, Lencioni 5-dysfunctions PR health, Conway's-Law isomorphism, and minimax payoff matrices.

## The Problem Effort Spread & Conway Drift

Engineering teams waste capacity when effort is spread thinly across non-bottleneck work and when team communication drifts from software architecture. `strategos` quantifies Sun Tzu bottleneck force-concentration, Lencioni 5-dysfunctions PR health, Conway's-Law isomorphism, and minimax payoff matrices.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Run `strategos` via the Python API, CLI, or MCP server.

### Python API (`examples/quickstart.py`)

```python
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
            ),
            TerrainObjective(name="docs-polish", impact=3.0, bottleneck_factor=0.8, resistance=1.0),
        ],
        budget=10.0,
    )
    assert alloc.allocated_budget <= 10.0

    health = score_lencioni_health(LencioniMetrics(0.9, 0.85, 0.8, 0.85, 0.9))
    assert health.healthy is True

    conway = audit_conway_isomorphism(
        comm_edges=[("team-a", "team-b")],
        arch_edges=[("team-a", "team-b")],
    )
    assert conway.isomorphic is True

    lg = solve_looking_glass(
        {"harden": {"attack": 5.0, "idle": 3.0}, "ignore": {"attack": -4.0, "idle": 4.0}}
    )
    assert lg.best_strategy == "harden"
    print("strategos quickstart passed:", lg.best_strategy, health.overall_score)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
strategos --help
```

Available subcommands: `allocate-force`, `lencioni-score`, `lumen-audit`, `looking-glass`, `check-license`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "strategos": {
      "command": "strategos-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `allocate_force_concentration`, `score_lencioni_health`, `audit_conway_isomorphism`, `solve_looking_glass`.
- `models.py` — `TerrainObjective`, `ForceAllocationReport`, `LencioniMetrics`, `LencioniReport`, `LumenReport`, `LookingGlassReport`.

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Capability | `strategos` | `Gambit` (`pygambit`) | `Nashpy` | `Team Topologies` Kit | `OnlineWardleyMaps` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Bottleneck force-concentration | Built-in | No | No | Manual | Visual only |
| Lencioni 5-dysfunctions score | Built-in | No | No | Manual | No |
| Conway's-Law isomorphism audit | Built-in | No | No | Qualitative | No |
| Minimax payoff solver | Built-in | Full Nash/QRE | 2-player Nash | No | No |
| Stdio MCP server | Built-in (`strategos-mcp`) | No | No | No | No |
| Runtime dependencies | `0` (stdlib) | C++ core | NumPy/SciPy | Templates | Web app |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## When NOT to Use

Do not use `strategos` for HR performance evaluations or real-time project-management ticket tracking.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
