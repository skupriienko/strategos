---
name: strategos
description: Allocate force to bottleneck terrain, score Lencioni 5-Dysfunctions PR health, audit Conway's-Law isomorphism, and solve Looking-Glass payoffs.
---

# strategos

Zero-dependency Python 3.11+ engine for strategic engineering allocation and organizational topology.

## CLI Commands

- `strategos allocate-force --terrain-json <PATH> --budget <FLOAT>`
- `strategos lencioni-score --metrics-json <PATH>`
- `strategos lumen-audit --topology-json <PATH>`
- `strategos looking-glass --payoff-json <PATH>`
- `strategos check-license [--token <TOKEN>]`

## MCP Server (`strategos-mcp`)

Protocol: MCP `2026-07-28` stdio JSON-RPC 2.0 (4 MiB frame guard).
Tools: `allocate_force_concentration`, `score_lencioni_health`, `audit_conway_isomorphism`, `solve_looking_glass`.
