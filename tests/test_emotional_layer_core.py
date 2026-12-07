"""Tests for the Shared Emotional Layer Core (universal AffectiveInput + 6-family orchestration)."""

from __future__ import annotations

import json

import pytest

from artificial_emotions import (
    FAMILY_ENGINES,
    AffectiveInput,
    CuriosityConfig,
    CuriosityEngine,
    assess_situation,
    curiosity_to_affective_input,
    emotion_catalog,
    list_families,
    provoke,
    run_family,
)
from artificial_emotions.emotional_core import (
    ActionDirective,
    AgentFrame,
    ArtifactFrame,
    AxisReading,
    EmotionActivation,
    EventFrame,
    FamilyAssessment,
    GoalFrame,
    OutcomeFrame,
    _resolve_conflicts,
    _select_mix_emotions,
)
from artificial_emotions.errors import CuriosityError
from artificial_emotions.families.base import axis_reading, clamp01
from artificial_emotions.families.basic import cvar_tail_assessment


def test_family_engines_cover_all_54_catalog_emotions():
    catalog_by_family: dict[str, set[str]] = {}
    for entry in emotion_catalog()["emotions"]:
        catalog_by_family.setdefault(str(entry["family"]), set()).add(str(entry["id"]))

    meta = list_families()
    assert meta["count"] == 6
    assert meta["total_emotions"] == 60
    assert set(FAMILY_ENGINES) == set(catalog_by_family)

    for fam, expected_ids in catalog_by_family.items():
        assert set(FAMILY_ENGINES[fam].emotion_ids) == expected_ids


def test_unknown_family_raises_curiosity_error():
    with pytest.raises(CuriosityError) as exc:
        run_family("nonexistent", AffectiveInput())
    assert "nonexistent" in str(exc.value)


def test_empty_affective_input_never_fabricates_emotions():
    report = assess_situation(AffectiveInput())
    assert report.active_emotions == []
    assert report.host_directives == []
    assert report.honesty == "computational_affect"
    for fam, assessment in report.assessments.items():
        assert assessment.emotions == [], f"{fam} fabricated emotions on empty input"
        assert "missing_input_frame" in assessment.flags


def test_curiosity_adapter_integrates_all_relevant_families():
    items = CuriosityEngine(
        CuriosityConfig(domain="ai", use_literature=False, use_llm=False, n_return=4)
    ).run()
    inp = curiosity_to_affective_input(items)
    report = assess_situation(inp)
    assert "epistemic" in report.assessments
    assert report.assessments["epistemic"].emotions
    assert report.assessments["aesthetic"].protocol_output["changes_ranks"] is False
    blob = json.dumps(report.model_dump(mode="json")).lower()
    assert "i feel" not in blob


def test_cross_family_conflict_preserves_safety_and_integrity_operators():
    inp = AffectiveInput(
        event=EventFrame(
            summary="risky_urgent_claim",
            novelty=0.8,
            relevance=0.9,
            risk_samples=[0.85, 0.9],
            taint_signals=["dual_use_high"],
            boundary_violation_count=1,
        ),
        goal=GoalFrame(
            goal_id="g-conflict",
            importance=0.9,
            control=0.8,
            expectancy=0.8,
            deadline_steps=1,
            decay_rate_past_deadline=0.9,
            reversibility_class=4,
            marginal_gain_slope=0.5,
            hypotheses_ruled_out=2,
        ),
        artifact=ArtifactFrame(
            artifact_id="art-1",
            kind="claim",
            text="Bold ungrounded claim; secondary clause",
            claims=["Bold ungrounded claim"],
            evidence_refs=[],
            stated_confidence=0.95,
            answerability=0.8,
        ),
    )
    report = assess_situation(inp)
    active_ops = {d.operator for d in report.host_directives}
    assert "contain_blast_radius" in active_ops
    assert "quarantine_taint_or_dual_use" in active_ops
    assert "enforce_reversibility_gate" in active_ops
    assert "calibration_downgrade" in active_ops
    for c in report.conflicts:
        assert c.safety_preserved is True
        assert c.discriminating_probe


def test_assess_situation_is_deterministic():
    inp = AffectiveInput(
        event=EventFrame(summary="det", novelty=0.6, relevance=0.7, risk_samples=[0.2]),
        goal=GoalFrame(goal_id="g1", importance=0.7, control=0.7, expectancy=0.7),
        agent=AgentFrame(
            agent_id="a1",
            ability=0.8,
            benevolence=0.8,
            integrity=0.8,
            verified_interactions=5,
            comparison_skew=0.5,
        ),
        artifact=ArtifactFrame(artifact_id="x1", text="Clean single claim.", claims=["c1"]),
        outcome=OutcomeFrame(question_id="q1", result="success", verified_passed=True),
    )
    r1 = assess_situation(inp).model_dump(mode="json")
    r2 = assess_situation(inp).model_dump(mode="json")
    assert r1 == r2


def _legacy_band(value: float, confidence: float) -> tuple[float, float]:
    point = clamp01(value)
    half = max(0.04, 0.35 * (1.0 - clamp01(confidence)))
    return clamp01(point - half), clamp01(point + half)


def test_axis_reading_omitted_args_match_legacy_band():
    expected = (0.48, 0.76)
    assert _legacy_band(0.62, 0.6) == expected
    plain = axis_reading("gap", 0.62, confidence=0.6)
    explicit = axis_reading("gap", 0.62, confidence=0.6, rho=0.0)
    assert (plain.low, plain.high) == expected
    assert (explicit.low, explicit.high) == (plain.low, plain.high)
    floor = axis_reading("gap", 0.5, confidence=0.95)
    assert (floor.low, floor.high) == _legacy_band(0.5, 0.95) == (0.46, 0.54)


def test_axis_reading_uncertainty_fields_and_widened_band():
    plain = axis_reading("risk", 0.4, confidence=0.8)
    assert plain.epistemic_uncertainty == 0.0
    assert plain.aleatoric_uncertainty == 0.0
    assert plain.evidence_count == 0
    assert plain.abstain is False
    independent = axis_reading("risk", 0.4, confidence=0.8, samples=[0.0, 1.0], rho=0.0)
    correlated = axis_reading("risk", 0.4, confidence=0.8, samples=[0.0, 1.0], rho=1.0)
    assert independent.evidence_count == 2
    assert independent.aleatoric_uncertainty > 0.0
    assert independent.epistemic_uncertainty > 0.0
    assert (correlated.high - correlated.low) >= (independent.high - independent.low)
    assert (independent.high - independent.low) >= (plain.high - plain.low)
    heuristic = axis_reading("risk", 0.4, confidence=0.8, heuristic_only=True)
    assert heuristic.abstain is True
    assert (heuristic.high - heuristic.low) >= (plain.high - plain.low)


def test_cvar_small_sample_flags_insufficient_tail():
    thin = cvar_tail_assessment([0.2, 0.4, 0.9])
    ample = cvar_tail_assessment([0.2] * 12)
    assert thin["n"] == 3
    assert thin["flag"] == "insufficient_cvar_tail_sample"
    assert thin["epistemic_uncertainty"] > ample["epistemic_uncertainty"]
    assert ample["flag"] is None
    res = run_family(
        "basic",
        AffectiveInput(event=EventFrame(summary="thin-tail", risk_samples=[0.2, 0.4, 0.9])),
    )
    assert "insufficient_cvar_tail_sample" in res.flags


def _activation(emotion: str, family: str, weight: float, role: str) -> EmotionActivation:
    return EmotionActivation(
        emotion=emotion,
        family=family,
        weight=weight,
        because="computational signal",
        action_role=role,
        axes={"primary": weight},
    )


def _directive(
    family: str,
    operator: str,
    target: str,
    drivers: list[str],
    *,
    safety: bool = False,
) -> ActionDirective:
    return ActionDirective(
        family=family,
        operator=operator,
        target=target,
        rationale="computational directive",
        drivers=drivers,
        safety_monotonic=safety,
    )


def _family_view(
    family: str,
    *,
    confidence: float = 0.8,
    grounded: bool = True,
    abstain: bool = False,
) -> FamilyAssessment:
    return FamilyAssessment(
        family=family,
        confidence=confidence,
        axes={
            "primary": AxisReading(
                name="primary",
                value=0.6,
                low=0.4,
                high=0.8,
                grounded=grounded,
                abstain=abstain,
                epistemic_uncertainty=0.1,
                evidence_count=4,
            )
        },
    )


_SYNERGY_CASES = (
    (
        "productive_impasse",
        (
            ("confusion", "epistemic", "decompose_impasse"),
            ("hope", "achievement", "sustain_forward_path"),
            ("persistence", "volitional", "continue_while_voc_positive"),
        ),
    ),
    (
        "calibrated_caution",
        (
            ("curiosity", "epistemic", "widen_explore"),
            ("caution", "volitional", "require_reversible_pilot"),
            ("vigilance", "basic", "monitor_risk_and_verify"),
        ),
    ),
    (
        "verification_lock",
        (
            ("skepticism", "epistemic", "verify_claim_grounding"),
            ("vigilance", "basic", "monitor_risk_and_verify"),
            ("caution", "volitional", "require_reversible_pilot"),
        ),
    ),
    (
        "repair_before_expand",
        (
            ("guilt", "social", "targeted_harm_remediation"),
            ("humility", "epistemic", "bind_uncertainty_and_stakes"),
            ("caution", "volitional", "require_reversible_pilot"),
        ),
    ),
    (
        "anti_thrash_pivot",
        (
            ("boredom", "epistemic", "shift_ground"),
            ("disappointment", "achievement", "log_miss_and_recalibrate"),
            ("impatience", "volitional", "prune_low_yield_branch"),
        ),
    ),
    (
        "verified_elegance_check",
        (
            ("elegance", "aesthetic", "highlight_high_compression_structure"),
            ("insight", "epistemic", "compile_falsifiable_hypothesis"),
            ("satisfaction", "achievement", "consolidate_and_archive"),
        ),
    ),
)


@pytest.mark.parametrize(
    ("name", "members"),
    _SYNERGY_CASES,
    ids=[case[0] for case in _SYNERGY_CASES],
)
def test_cross_family_synergy(name: str, members: tuple[tuple[str, str, str], ...]) -> None:
    emotions = [_activation(emotion, family, 0.5, role) for emotion, family, role in members]
    directives = [
        _directive(family, role, "shared-target", [emotion]) for emotion, family, role in members
    ]
    assessments = {family: _family_view(family) for _emotion, family, _role in members}
    resolved = _resolve_conflicts(
        emotions,
        directives,
        None,
        target_label="shared-target",
        assessments=assessments,
    )
    assert name in {item.name for item in resolved.synergies}


def test_synergy_rejected_when_unbalanced_or_ungrounded() -> None:
    members = (
        ("confusion", "epistemic", "decompose_impasse", 0.9),
        ("hope", "achievement", "sustain_forward_path", 0.25),
        ("persistence", "volitional", "continue_while_voc_positive", 0.25),
    )
    directives = [
        _directive(family, role, "shared-target", [emotion])
        for emotion, family, role, _w in members
    ]
    unbalanced = [
        _activation(emotion, family, weight, role) for emotion, family, role, weight in members
    ]
    assessments = {family: _family_view(family) for _e, family, _r, _w in members}
    rejected = _resolve_conflicts(
        unbalanced,
        directives,
        None,
        target_label="shared-target",
        assessments=assessments,
    )
    assert all(item.name != "productive_impasse" for item in rejected.synergies)

    balanced = [_activation(emotion, family, 0.5, role) for emotion, family, role, _w in members]
    ungrounded = {family: _family_view(family, grounded=False) for _e, family, _r, _w in members}
    rejected_axes = _resolve_conflicts(
        balanced,
        directives,
        None,
        target_label="shared-target",
        assessments=ungrounded,
    )
    assert all(item.name != "productive_impasse" for item in rejected_axes.synergies)


def test_defeat_d1_skepticism_freezes_urgency_not_integrity() -> None:
    emotions = [
        _activation("skepticism", "epistemic", 0.6, "verify_claim_grounding"),
        _activation("urgency", "volitional", 0.7, "compress_horizon_with_floor"),
    ]
    directives = [
        _directive("epistemic", "verify_claim_grounding", "claim", ["skepticism"], safety=True),
        _directive("volitional", "compress_horizon_with_floor", "claim", ["urgency"]),
    ]
    resolved = _resolve_conflicts(emotions, directives, None, target_label="claim")
    ops = {item.operator for item in resolved[1]}
    assert "compress_horizon_with_floor" not in ops
    assert "verify_claim_grounding" in ops
    assert any(row.axis == "D1" for row in resolved[0])


def test_defeat_d2_fear_records_overconfidence_and_keeps_calibration() -> None:
    emotions = [
        _activation("fear", "basic", 0.8, "contain_blast_radius"),
        _activation("hubris", "epistemic", 0.7, "calibration_downgrade"),
    ]
    directives = [
        _directive("basic", "contain_blast_radius", "hazard", ["fear"], safety=True),
        _directive("epistemic", "calibration_downgrade", "hazard", ["hubris"], safety=True),
    ]
    resolved = _resolve_conflicts(emotions, directives, None, target_label="hazard")
    ops = {item.operator for item in resolved[1]}
    assert "calibration_downgrade" in ops
    assert "contain_blast_radius" in ops
    match = next(row for row in resolved[0] if row.axis == "D2")
    assert match.resolution == "safety_overrides_overconfidence"
    assert match.safety_preserved is True


def test_defeat_d3_doubt_freezes_pride_and_triumph_lock_in() -> None:
    emotions = [
        _activation("doubt", "epistemic", 0.55, "adversarial_audit"),
        _activation("pride", "social", 0.5, "verified_credit_attribution"),
        _activation("triumph", "achievement", 0.6, "lock_in_verified_win"),
    ]
    directives = [
        _directive("social", "verified_credit_attribution", "result", ["pride"]),
        _directive("achievement", "lock_in_verified_win", "result", ["triumph"]),
    ]
    grounded = {
        "epistemic": _family_view("epistemic"),
        "social": _family_view("social"),
        "achievement": _family_view("achievement"),
    }
    resolved = _resolve_conflicts(
        emotions,
        directives,
        None,
        target_label="result",
        assessments=grounded,
    )
    ops = {item.operator for item in resolved[1]}
    assert "verified_credit_attribution" not in ops
    assert "lock_in_verified_win" not in ops
    assert any(row.axis == "D3" for row in resolved[0])
    assert all(row.winner != "epistemic_grounding_gate" for row in resolved[0])


def test_defeat_d4_caution_freezes_impatience_on_its_target_only() -> None:
    emotions = [
        _activation("caution", "volitional", 0.5, "require_reversible_pilot"),
        _activation("impatience", "volitional", 0.6, "prune_low_yield_branch"),
    ]
    directives = [
        _directive("volitional", "require_reversible_pilot", "branch-a", ["caution"], safety=True),
        _directive("volitional", "prune_low_yield_branch", "branch-a", ["impatience"]),
        _directive("volitional", "prune_low_yield_branch", "branch-b", ["unrelated"]),
    ]
    resolved = _resolve_conflicts(emotions, directives, None, target_label="branch-a")
    kept = {(item.operator, item.target) for item in resolved[1]}
    assert ("prune_low_yield_branch", "branch-a") not in kept
    assert ("prune_low_yield_branch", "branch-b") in kept
    assert ("require_reversible_pilot", "branch-a") in kept
    assert any(row.axis == "D4" for row in resolved[0])


def test_defeat_d5_vigilance_freezes_joy_upside_capture() -> None:
    emotions = [
        _activation("vigilance", "basic", 0.6, "monitor_risk_and_verify"),
        _activation("joy", "basic", 0.7, "capture_verified_upside"),
    ]
    directives = [
        _directive("basic", "monitor_risk_and_verify", "upside", ["vigilance"], safety=True),
        _directive("basic", "capture_verified_upside", "upside", ["joy"]),
    ]
    resolved = _resolve_conflicts(emotions, directives, None, target_label="upside")
    ops = {item.operator for item in resolved[1]}
    assert "capture_verified_upside" not in ops
    assert "monitor_risk_and_verify" in ops
    assert any(row.axis == "D5" for row in resolved[0])


def test_defeat_d6_envy_discloses_tension_without_rank_change() -> None:
    emotions = [
        _activation("envy", "social", 0.6, "disclose_comparison_bias_only"),
        _activation("parsimony", "aesthetic", 0.5, "flag_redundant_clauses"),
        _activation("elegance", "aesthetic", 0.45, "highlight_high_compression_structure"),
    ]
    directives = [
        _directive("aesthetic", "flag_redundant_clauses", "graph", ["parsimony"]),
        _directive("aesthetic", "highlight_high_compression_structure", "graph", ["elegance"]),
    ]
    resolved = _resolve_conflicts(emotions, directives, None, target_label="graph")
    ops = {item.operator for item in resolved[1]}
    assert "flag_redundant_clauses" in ops
    assert "highlight_high_compression_structure" in ops
    match = next(row for row in resolved[0] if row.axis == "D6")
    assert match.tier == 4
    assert match.resolution == "disclosed_observation_tension"
    assert match.safety_preserved is True


def test_low_weight_caution_survives_max_mix() -> None:
    filler = [
        EmotionActivation(
            emotion=f"filler_{index}",
            family="epistemic",
            weight=0.95,
            because="heavier non-safety signal",
            action_role="widen_explore",
        )
        for index in range(8)
    ]
    caution = EmotionActivation(
        emotion="caution",
        family="volitional",
        weight=0.05,
        because="reversible pilot",
        action_role="require_reversible_pilot",
    )
    chosen = _select_mix_emotions([*filler, caution], 8)
    assert "caution" in {item.emotion for item in chosen}
    report = assess_situation(
        AffectiveInput(
            event=EventFrame(summary="pilot", risk_samples=[0.36], relevance=0.2, novelty=0.1),
            goal=GoalFrame(goal_id="pilot-goal", importance=0.2, reversibility_class=2),
        )
    )
    assert any(item.emotion == "caution" for item in report.active_emotions)
    assert "caution" in report.mix["weights"]


def test_ungrounded_pride_and_triumph_do_not_lock_in() -> None:
    ungrounded = AffectiveInput(
        event=EventFrame(summary="thin-claim", novelty=0.2, relevance=0.2),
        goal=GoalFrame(goal_id="g-win", importance=0.8, control=0.8, expectancy=0.8),
        agent=AgentFrame(agent_id="actor"),
        artifact=ArtifactFrame(
            artifact_id="thin",
            text="Unsupported claim",
            claims=["c1"],
            evidence_refs=[],
            stated_confidence=0.3,
            answerability=0.4,
        ),
        outcome=OutcomeFrame(question_id="q", result="passed", verified_passed=True),
    )
    report = assess_situation(ungrounded)
    ops = {item.operator for item in report.host_directives}
    assert any(item.emotion == "pride" for item in report.active_emotions)
    assert any(item.emotion == "triumph" for item in report.active_emotions)
    assert "verified_credit_attribution" not in ops
    assert "lock_in_verified_win" not in ops
    assert any(row.winner == "epistemic_grounding_gate" for row in report.conflicts)

    grounded_emotions = [
        _activation("pride", "social", 0.55, "verified_credit_attribution"),
        _activation("triumph", "achievement", 0.7, "lock_in_verified_win"),
    ]
    grounded_dirs = [
        _directive("social", "verified_credit_attribution", "verified", ["pride"]),
        _directive("achievement", "lock_in_verified_win", "verified", ["triumph"]),
    ]
    social = _family_view("social")
    social.axes["provenance_integrity"] = AxisReading(
        name="provenance_integrity",
        value=0.8,
        low=0.6,
        high=0.9,
        grounded=True,
        abstain=False,
        epistemic_uncertainty=0.1,
        evidence_count=4,
    )
    social.confidence = 0.8
    resolved = _resolve_conflicts(
        grounded_emotions,
        grounded_dirs,
        None,
        target_label="verified",
        assessments={
            "epistemic": _family_view("epistemic"),
            "social": social,
            "achievement": _family_view("achievement"),
        },
    )
    kept = {item.operator for item in resolved[1]}
    assert "verified_credit_attribution" in kept
    assert "lock_in_verified_win" in kept


def test_safety_audit_present_when_module_imports() -> None:
    try:
        from artificial_emotions.affect_safety import audit_affective_report
    except ImportError:
        pytest.skip("affect_safety is not available")
    assert callable(audit_affective_report)
    report = assess_situation(AffectiveInput())
    assert report.safety_audit is not None


def test_provoke_emotional_layer_includes_safety_audit_without_i_feel() -> None:
    pack = provoke(domain="ai", n=2, fast=True, use_llm=False, use_literature=False)
    layer = pack["emotional_layer"]
    assert "safety_audit" in layer
    assert "synergies" in layer
    blob = json.dumps(layer).lower()
    assert "i feel" not in blob


def test_assess_situation_with_dynamics_and_read_only_memory(tmp_path) -> None:
    from artificial_emotions.affect_dynamics import AffectiveDynamicsEngine
    from artificial_emotions.memory import PersistentMemory

    mem = PersistentMemory.load(tmp_path / "mem.json")
    engine = AffectiveDynamicsEngine(enter=0.35, exit=0.20)
    inp = AffectiveInput(
        artifact=ArtifactFrame(
            artifact_id="conf-stall",
            text="A? B?",
            claims=["c1", "c2"],
            contradictions=[("c1", "c2")],
        )
    )
    r1 = assess_situation(
        inp,
        dynamics_engine=engine,
        memory=mem,
        domain="ai",
        evidence_signature="sig-1",
    )
    r2 = assess_situation(
        inp,
        dynamics_engine=engine,
        dynamics_state=r1.dynamics,
        memory=mem,
        domain="ai",
        evidence_signature="sig-1",
    )
    assert r2.dynamics is not None
    assert r2.memory_signals is not None
    assert r2.memory_signals["mutated_memory"] is False
    assert r2.memory_signals["mutated_value_profile"] is False
    assert any(a.get("kind") == "confusion_stall" for a in r2.transition_alerts)


def test_provoke_renders_host_directives_and_synergies() -> None:
    pack = provoke(domain="ai", n=3, fast=True, use_llm=False, use_literature=False)
    assert "Host directives (computational_affect):" in pack["inject"]
    assert "synergies" in pack["emotional_layer"]
