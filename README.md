# strategos-sun-tzu-lencioni

[![CI](https://github.com/skupriienko/strategos-sun-tzu-lencioni/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/strategos-sun-tzu-lencioni/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

Zero-dependency force-concentration allocator, team-health scorer, Conway isomorphism auditor, and strategy solver.

## Why It Exists & Architecture

Engineering organizations and multi-agent systems routinely misallocate effort across competing fronts while ignoring Conway's Law coupling and team dysfunction signals. `strategos-sun-tzu-lencioni` models force concentration, scores team health dimensions, audits architecture-org isomorphism, and evaluates strategic trade-offs.

### Module Layout

- `engine.py` — Core engines for force allocation, team-health scoring, Conway isomorphism auditing, and strategic framing.
- `models.py` — Typed immutable reports and diagnostic structures.
- `cli.py` & `mcp_server.py` — CLI (`allocate-force`, `lencioni-score`, `lumen-audit`, `looking-glass`) and MCP server.

## Installation

```bash
pip install "git+https://github.com/skupriienko/strategos-sun-tzu-lencioni.git"
```

## Quickstart

### CLI

```bash
strategos-sun-tzu-lencioni allocate-force --input fronts.json
strategos-sun-tzu-lencioni lencioni-score --input team.json
strategos-sun-tzu-lencioni lumen-audit --input org_arch.json
```

Available CLI subcommands: `allocate-force`, `lencioni-score`, `lumen-audit`, `looking-glass`, `check-license`.

### Python API

```python
from strategos_sun_tzu_lencioni.engine import score_lencioni_health

report = score_lencioni_health({"trust": 0.8, "conflict": 0.7, "commitment": 0.75, "accountability": 0.65, "results": 0.85})
print(report)
```

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "strategos-sun-tzu-lencioni": {
      "command": "strategos-sun-tzu-lencioni-mcp",
      "args": []
    }
  }
}
```

Exposed MCP tools: `allocate_force_concentration`, `score_lencioni_health`, `audit_conway_isomorphism`, `solve_looking_glass`.

All MCP tools communicate over newline-delimited JSON-RPC 2.0 on `stdio` with deterministic outputs and zero external network calls.

## Development & Verification

```bash
pytest -q
```

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

Dual-licensed under **Apache-2.0** for open-source and **Community Seed** usage (`< 200` employees and `< $10M` annual revenue), and a commercial license for larger organizations. See [LICENSE](LICENSE) and [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md) for details.
