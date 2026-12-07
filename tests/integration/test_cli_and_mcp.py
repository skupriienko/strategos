"""Integration tests for CLI subcommands and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from strategos_sun_tzu_lencioni.cli import main as cli_main
from strategos_sun_tzu_lencioni.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_integration_cli_end_to_end(tmp_path: Path) -> None:
    terrain_path = tmp_path / "terrain.json"
    terrain_path.write_text(
        json.dumps([{"name": "core", "impact": 10.0, "bottleneck_factor": 2.0, "resistance": 1.0}]),
        encoding="utf-8",
    )
    assert cli_main(["allocate-force", "--terrain-json", str(terrain_path), "--budget", "5.0"]) == 0

    metrics_path = tmp_path / "metrics.json"
    metrics_path.write_text(
        json.dumps(
            {
                "review_comment_constructiveness": 0.8,
                "healthy_debate_ratio": 0.8,
                "decision_followthrough_rate": 0.8,
                "blocker_ownership_rate": 0.8,
                "goal_attainment_rate": 0.8,
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["lencioni-score", "--metrics-json", str(metrics_path)]) == 0

    topo_path = tmp_path / "topo.json"
    topo_path.write_text(
        json.dumps({"comm_edges": [["a", "b"]], "arch_edges": [["a", "b"]]}),
        encoding="utf-8",
    )
    assert cli_main(["lumen-audit", "--topology-json", str(topo_path)]) == 0

    payoff_path = tmp_path / "payoff.json"
    payoff_path.write_text(
        json.dumps({"s1": {"c1": 2.0, "c2": 3.0}, "s2": {"c1": 1.0, "c2": 5.0}}),
        encoding="utf-8",
    )
    assert cli_main(["looking-glass", "--payoff-json", str(payoff_path)]) == 0
    assert cli_main(["check-license"]) == 0


def test_integration_mcp_stdio_session() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "solve_looking_glass",
                "arguments": {
                    "payoff_matrix": {"s1": {"c1": 2.0, "c2": 3.0}, "s2": {"c1": 1.0, "c2": 5.0}}
                },
            },
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout = io.StringIO()
    assert serve_stdio(stdin=stdin, stdout=stdout) == 0

    lines = [json.loads(line) for line in stdout.getvalue().splitlines() if line.strip()]
    assert len(lines) == 4
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert lines[1]["result"] == {}
    assert len(lines[2]["result"]["tools"]) >= 4
    assert lines[3]["result"]["structuredContent"]["best_strategy"] == "s1"
