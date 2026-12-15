"""Tests for stateless multi-turn dynamics_state pass-through on HTTP & MCP surfaces."""

from __future__ import annotations

from fastapi.testclient import TestClient

from artificial_emotions.agent_tools import dispatch_tool
from artificial_emotions.api import create_app


def test_http_affect_assess_supports_stateless_multiturn_dynamics() -> None:
    client = TestClient(create_app())

    # Single-turn default stays backwards-compatible (dynamics unset).
    stateless = client.post(
        "/v1/affect/assess",
        json={"artifact": {"artifact_id": "a0", "text": "Plain check.", "claims": ["c1"]}},
    )
    assert stateless.status_code == 200
    assert stateless.json()["dynamics"] is None
    assert stateless.json()["transition_alerts"] == []

    # Turn 1 with dynamics enabled on unresolved contradiction.
    t1 = client.post(
        "/v1/affect/assess",
        json={
            "artifact": {
                "artifact_id": "stall-http",
                "text": "Contradiction remains open.",
                "claims": ["c1", "c2"],
                "contradictions": [["c1", "c2"]],
            },
            "enable_dynamics": True,
            "evidence_signature": "sig-http-1",
            "domain": "ai",
        },
    )
    assert t1.status_code == 200
    body1 = t1.json()
    assert body1["dynamics"] is not None
    assert body1["dynamics"]["active"]["confusion"] is True

    # Turn 2 passes prior dynamics back and triggers confusion_stall.
    t2 = client.post(
        "/v1/affect/assess",
        json={
            "artifact": {
                "artifact_id": "stall-http",
                "text": "Contradiction remains open.",
                "claims": ["c1", "c2"],
                "contradictions": [["c1", "c2"]],
            },
            "dynamics_state": body1["dynamics"],
            "evidence_signature": "sig-http-1",
            "domain": "ai",
        },
    )
    assert t2.status_code == 200
    body2 = t2.json()
    assert any(a.get("kind") == "confusion_stall" for a in body2["transition_alerts"])


def test_mcp_assess_emotional_layer_supports_stateless_multiturn_dynamics() -> None:
    stateless = dispatch_tool("assess_emotional_layer", {"text": "Plain check."})
    assert stateless["dynamics"] is None

    t1 = dispatch_tool(
        "assess_emotional_layer",
        {
            "text": "Contradictory evidence persists.",
            "contradictions": [["c1", "c2"]],
            "enable_dynamics": True,
            "evidence_signature": "sig-mcp-1",
            "domain": "ai",
        },
    )
    assert t1["dynamics"] is not None
    assert t1["dynamics"]["active"]["confusion"] is True

    t2 = dispatch_tool(
        "assess_emotional_layer",
        {
            "text": "Contradictory evidence persists.",
            "contradictions": [["c1", "c2"]],
            "dynamics_state": t1["dynamics"],
            "evidence_signature": "sig-mcp-1",
            "domain": "ai",
        },
    )
    assert any(a.get("kind") == "confusion_stall" for a in t2["transition_alerts"])
