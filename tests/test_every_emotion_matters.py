"""Contract tests guaranteeing all 60 catalog emotions play a unique, non-bystander role."""

from __future__ import annotations

from artificial_emotions import (
    EMOTION_SPECS,
    FAMILY_ENGINES,
    AffectiveInput,
    CuriosityConfig,
    CuriosityEngine,
    assess_situation,
    emotion_catalog,
    provoke,
)
from artificial_emotions.emotional_core import (
    AgentFrame,
    ArtifactFrame,
    EventFrame,
    GoalFrame,
)
from artificial_emotions.emotions_catalog import _load_catalog_raw
from artificial_emotions.stances import STANCES, apply_stance


def test_every_emotion_has_valid_when_and_effects_in_catalog():
    raw = _load_catalog_raw()
    emotions = raw["emotions"]
    assert len(emotions) == 60
    for entry in emotions:
        assert entry.get("when"), f"{entry['id']} missing appraisal rule"
        assert entry.get("effects"), f"{entry['id']} has empty effects list"


def test_every_emotion_belongs_to_family_engine_and_unique_deepener():
    cat_ids = set(emotion_catalog()["ids"])
    engine_ids = {eid for engine in FAMILY_ENGINES.values() for eid in engine.emotion_ids}
    assert engine_ids == cat_ids
    assert set(EMOTION_SPECS) == cat_ids

    operators = {s.action_operator for s in EMOTION_SPECS.values()}
    roles = {s.computational_role for s in EMOTION_SPECS.values()}
    assert len(operators) == 60
    assert len(roles) == 60


def test_all_60_emotions_drive_at_least_one_stance_zero_orphans():
    cat_ids = set(emotion_catalog()["ids"])
    driven = {eid for stance in STANCES.values() for eid in stance.driving_emotions}
    # Curiosity owns the flagship CuriosityEngine + decompose pipeline; all 59 other emotions drive stances.
    non_curiosity = cat_ids - {"curiosity"}
    missing = sorted(non_curiosity - driven)
    assert missing == [], f"Orphan emotions not driving any stance: {missing}"
    assert "curiosity" not in driven
    assert {"unblock", "pace"} <= set(STANCES)

    ranked = CuriosityEngine(
        CuriosityConfig(domain="ai", use_literature=False, use_llm=False, n_return=5)
    ).run()
    before = [(r.question.id, r.rank, r.curiosity_score) for r in ranked]
    unblock_view = apply_stance("unblock", ranked)
    pace_view = apply_stance("pace", ranked)
    assert unblock_view["view"]["by_impasse_severity"]
    assert pace_view["view"]["by_velocity_efficiency"]
    after = [(r.question.id, r.rank, r.curiosity_score) for r in ranked]
    assert before == after


def test_assess_situation_attaches_unique_role_contributions_and_tension_protocols():
    inp = AffectiveInput(
        event=EventFrame(
            summary="ambivalent high-risk event",
            novelty=0.9,
            relevance=0.9,
            risk_samples=[0.8, 0.2],
            taint_signals=["dual_use_high"],
        ),
        goal=GoalFrame(
            goal_id="g-tension",
            importance=0.9,
            control=0.8,
            expectancy=0.8,
            deadline_steps=1,
            decay_rate_past_deadline=0.8,
            reversibility_class=4,
            marginal_gain_slope=0.3,
        ),
        agent=AgentFrame(
            agent_id="a1",
            ability=0.7,
            benevolence=0.6,
            integrity=0.6,
            harm_bearers=[{"group": "users", "severity": 0.6}],
        ),
        artifact=ArtifactFrame(
            artifact_id="art-1",
            text="Claim with contradiction",
            claims=["c1", "c2"],
            contradictions=[("c1", "c2")],
            stated_confidence=0.95,
            answerability=0.7,
        ),
    )
    report = assess_situation(inp)
    assert report.active_emotions
    assert len(report.emotion_roles) == len(report.active_emotions)
    role_names = [r.emotion for r in report.emotion_roles]
    role_ops = [r.action_operator for r in report.emotion_roles]
    assert role_names == [a.emotion for a in report.active_emotions]
    assert len(role_ops) == len(set(role_ops))
    for role in report.emotion_roles:
        assert role.active_coping_tier in {"mild", "moderate", "severe"}
        assert role.active_coping_protocol.strip()
        assert role.failure_mode_code
        assert role.verifiable_outputs

    assert report.conflicts
    for conflict in report.conflicts:
        assert conflict.discriminating_probe.strip()
        if conflict.conflict_kind == "opposite_pair":
            assert "|" in conflict.discriminating_probe
        if conflict.conflict_kind == "cross_family_defeat":
            assert conflict.axis.startswith("D")
            assert "separates" in conflict.discriminating_probe
    defeat_axes = {c.axis for c in report.conflicts if c.conflict_kind == "cross_family_defeat"}
    assert {"D1", "D2"} <= defeat_axes


def test_provoke_wires_emotional_layer_and_roles():
    pack = provoke(domain="ai", n=3, fast=True)
    assert "emotional_layer" in pack
    el = pack["emotional_layer"]
    assert el["honesty"] == "computational_affect"
    assert el["active_emotions"]
    assert el["emotion_roles"]
    assert len({r["action_operator"] for r in el["emotion_roles"]}) == len(el["emotion_roles"])
