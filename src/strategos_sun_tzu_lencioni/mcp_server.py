"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for strategos-sun-tzu-lencioni."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from . import __version__
from .engine import (
    allocate_force_concentration,
    audit_conway_isomorphism,
    score_lencioni_health,
    solve_looking_glass,
)
from .models import LencioniMetrics, TerrainObjective

MCP_PROTOCOL_VERSION = "2026-07-28"
MAX_FRAME_BYTES = 4 * 1024 * 1024  # 4 MiB guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "allocate_force_concentration",
        "description": "Allocate force budget to bottleneck terrain objectives.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "objectives": {"type": "array", "items": {"type": "object"}},
                "budget": {"type": "number"},
            },
            "required": ["objectives", "budget"],
        },
    },
    {
        "name": "score_lencioni_health",
        "description": "Score team health across Lencioni's 5 Dysfunctions pillars.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "review_comment_constructiveness": {"type": "number"},
                "healthy_debate_ratio": {"type": "number"},
                "decision_followthrough_rate": {"type": "number"},
                "blocker_ownership_rate": {"type": "number"},
                "goal_attainment_rate": {"type": "number"},
            },
            "required": [
                "review_comment_constructiveness",
                "healthy_debate_ratio",
                "decision_followthrough_rate",
                "blocker_ownership_rate",
                "goal_attainment_rate",
            ],
        },
    },
    {
        "name": "audit_conway_isomorphism",
        "description": "Audit Conway's-Law communication-to-architecture isomorphism.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "comm_edges": {"type": "array", "items": {"type": "array"}},
                "arch_edges": {"type": "array", "items": {"type": "array"}},
                "min_alignment": {"type": "number"},
            },
            "required": ["comm_edges", "arch_edges"],
        },
    },
    {
        "name": "solve_looking_glass",
        "description": "Solve asymmetric counter-positioning minimax payoff.",
        "inputSchema": {
            "type": "object",
            "properties": {"payoff_matrix": {"type": "object"}},
            "required": ["payoff_matrix"],
        },
    },
]


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "allocate_force_concentration":
        raw_objs = args.get("objectives")
        if not isinstance(raw_objs, list):
            raise ValueError("'objectives' must be a list")
        objs = [
            TerrainObjective(
                name=str(x["name"]),
                impact=float(x["impact"]),
                bottleneck_factor=float(x["bottleneck_factor"]),
                resistance=float(x["resistance"]),
                min_viable_force=float(x.get("min_viable_force", 1.0)),
            )
            for x in raw_objs
        ]
        return allocate_force_concentration(objs, budget=float(args["budget"])).to_dict()

    if name == "score_lencioni_health":
        m = LencioniMetrics(
            review_comment_constructiveness=float(args["review_comment_constructiveness"]),
            healthy_debate_ratio=float(args["healthy_debate_ratio"]),
            decision_followthrough_rate=float(args["decision_followthrough_rate"]),
            blocker_ownership_rate=float(args["blocker_ownership_rate"]),
            goal_attainment_rate=float(args["goal_attainment_rate"]),
        )
        return score_lencioni_health(m).to_dict()

    if name == "audit_conway_isomorphism":
        comm = [(str(e[0]), str(e[1])) for e in args["comm_edges"]]
        arch = [(str(e[0]), str(e[1])) for e in args["arch_edges"]]
        return audit_conway_isomorphism(
            comm, arch, min_alignment=float(args.get("min_alignment", 0.70))
        ).to_dict()

    if name == "solve_looking_glass":
        matrix = args.get("payoff_matrix")
        if not isinstance(matrix, dict):
            raise ValueError("'payoff_matrix' must be an object")
        return solve_looking_glass(matrix).to_dict()

    raise KeyError(f"Unknown tool: {name}")


def handle_request(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line."""
    if len(raw_line.encode("utf-8")) > MAX_FRAME_BYTES:
        return _jsonrpc_error(None, -32000, "Frame exceeds 4 MiB limit")

    try:
        msg = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = msg.get("id")
    method = msg.get("method")
    params = msg.get("params") or {}

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {
                    "name": "strategos-sun-tzu-lencioni-mcp",
                    "version": __version__,
                },
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict) or "name" not in params:
            return _jsonrpc_error(req_id, -32602, "Missing tool name")
        tool_name = str(params["name"])
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Tool arguments must be an object")
        try:
            payload = _call_tool(tool_name, arguments)
        except KeyError as exc:
            return _jsonrpc_error(req_id, -32601, str(exc))
        except (ValueError, TypeError) as exc:
            return _jsonrpc_error(req_id, -32602, f"Invalid arguments: {exc}")
        return _jsonrpc_result(
            req_id,
            {
                "content": [{"type": "text", "text": json.dumps(payload)}],
                "structuredContent": payload,
                "isError": False,
            },
        )

    if req_id is None:
        return None
    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout) -> int:
    """Run MCP 2026-07-28 stdio loop until EOF."""
    while True:
        line = stdin.readline(MAX_FRAME_BYTES + 2)
        if not line:
            break
        stripped = line.rstrip("\r\n")
        if not stripped:
            continue
        response = handle_request(stripped)
        if response is not None:
            stdout.write(json.dumps(response) + "\n")
            stdout.flush()
    return 0


def main() -> int:
    """Entrypoint for strategos-sun-tzu-lencioni-mcp."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
