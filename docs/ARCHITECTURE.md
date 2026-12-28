# Architecture: strategos

This document specifies the internal architecture, Sun Tzu bottleneck force-concentration allocator, Lencioni 5-dysfunctions PR health scorer, Conway's-Law isomorphism auditor, minimax payoff solver, CLI/MCP interfaces, and AIAG-VDA FMEA for `strategos` (`v0.1.2`).

---

## 1. Architectural Overview

`strategos` is a **zero-runtime-dependency Python (`>=3.11`) strategic engineering and team-architecture auditor** (`dependencies = []` in `pyproject.toml`). It combines four deterministic mathematical checks inside `engine.py`—resource force-concentration, team health scoring, socio-technical graph isomorphism, and minimax strategy selection—exposed over CLI (`strategos`), Python SDK, and Stdio JSON-RPC 2.0 MCP (`strategos-mcp`).

---

## 2. End-to-End Strategic Audit Pipeline

```text
  +----------------------------+     +----------------------------+
  | TerrainObjectives / Budget | --> | cli.py (strategos) /       |
  | LencioniMetrics / Edges    |     | mcp_server.py (Stdio MCP)  |
  | Payoff Matrix              |     +----------------------------+
  +----------------------------+                   |
                                                  v
          +-------------------+-------------------+-------------------+
          v                   v                   v                   v
  +---------------+   +---------------+   +---------------+   +---------------+
  | allocate_     |   | score_        |   | audit_conway_ |   | solve_        |
  | force_        |   | lencioni_     |   | isomorphism() |   | looking_glass |
  | concentration |   | health()      |   | Comm vs Arch  |   | Minimax       |
  | () Bottleneck |   | 5-axis score  |   | edge match    |   | payoff matrix |
  +-------+-------+   +-------+-------+   +-------+-------+   +-------+-------+
          |                   |                   |                   |
          +-------------------+-------------------+-------------------+
                                                  |
                                                  v
                                     +----------------------------+
                                     | models.py + license_guard  |
                                     | Typed Dataclass Reports    |
                                     | Deterministic JSON Verdict |
                                     +----------------------------+
```

---

## 3. Core Module Responsibilities (`src/strategos/`)

| Module | Key Symbols / Responsibility |
| :--- | :--- |
| `src/strategos/engine.py` | Implements `allocate_force_concentration()`, `score_lencioni_health()`, `audit_conway_isomorphism()`, and `solve_looking_glass()`. |
| `src/strategos/models.py` | Typed dataclasses: `TerrainObjective`, `ForceAllocationReport`, `LencioniMetrics`, `LencioniReport`, `LumenReport`, `LookingGlassReport`. |
| `src/strategos/cli.py` | `strategos` CLI entrypoint (`allocate-force`, `lencioni-score`, `lumen-audit`, `looking-glass`, `check-license`). |
| `src/strategos/mcp_server.py` | `strategos-mcp` Stdio JSON-RPC 2.0 server exposing all four strategic analysis tools. |
| `src/strategos/license_guard.py` | License check helper (`Apache-2.0`). |

---

## 4. Analytical Capabilities & Invariants

1. **Force Concentration (`allocate_force_concentration`):** Allocates bounded engineering `budget` proportionally to `impact`, `bottleneck_factor`, and `resistance` while strictly enforcing `allocated_budget <= budget`.
2. **Lencioni Health (`score_lencioni_health`):** Scores five team-health dimensions (trust, conflict, commitment, accountability, results) into a deterministic `overall_score` and `healthy` flag.
3. **Conway's-Law Isomorphism (`audit_conway_isomorphism`):** Compares communication edges (`comm_edges`) against architecture edges (`arch_edges`) to detect socio-technical drift (`isomorphic: bool`).
4. **Looking-Glass Minimax (`solve_looking_glass`):** Selects the strategy maximizing the worst-case payoff across adversarial/environmental states (`best_strategy`).

---

## 5. AIAG-VDA Failure Mode & Effects Analysis (FMEA)

| Failure Mode | Potential Effect | Root Cause | Severity | Mitigation | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Budget overrun | Overcommitted roadmap | Unbounded allocation math | High | Hard `allocated_budget <= budget` invariant | Quickstart + unit tests |
| Undetected Conway drift | Tightly coupled silos | Divergent comm/arch edges | High | `audit_conway_isomorphism()` | Graph fixture tests |
| Non-deterministic strategy | Unrepeatable planning | Unbounded heuristic search | Medium | Deterministic minimax payoff solver | Matrix unit tests |
| Misuse for HR scoring | Unethical evaluation | Treating scores as personal KPIs | High | Explicit `When NOT to Use` policy | README + doc review |
| Empty payoff matrix | Index/value error | Missing strategy row | Medium | Input validation in `engine.py` | Edge-case tests |
| Invalid CLI JSON payload | Unhandled crash | Malformed input | Low | Explicit error reporting | CLI tests |

---

## 6. Exit Codes & Integration

| Exit Code | Meaning | Action |
| :--- | :--- | :--- |
| `0` | Strategic analysis completed cleanly | Consume JSON report |
| `1` | Input or modeling constraint failure | Inspect diagnostics JSON |
| `2` | Invalid CLI flag or subcommand | Run `strategos --help` |

---

## 7. Related Documentation

- [README](../README.md) — overview, quickstart, CLI/MCP, and competitive matrix
- [Specification](spec.md) — formal contract
- [Quickstart Example](../examples/quickstart.py) — runnable end-to-end script
- [Competitive Research](COMPETITIVE_RESEARCH.md) — comparison vs `Gambit`, `Nashpy`, `Team Topologies`, and `OnlineWardleyMaps`

## 8. Operational Constraints

- Zero runtime Python dependencies (`dependencies = []`, Python `>=3.11`).
- Offline deterministic execution: does not track tickets or perform HR performance evaluations.
- Strict `mypy` typing (`strict = true`) and `ruff` linting configured in `pyproject.toml`.
- Licensed under **Apache-2.0** (`LICENSE`).

## 9. Verification Summary

- Run `pytest -q` and `mypy src/strategos` to verify all four analytical engines and strict types.
- Run `python examples/quickstart.py` to verify force allocation, Lencioni scoring, Conway audit, and minimax solving.

## 10. Supported CLI Subcommands

- `strategos allocate-force`, `strategos lencioni-score`, `strategos lumen-audit`, `strategos looking-glass`, `strategos check-license`.
- Zero outbound network calls during any analysis; safe for air-gapped planning environments.
- Refer to `docs/spec.md` for complete threshold defaults and schema contracts.
