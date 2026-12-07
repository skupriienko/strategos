"""Fuzz tests for degenerate inputs and MCP 4 MiB frame guard."""

from __future__ import annotations

import json

from strategos_sun_tzu_lencioni import (
    TerrainObjective,
    allocate_force_concentration,
    audit_conway_isomorphism,
)
from strategos_sun_tzu_lencioni.mcp_server import MAX_FRAME_BYTES, handle_request


def test_fuzz_degenerate_objectives_and_graphs() -> None:
    assert allocate_force_concentration([], budget=10.0).allocated_budget == 0.0
    zero_res = allocate_force_concentration([TerrainObjective("x", 1.0, 1.0, 0.0)], 10.0)
    assert zero_res.allocated_budget == 0.0
    assert audit_conway_isomorphism([], []).isomorphic is True


def test_fuzz_mcp_frame_guard_and_bad_json() -> None:
    oversized = "t" * (MAX_FRAME_BYTES + 1)
    err = handle_request(oversized)
    assert err is not None
    assert err["error"]["code"] == -32000

    bad = handle_request("{bad")
    assert bad is not None
    assert bad["error"]["code"] == -32700

    bad_rpc = handle_request(json.dumps({"jsonrpc": "1.0", "id": 1, "method": "ping"}))
    assert bad_rpc is not None
    assert bad_rpc["error"]["code"] == -32600
