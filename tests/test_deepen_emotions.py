"""Comprehensive tests for multi-depth per-emotion deepening across all 60 catalog emotions."""

from __future__ import annotations

import json

import pytest
from fastapi.testclient import TestClient

from artificial_emotions import (
    EMOTION_SPECS,
    MAX_DEPTH,
    AffectiveInput,
    deepen_emotion,
    deepen_family,
    emotion_catalog,
    list_deepened_emotions,
)
from artificial_emotions.agent_tools import dispatch_tool
from artificial_emotions.api import app
from artificial_emotions.cli import main
from artificial_emotions.emotional_core import (
    AgentFrame,
    ArtifactFrame,
    EventFrame,
    OutcomeFrame,
)
from artificial_emotions.errors import CuriosityError

EXPECTED_BRANCHES = [
    "trigger_audit",
    "evidence_check",
    "action_step",
    "counter_hypothesis",
    "boundary_condition",
]


def test_emotion_specs_match_all_60_catalog_emotions():
    catalog_ids = set(emotion_catalog()["ids"])
    assert len(catalog_ids) == 60
    assert set(EMOTION_SPECS) == catalog_ids
    assert MAX_DEPTH == 3
    listing = list_deepened_emotions()
    assert listing["count"] == 60
    assert all(row["depth_max"] == 3 for row in listing["emotions"])
    assert all(row["coping_tiers"] == 3 for row in listing["emotions"])
    assert all(row["verifiable_outputs_count"] >= 3 for row in listing["emotions"])


def test_global_uniqueness_across_all_60_emotions():
    specs = list(EMOTION_SPECS.values())
    core_questions = [s.core_question for s in specs]
    operators = [s.action_operator for s in specs]
    roles = [s.computational_role for s in specs]
    tensions = [s.opposite_tension_protocol for s in specs]
    assert len(core_questions) == len(set(core_questions)) == 60
    assert len(operators) == len(set(operators)) == 60
    assert len(roles) == len(set(roles)) == 60
    assert len(tensions) == len(set(tensions)) == 60

    all_child_questions: list[str] = []
    for s in specs:
        assert len(s.depth2_children) == 6, f"{s.emotion} expected 6 depth2_children"
        assert len(s.depth3_children) == 4, f"{s.emotion} expected 4 depth3_children"
        all_child_questions.extend(c.question for c in s.depth2_children)
        all_child_questions.extend(c.question for c in s.depth3_children)
    assert len(all_child_questions) == 600
    assert len(set(all_child_questions)) == 600


@pytest.mark.parametrize("emotion_id", sorted(EMOTION_SPECS))
def test_every_emotion_deepens_across_all_three_depths_and_guards(emotion_id: str):
    r1 = deepen_emotion(emotion_id, target="sample investigation target", depth=1)
    assert r1.emotion == emotion_id
    assert r1.target == "sample investigation target"
    assert r1.depth == 1
    assert r1.probe_count == 5
    assert len(r1.probes) == 5
    assert [p.branch for p in r1.probes] == EXPECTED_BRANCHES
    assert all(
        p.id and p.question.strip() and p.why.strip() and p.expected_evidence.strip()
        for p in r1.probes
    )
    assert all(p.depth_level == 1 and not p.children for p in r1.probes)

    r2 = deepen_emotion(emotion_id, target="sample investigation target", depth=2)
    assert r2.depth == 2
    assert r2.probe_count == 11
    by_b2 = {p.branch: p for p in r2.probes}
    assert len(by_b2["trigger_audit"].children) == 2
    assert len(by_b2["evidence_check"].children) == 2
    assert len(by_b2["action_step"].children) == 2
    assert not by_b2["counter_hypothesis"].children
    assert not by_b2["boundary_condition"].children

    r3 = deepen_emotion(emotion_id, target="sample investigation target", depth=3)
    assert r3.depth == 3
    assert r3.probe_count == 15
    by_b3 = {p.branch: p for p in r3.probes}
    assert len(by_b3["counter_hypothesis"].children) == 2
    assert len(by_b3["boundary_condition"].children) == 2
    for p in r3.probes:
        for child in p.children:
            assert child.id and child.question.strip() and child.why.strip()
            assert child.expected_evidence.strip()

    assert r3.theoretical_anchor.strip()
    assert r3.computational_role.strip()
    assert len(r3.preconditions) >= 3
    assert len(r3.diagnostic_signals) >= 3
    assert len(r3.coping_ladder) == 3
    assert [c.tier for c in r3.coping_ladder] == ["mild", "moderate", "severe"]
    assert len(r3.verifiable_outputs) >= 3
    assert r3.opposite_tension_protocol.strip()
    assert r3.first_step.strip()
    assert r3.discriminating_step.branch in EXPECTED_BRANCHES
    assert len(r3.falsifiers) >= 3
    assert len(r3.stop_rules) >= 3
    assert r3.failure_mode_guard.code
    assert len(r3.failure_mode_guard.red_flag_indicators) >= 2
    assert r3.changes_ranks is False
    assert r3.assertion_free is True
    assert r3.anti_anthropomorphism_clean is True
    assert r3.safety_monotonic is True
    assert r3.honesty == "computational_affect"

    # Deterministic re-run
    assert r3.model_dump(mode="json") == deepen_emotion(
        emotion_id, target="sample investigation target", depth=3
    ).model_dump(mode="json")


def test_threshold_extraction_flipping_and_brace_safety():
    res = deepen_emotion(
        "curiosity",
        target="config {a: 1} with drift >= 5%",
        operationalization="recall >= 95% and latency <= 50",
        depth=2,
    )
    assert res.target == "config {a: 1} with drift >= 5%"
    assert res.probe_count == 11
    criteria = [sf.criterion for sf in res.structured_falsifiers]
    refutations = [sf.refuted_if for sf in res.structured_falsifiers]
    assert any("recall >= 95%" in c for c in criteria)
    assert any("recall < 95%" in r for r in refutations)
    assert any("latency <= 50" in c for c in criteria)
    assert any("latency > 50" in r for r in refutations)
    assert any("drift >= 5%" in c for c in criteria)
    assert "recall" in res.key_terms
    assert "latency" in res.key_terms


def test_dynamic_discriminating_step_and_live_coping_tiers():
    # High risk forces boundary_condition first
    high_risk_inp = AffectiveInput(
        event=EventFrame(summary="risky", risk_samples=[0.85, 0.9]),
        artifact=ArtifactFrame(artifact_id="a1", text="claim", operationalization="recall >= 90%"),
    )
    r_risk = deepen_emotion(
        "joy",
        target="risky action",
        operationalization="recall >= 90% across held-out suite with reproducible seeds",
        affective_input=high_risk_inp,
    )
    assert r_risk.discriminating_step.branch == "boundary_condition"
    assert r_risk.discriminating_step.expected_cost_band == "low"

    # Co-active opposite pole (joy + sadness) forces counter_hypothesis first
    opp_inp = AffectiveInput(
        event=EventFrame(
            summary="mixed_upside_and_loss", novelty=0.85, relevance=0.9, risk_samples=[0.1]
        ),
        outcome=OutcomeFrame(question_id="q1", result="partial_loss", loss_magnitude=0.65),
        artifact=ArtifactFrame(
            artifact_id="a2",
            text="test claim",
            operationalization="verify >= 3 checks cleanly on held-out cohort",
        ),
    )
    r_opp = deepen_emotion(
        "joy",
        target="mixed upside and loss",
        operationalization="verify >= 3 checks cleanly on held-out cohort",
        affective_input=opp_inp,
    )
    assert r_opp.discriminating_step.branch == "counter_hypothesis"

    # Live severe guilt activates severe coping tier
    guilt_inp = AffectiveInput(
        event=EventFrame(summary="harm", risk_samples=[0.4]),
        agent=AgentFrame(
            agent_id="a1",
            harm_bearers=[{"group": "users", "severity": 0.9}],
            norm_compliance_gap=0.8,
        ),
        outcome=OutcomeFrame(question_id="q1", result="failed", verified_passed=False),
    )
    r_guilt = deepen_emotion("guilt", target="harmful output", affective_input=guilt_inp)
    assert r_guilt.activated_in_context is True
    assert r_guilt.active_coping_tier in {"moderate", "severe"}
    assert any(c.active for c in r_guilt.coping_ladder)


def test_deepen_family_and_invalid_inputs():
    for fam in ("epistemic", "basic", "social", "achievement", "aesthetic", "volitional"):
        items = deepen_family(fam, target=f"{fam}-target", depth=2)
        assert items
        assert all(r.family == fam and r.probe_count == 11 for r in items)

    with pytest.raises(CuriosityError):
        deepen_emotion("not_a_real_emotion")
    with pytest.raises(CuriosityError):
        deepen_family("not_a_real_family")


def test_cli_families_assess_and_deepen_json(capsys):
    assert main(["families", "--json"]) == 0
    fam_out = json.loads(capsys.readouterr().out)
    assert fam_out["count"] == 6
    assert fam_out["total_emotions"] == 60

    assert (
        main(["assess", "--text", "A claim.", "--risk", "0.75", "--confidence", "0.9", "--json"])
        == 0
    )
    assess_out = json.loads(capsys.readouterr().out)
    assert assess_out["honesty"] == "computational_affect"
    assert assess_out["active_emotions"]
    assert assess_out["emotion_roles"]

    assert main(["deepen", "list", "--family", "volitional", "--json"]) == 0
    list_out = json.loads(capsys.readouterr().out)
    assert list_out["count"] == 7

    assert (
        main(
            [
                "deepen",
                "guilt",
                "ungrounded high-risk claim",
                "--depth",
                "3",
                "--ops",
                "error_rate <= 2%",
                "--json",
            ]
        )
        == 0
    )
    deep_out = json.loads(capsys.readouterr().out)
    assert deep_out["emotion"] == "guilt"
    assert deep_out["depth"] == 3
    assert deep_out["probe_count"] == 15
    assert any("error_rate > 2%" in sf["refuted_if"] for sf in deep_out["structured_falsifiers"])


def test_http_families_assess_and_deepen_endpoints():
    client = TestClient(app)
    r_fam = client.get("/v1/families")
    assert r_fam.status_code == 200
    assert r_fam.json()["total_emotions"] == 60

    r_single = client.post(
        "/v1/families/volitional/assess",
        json={
            "goal": {
                "goal_id": "g1",
                "importance": 0.8,
                "deadline_steps": 1,
                "decay_rate_past_deadline": 0.9,
                "marginal_gain_slope": 0.4,
            }
        },
    )
    assert r_single.status_code == 200
    assert r_single.json()["family"] == "volitional"

    r_all = client.post(
        "/v1/affect/assess",
        json={
            "artifact": {"artifact_id": "a1", "text": "Coherent single claim.", "claims": ["c1"]}
        },
    )
    assert r_all.status_code == 200
    assert "aesthetic" in r_all.json()["assessments"]
    assert r_all.json()["emotion_roles"]

    r_list = client.get("/v1/affect/deepen?family=aesthetic")
    assert r_list.status_code == 200
    assert r_list.json()["count"] == 5

    r_deep = client.post(
        "/v1/affect/deepen/caution",
        json={
            "target": "unverified deployment",
            "operationalization": "rollback_time <= 30",
            "depth": 3,
        },
    )
    assert r_deep.status_code == 200
    body = r_deep.json()
    assert body["emotion"] == "caution"
    assert body["depth"] == 3
    assert body["probe_count"] == 15
    assert any("rollback_time > 30" in sf["refuted_if"] for sf in body["structured_falsifiers"])


def test_mcp_dispatch_for_families_assess_and_deepen():
    fam = dispatch_tool("list_emotion_families")
    assert fam["total_emotions"] == 60

    assessed = dispatch_tool(
        "assess_emotional_layer",
        {
            "text": "Bold claim without refs",
            "stated_confidence": 0.95,
            "risk": 0.65,
        },
    )
    assert assessed["honesty"] == "computational_affect"
    assert assessed["active_emotions"]
    assert assessed["emotion_roles"]

    deep = dispatch_tool(
        "deepen_emotion",
        {
            "emotion": "vigilance",
            "target": "thin heuristic risk",
            "operationalization": "coverage >= 80%",
            "depth": 3,
        },
    )
    assert deep["emotion"] == "vigilance"
    assert deep["depth"] == 3
    assert deep["probe_count"] == 15
    assert deep["failure_mode_guard"]["code"] == "F-BAS-9"
    assert any("coverage < 80%" in sf["refuted_if"] for sf in deep["structured_falsifiers"])
