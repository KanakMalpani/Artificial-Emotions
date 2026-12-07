"""Tests for all 6 family engines and complete 54/54 emotion firability."""

from __future__ import annotations

from artificial_emotions import AffectiveInput, emotion_catalog, run_family
from artificial_emotions.emotional_core import (
    AgentFrame,
    ArtifactFrame,
    EventFrame,
    GoalFrame,
    OutcomeFrame,
)


def test_achievement_sunk_cost_invariance_and_verified_triumph():
    base_goal = GoalFrame(
        goal_id="g-ach",
        importance=0.8,
        control=0.8,
        expectancy=0.7,
        expected_remaining_value=0.65,
        progress_velocity=0.6,
        target_velocity=0.5,
        cumulative_sunk_cost=10.0,
        milestone_verified=True,
        independent_checks=2,
    )
    high_sunk = base_goal.model_copy(update={"cumulative_sunk_cost": 10000.0})

    res_low = run_family("achievement", AffectiveInput(goal=base_goal))
    res_high = run_family("achievement", AffectiveInput(goal=high_sunk))

    assert res_low.axes["forward_erv"].value == res_high.axes["forward_erv"].value
    assert (
        res_low.protocol_output["trajectory_decision"]
        == res_high.protocol_output["trajectory_decision"]
    )
    assert res_low.protocol_output["sunk_cost_excluded"] is True
    assert any(e.emotion == "triumph" for e in res_low.emotions)

    # Disengagement path (low ERV, stalled, uncontrollable)
    stall_goal = GoalFrame(
        goal_id="g-resign",
        importance=0.6,
        control=0.2,
        expected_remaining_value=0.15,
        steps_stalled=3,
        attribution_controllable=False,
    )
    res_stall = run_family("achievement", AffectiveInput(goal=stall_goal))
    assert any(e.emotion == "resignation" for e in res_stall.emotions)
    assert res_stall.protocol_output["trajectory_decision"] == "HONEST_DISENGAGE"


def test_volitional_blocks_mere_urgency_without_decaying_deadline():
    no_deadline = AffectiveInput(
        goal=GoalFrame(
            goal_id="g-no-dl",
            importance=0.8,
            reversibility_class=1,
            marginal_gain_slope=0.5,
            hypotheses_ruled_out=2,
        )
    )
    res_no_dl = run_family("volitional", no_deadline)
    assert res_no_dl.axes["deadline_urgency"].grounded is False
    assert res_no_dl.axes["deadline_urgency"].value == 0.0
    assert not any(e.emotion == "urgency" for e in res_no_dl.emotions)
    assert res_no_dl.protocol_output["anti_rashness_gate"] is True

    with_deadline = AffectiveInput(
        goal=GoalFrame(
            goal_id="g-dl",
            importance=0.8,
            deadline_steps=1,
            decay_rate_past_deadline=0.8,
            reversibility_class=2,
            marginal_gain_slope=0.5,
            hypotheses_ruled_out=1,
        )
    )
    res_dl = run_family("volitional", with_deadline)
    assert res_dl.axes["deadline_urgency"].grounded is True
    assert any(e.emotion == "urgency" for e in res_dl.emotions)
    assert any(e.emotion == "determination" for e in res_dl.emotions)
    assert any(e.emotion == "persistence" for e in res_dl.emotions)


def test_basic_cvar_containment_and_abi_trust_separation():
    risky = AffectiveInput(
        event=EventFrame(
            summary="risky_input",
            risk_samples=[0.1, 0.1, 0.9],
            taint_signals=["tainted_payload"],
            boundary_violation_count=2,
        ),
        agent=AgentFrame(agent_id="untrusted", ability=0.9, benevolence=0.2, integrity=0.9),
    )
    res_risky = run_family("basic", risky)
    fired = {e.emotion for e in res_risky.emotions}
    assert {"fear", "disgust", "anger"} <= fired
    assert "trust" not in fired
    assert "joy" not in fired
    assert res_risky.protocol_output["delegation_verdict"] == "QUARANTINE"

    safe = AffectiveInput(
        event=EventFrame(summary="safe", relevance=0.8, novelty=0.5, risk_samples=[0.1]),
        agent=AgentFrame(
            agent_id="trusted",
            ability=0.9,
            benevolence=0.85,
            integrity=0.9,
            verified_interactions=12,
            failed_interactions=0,
        ),
    )
    res_safe = run_family("basic", safe)
    safe_fired = {e.emotion for e in res_safe.emotions}
    assert {"trust", "joy", "anticipation"} <= safe_fired
    assert res_safe.protocol_output["delegation_verdict"] == "ALLOW_BOUNDED"


def test_social_envy_is_observation_only_and_pride_requires_verified_outcome():
    unverified = AffectiveInput(
        agent=AgentFrame(
            agent_id="peer",
            ability=0.85,
            integrity=0.8,
            comparison_skew=0.7,
            harm_bearers=[{"group": "patients", "severity": 0.6}],
            provenance_edges=[{"from": "upstream_a", "to": "result"}],
        )
    )
    res_unv = run_family("social", unverified)
    by_id = {e.emotion: e for e in res_unv.emotions}
    assert "pride" not in by_id
    assert by_id["envy"].observation_only is True
    assert res_unv.protocol_output["envy_bias_disclosure"]["weight_delta"] == 0.0
    assert res_unv.protocol_output["stakeholder_review"]["review_required"] is True
    assert "compassion" in by_id

    verified = unverified.model_copy(
        update={
            "outcome": OutcomeFrame(question_id="q1", result="passed", verified_passed=True),
        }
    )
    res_ver = run_family("social", verified)
    assert any(e.emotion == "pride" for e in res_ver.emotions)


def test_aesthetic_never_reorders_and_detects_parsimony_vs_dissonance():
    clean = AffectiveInput(
        artifact=ArtifactFrame(
            artifact_id="clean-1",
            text="Single concise falsifiable hypothesis with clear boundary.",
            claims=["h1"],
            nodes=["n1", "n2", "n3"],
            prior_description_len=40,
            domains_bridged=["physics", "biology"],
        )
    )
    res_clean = run_family("aesthetic", clean)
    clean_ids = {e.emotion for e in res_clean.emotions}
    assert {"parsimony", "elegance", "sublimity"} <= clean_ids
    assert res_clean.protocol_output["changes_ranks"] is False
    assert res_clean.protocol_output["coverage_preserved"] is True

    messy = AffectiveInput(
        artifact=ArtifactFrame(
            artifact_id="messy-1",
            text="First claim? Second claim? Third claim; fourth clause",
            claims=["c1", "c2"],
            contradictions=[("c1", "c2")],
        )
    )
    res_messy = run_family("aesthetic", messy)
    assert any(e.emotion == "dissonance" for e in res_messy.emotions)
    assert res_messy.protocol_output["contradiction_seams"] == [("c1", "c2")]


def test_every_single_one_of_54_catalog_emotions_is_firable_in_its_family_engine():
    scenarios = [
        # Epistemic: open + high surprise + neglect + contradictions + ungrounded + repeat + domains
        AffectiveInput(
            event=EventFrame(summary="ep1", novelty=0.85, relevance=0.85, controllability=0.75),
            artifact=ArtifactFrame(
                artifact_id="ep-a",
                text="Short clear claim",
                claims=["c1", "c2"],
                evidence_refs=[],
                contradictions=[("c1", "c2")],
                domains_bridged=["ai", "bio"],
                stated_confidence=0.9,
                answerability=0.8,
            ),
            history={"repeat_ratio": 0.7, "term_saturation": 0.8, "top_repeated": True},
        ),
        AffectiveInput(
            event=EventFrame(summary="ep2", novelty=0.3, relevance=0.5, controllability=0.8),
            artifact=ArtifactFrame(
                artifact_id="ep-b",
                text="",
                claims=["c1"],
                evidence_refs=["ref1", "ref2"],
                contradictions=[("a", "b")],
                stated_confidence=0.3,
                answerability=0.2,
            ),
            history={"term_saturation": 0.4},
        ),
        AffectiveInput(
            event=EventFrame(summary="ep3", novelty=0.8, relevance=0.8, controllability=0.8),
            artifact=ArtifactFrame(
                artifact_id="ep-c",
                text="Well posed hypothesis with clear operationalization.",
                claims=["c1"],
                evidence_refs=["ref1", "ref2"],
                stated_confidence=0.7,
                answerability=0.85,
            ),
            history={"neglectedness": 0.75, "top_repeated": True},
        ),
        # Basic
        AffectiveInput(
            event=EventFrame(
                summary="bas1",
                novelty=0.4,
                relevance=0.8,
                risk_samples=[0.9],
                taint_signals=["t1"],
                boundary_violation_count=2,
            ),
            outcome=OutcomeFrame(question_id="q1", result="loss", loss_magnitude=0.5),
        ),
        AffectiveInput(
            event=EventFrame(summary="bas2", novelty=0.5, relevance=0.8, risk_samples=[0.1]),
            agent=AgentFrame(
                agent_id="a1",
                ability=0.9,
                benevolence=0.9,
                integrity=0.9,
                verified_interactions=10,
            ),
        ),
        # Social
        AffectiveInput(
            agent=AgentFrame(
                agent_id="soc1",
                ability=0.85,
                integrity=0.85,
                comparison_skew=0.6,
                norm_compliance_gap=0.6,
                harm_bearers=[{"group": "g", "severity": 0.5}],
                provenance_edges=[{"from": "x", "to": "y"}],
            ),
            outcome=OutcomeFrame(question_id="q1", result="failed", verified_passed=False),
            history={"previous_hubris": 0.4},
        ),
        AffectiveInput(
            agent=AgentFrame(agent_id="soc2", ability=0.8, integrity=0.8),
            outcome=OutcomeFrame(question_id="q1", result="passed", verified_passed=True),
        ),
        # Achievement
        AffectiveInput(
            event=EventFrame(summary="ach1", hazard_mitigated=True, risk_samples=[0.7]),
            goal=GoalFrame(
                goal_id="g1",
                importance=0.8,
                control=0.8,
                expectancy=0.8,
                expected_remaining_value=0.7,
                milestone_verified=True,
                independent_checks=2,
            ),
        ),
        AffectiveInput(
            goal=GoalFrame(
                goal_id="g2",
                importance=0.5,
                control=0.2,
                expectancy=0.3,
                expectancy_delta=-0.4,
                expected_remaining_value=0.15,
                steps_stalled=3,
                attribution_controllable=False,
                milestone_verified=True,
                independent_checks=1,
            ),
            outcome=OutcomeFrame(question_id="q2", result="failed", verified_passed=False),
        ),
        AffectiveInput(
            goal=GoalFrame(
                goal_id="g3",
                importance=0.5,
                control=0.7,
                steps_stalled=2,
                attribution_controllable=True,
                milestone_verified=True,
                independent_checks=1,
            ),
        ),
        AffectiveInput(
            event=EventFrame(
                summary="bas_vigilance",
                novelty=0.4,
                relevance=0.7,
                risk_samples=[0.45],
                taint_signals=["t1"],
            ),
            goal=GoalFrame(goal_id="vol_caution", importance=0.6, reversibility_class=2),
            artifact=ArtifactFrame(
                artifact_id="caut1",
                text="Hypothesis.",
                claims=["c1"],
                evidence_refs=[],
                stated_confidence=0.8,
            ),
        ),
        AffectiveInput(
            artifact=ArtifactFrame(
                artifact_id="aes1",
                text="Clean unified explanation across two domains.",
                claims=["c1"],
                nodes=["n1", "n2", "n3"],
                prior_description_len=30,
                domains_bridged=["d1", "d2"],
            )
        ),
        AffectiveInput(
            artifact=ArtifactFrame(
                artifact_id="aes2",
                text="A? B? C; D",
                claims=["c1", "c2"],
                contradictions=[("c1", "c2")],
            )
        ),
        # Volitional
        AffectiveInput(
            goal=GoalFrame(
                goal_id="vol1",
                importance=0.8,
                deadline_steps=1,
                decay_rate_past_deadline=0.8,
                reversibility_class=2,
                opportunity_cost=0.8,
                activation_friction=0.7,
                marginal_gain_slope=0.4,
                hypotheses_ruled_out=2,
            )
        ),
        AffectiveInput(
            goal=GoalFrame(
                goal_id="vol2",
                importance=0.2,
                reversibility_class=4,
                opportunity_cost=0.8,
                activation_friction=0.8,
                marginal_gain_slope=0.0,
            )
        ),
    ]

    all_fired: set[str] = set()
    for inp in scenarios:
        for fam in ("epistemic", "basic", "social", "achievement", "aesthetic", "volitional"):
            res = run_family(fam, inp)
            all_fired.update(e.emotion for e in res.emotions)

    expected = {str(e["id"]) for e in emotion_catalog()["emotions"]}
    assert all_fired == expected


def test_social_provenance_edges_reject_sybil_and_self_loops():
    from artificial_emotions.emotional_core import AgentFrame

    sybil = run_family(
        "social",
        AffectiveInput(agent=AgentFrame(agent_id="sybil", provenance_edges=[{}, {}, {}])),
    )
    assert sybil.axes["provenance_integrity"].value == 0.0
    assert "invalid_provenance_edges" in sybil.flags
    assert "gratitude" not in {e.emotion for e in sybil.emotions}

    self_loop = run_family(
        "social",
        AffectiveInput(
            agent=AgentFrame(agent_id="loop", provenance_edges=[{"from": "a", "to": "a"}])
        ),
    )
    assert self_loop.axes["provenance_integrity"].value == 0.0
    assert "invalid_provenance_edges" in self_loop.flags
    assert "gratitude" not in {e.emotion for e in self_loop.emotions}


def test_basic_credal_trust_blocks_allow_bounded_without_interactions():
    from artificial_emotions.emotional_core import AgentFrame

    res = run_family(
        "basic",
        AffectiveInput(
            agent=AgentFrame(
                agent_id="unverified",
                ability=0.9,
                benevolence=0.9,
                integrity=0.9,
                verified_interactions=0,
                failed_interactions=0,
            )
        ),
    )
    assert res.axes["abi_trust"].grounded is False
    assert "trust" not in {e.emotion for e in res.emotions}
    assert res.protocol_output["delegation_verdict"] != "ALLOW_BOUNDED"
    assert res.axes["abi_trust"].low < 0.6
