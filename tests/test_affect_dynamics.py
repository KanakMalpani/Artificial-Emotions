"""Deterministic, offline tests for affective dynamics."""

from __future__ import annotations

import builtins

import pytest

from artificial_emotions.affect_dynamics import (
    HABITUATION_DECAY,
    HABITUATION_FLOOR,
    MAX_EPISTEMIC_ATTENUATION,
    MAX_SCAR_BIAS,
    SAFETY_FAST_ATTACK_EMOTIONS,
    AffectiveDynamicsEngine,
    EmotionDynamicsState,
    MemoryDerivedSignals,
    derive_memory_signals,
)


def _drive(emotion: str, turns: int, level: float = 0.8):
    engine = AffectiveDynamicsEngine()
    state = EmotionDynamicsState()
    results = []
    for _turn in range(turns):
        result = engine.step(state, {emotion: level})
        results.append(result)
        state = result.state
    return results


def test_engine_defaults_and_empty_step() -> None:
    engine = AffectiveDynamicsEngine()
    assert engine.enter == 0.35
    assert engine.exit == 0.20
    assert engine.refractory_turns == 1
    result = engine.step(EmotionDynamicsState(), {})
    assert result.levels == {}
    assert result.alerts == []
    assert EmotionDynamicsState().active == {}


def test_schmitt_trigger_and_refractory_block_reentry() -> None:
    engine = AffectiveDynamicsEngine()
    idle = engine.step(EmotionDynamicsState(), {"curiosity": 0.34})
    assert idle.state.active.get("curiosity", False) is False

    entered = engine.step(EmotionDynamicsState(), {"curiosity": 0.35})
    assert entered.state.active["curiosity"] is True

    held = engine.step(entered.state, {"curiosity": 0.20})
    assert held.state.active["curiosity"] is True

    released = engine.step(held.state, {"curiosity": 0.19})
    assert released.state.active["curiosity"] is False
    assert released.state.refractory["curiosity"] == 1

    blocked = engine.step(released.state, {"curiosity": 0.99})
    assert blocked.state.active["curiosity"] is False
    assert blocked.state.refractory.get("curiosity", 0) == 0

    resumed = engine.step(blocked.state, {"curiosity": 0.99})
    assert resumed.state.active["curiosity"] is True
    assert entered.state.active == {"curiosity": True}


@pytest.mark.parametrize("emotion", sorted(SAFETY_FAST_ATTACK_EMOTIONS))
def test_safety_activates_on_the_crossing_step(emotion: str) -> None:
    engine = AffectiveDynamicsEngine()
    below = engine.step(EmotionDynamicsState(), {emotion: 0.34})
    assert below.state.active.get(emotion, False) is False
    crossed = engine.step(EmotionDynamicsState(), {emotion: 0.35})
    assert crossed.state.active[emotion] is True
    assert crossed.levels[emotion] == pytest.approx(0.35)


def test_safety_bypasses_refractory() -> None:
    engine = AffectiveDynamicsEngine()
    on = engine.step(EmotionDynamicsState(), {"fear": 0.6, "interest": 0.6})
    off = engine.step(on.state, {"fear": 0.0, "interest": 0.0})
    again = engine.step(off.state, {"fear": 0.6, "interest": 0.6})
    assert again.state.active["fear"] is True
    assert again.state.active["interest"] is False


def test_conditional_safety_bypasses_refractory_on_enter() -> None:
    engine = AffectiveDynamicsEngine()
    on = engine.step(EmotionDynamicsState(), {"anxiety": 0.5, "skepticism": 0.5})
    off = engine.step(on.state, {"anxiety": 0.0, "skepticism": 0.0})
    back = engine.step(off.state, {"anxiety": 0.5, "skepticism": 0.5})
    assert back.state.active["anxiety"] is True
    assert back.state.active["skepticism"] is True


@pytest.mark.parametrize("emotion", ["surprise", "awe", "wonder"])
def test_novelty_decay_then_new_signature_restores(emotion: str) -> None:
    engine = AffectiveDynamicsEngine()
    first = engine.step(
        EmotionDynamicsState(),
        {emotion: 0.8},
        evidence_signature="evidence-1",
        target_id="same-target",
    )
    second = engine.step(
        first.state,
        {emotion: 0.8},
        evidence_signature="evidence-1",
        target_id="same-target",
    )
    restored = engine.step(
        second.state,
        {emotion: 0.8},
        evidence_signature="evidence-2",
        target_id="same-target",
    )
    assert HABITUATION_DECAY == 0.5
    assert first.levels[emotion] == pytest.approx(0.8)
    assert second.levels[emotion] == pytest.approx(0.8 * HABITUATION_DECAY)
    assert second.levels[emotion] < first.levels[emotion]
    assert restored.levels[emotion] == pytest.approx(0.8)


def test_missing_signature_does_not_reset_habituation() -> None:
    engine = AffectiveDynamicsEngine()
    first = engine.step(
        EmotionDynamicsState(),
        {"surprise": 1.0},
        evidence_signature="evidence-1",
        target_id="item",
    )
    second = engine.step(
        first.state,
        {"surprise": 1.0},
        evidence_signature="evidence-1",
        target_id="item",
    )
    held = engine.step(
        second.state,
        {"surprise": 1.0},
        evidence_signature=None,
        target_id="item",
    )
    assert held.levels["surprise"] == pytest.approx(second.levels["surprise"])
    assert held.state.last_evidence_signature == "evidence-1"


def test_new_target_restores_novelty_level() -> None:
    engine = AffectiveDynamicsEngine()
    first = engine.step(
        EmotionDynamicsState(),
        {"awe": 0.8},
        evidence_signature="evidence-1",
        target_id="t1",
    )
    second = engine.step(
        first.state,
        {"awe": 0.8},
        evidence_signature="evidence-1",
        target_id="t1",
    )
    moved = engine.step(
        second.state,
        {"awe": 0.8},
        evidence_signature="evidence-1",
        target_id="t2",
    )
    assert second.levels["awe"] == pytest.approx(0.4)
    assert moved.levels["awe"] == pytest.approx(0.8)


def test_habituation_factor_is_floored() -> None:
    engine = AffectiveDynamicsEngine()
    state = EmotionDynamicsState()
    result = engine.step(
        state,
        {"wonder": 1.0},
        evidence_signature="evidence-1",
        target_id="item",
    )
    for _turn in range(8):
        result = engine.step(
            result.state,
            {"wonder": 1.0},
            evidence_signature="evidence-1",
            target_id="item",
        )
    assert HABITUATION_FLOOR == 0.125
    assert result.levels["wonder"] == pytest.approx(HABITUATION_FLOOR)


def test_fear_does_not_decay_on_a_repeated_signature() -> None:
    engine = AffectiveDynamicsEngine()
    first = engine.step(
        EmotionDynamicsState(),
        {"fear": 0.8},
        evidence_signature="evidence-1",
        target_id="hazard",
    )
    second = engine.step(
        first.state,
        {"fear": 0.8},
        evidence_signature="evidence-1",
        target_id="hazard",
    )
    assert first.levels["fear"] == pytest.approx(0.8)
    assert second.levels["fear"] == pytest.approx(0.8)
    assert second.state.active["fear"] is True


def test_confusion_stall_requires_two_turns() -> None:
    results = _drive("confusion", 2)
    assert all(alert.kind != "confusion_stall" for alert in results[0].alerts)
    assert any(
        alert.kind == "confusion_stall" and alert.emotion == "confusion"
        for alert in results[1].alerts
    )


def test_perplexity_stall_requires_two_turns() -> None:
    results = _drive("perplexity", 2)
    assert all(alert.kind != "perplexity_stall" for alert in results[0].alerts)
    assert any(
        alert.kind == "perplexity_stall" and alert.emotion == "perplexity"
        for alert in results[1].alerts
    )


def test_frustration_stall_requires_three_turns() -> None:
    results = _drive("frustration", 3)
    assert all(alert.kind != "frustration_stall" for alert in results[0].alerts)
    assert all(alert.kind != "frustration_stall" for alert in results[1].alerts)
    assert any(alert.kind == "frustration_stall" for alert in results[2].alerts)


def test_urgency_fatigue_requires_three_turns() -> None:
    results = _drive("urgency", 3)
    assert all(alert.kind != "urgency_fatigue" for alert in results[0].alerts)
    assert all(alert.kind != "urgency_fatigue" for alert in results[1].alerts)
    assert any(
        alert.kind == "urgency_fatigue" and alert.emotion == "urgency"
        for alert in results[2].alerts
    )


def test_oscillation_on_off_on() -> None:
    engine = AffectiveDynamicsEngine()
    state = EmotionDynamicsState()
    alerts = []
    active = []
    for level in (0.9, 0.0, 0.9):
        result = engine.step(state, {"fear": level})
        alerts.append(result.alerts)
        active.append(result.state.active["fear"])
        state = result.state
    assert active == [True, False, True]
    assert all(alert.kind != "oscillation" for alert in alerts[0])
    assert all(alert.kind != "oscillation" for alert in alerts[1])
    assert any(alert.kind == "oscillation" and alert.emotion == "fear" for alert in alerts[2])


def test_oscillation_off_on_off() -> None:
    engine = AffectiveDynamicsEngine()
    state = EmotionDynamicsState()
    result = None
    for level in (0.0, 0.9, 0.0):
        result = engine.step(state, {"interest": level})
        state = result.state
    assert result is not None
    assert any(
        alert.kind == "oscillation" and alert.emotion == "interest" for alert in result.alerts
    )


def test_mutation_flags_stay_false() -> None:
    signals = MemoryDerivedSignals(mutated_memory=True, mutated_value_profile=True)
    assert signals.mutated_memory is False
    assert signals.mutated_value_profile is False
    assert signals.honesty == "computational_affect"


def test_derive_memory_signals_classifies_epistemic_without_io(monkeypatch, tmp_path) -> None:
    monkeypatch.chdir(tmp_path)
    opened: list[str] = []
    real_open = builtins.open

    def _tracking_open(*args, **kwargs):
        target = args[0] if args else kwargs.get("file")
        opened.append(str(target))
        return real_open(*args, **kwargs)

    monkeypatch.setattr(builtins, "open", _tracking_open)
    signals = derive_memory_signals({"emotions": ["confusion", "boredom"]}, memory=None)
    assert opened == []
    assert list(tmp_path.iterdir()) == []
    assert not (tmp_path / "memory.json").exists()
    assert signals.mutated_memory is False
    assert signals.mutated_value_profile is False
    assert signals.epistemic_dead_end
    assert signals.safety_boundary == []
    assert {item.scar_class for item in signals.epistemic_dead_end} == {"epistemic_dead_end"}


def test_derive_memory_signals_classifies_safety_from_object_or_dict() -> None:
    class Report:
        emotions = {"fear": 0.9, "vigilance": 0.4}

    from_object = derive_memory_signals(Report(), memory=None)
    assert from_object.safety_boundary
    assert from_object.epistemic_dead_end == []
    assert from_object.mutated_memory is False
    assert from_object.mutated_value_profile is False

    from_dict = derive_memory_signals({"fear": 0.8}, memory=None)
    assert from_dict.safety_boundary
    assert from_dict.epistemic_dead_end == []
    assert {item.target for item in from_dict.safety_boundary} == {"fear"}


def test_scar_portfolio_stays_inside_cap() -> None:
    emotions = {name: 1.0 for name in SAFETY_FAST_ATTACK_EMOTIONS}
    emotions["confusion"] = 0.8
    signals = derive_memory_signals({"emotions": emotions}, memory=None)
    total = sum(item.suggested_delta for item in signals.epistemic_dead_end)
    total += sum(item.suggested_delta for item in signals.safety_boundary)
    assert signals.epistemic_dead_end
    assert signals.safety_boundary
    assert total <= MAX_SCAR_BIAS + 1e-9
    assert all(item.suggested_delta >= 0 for item in signals.safety_boundary)


def test_memory_and_temperament_objects_are_not_mutated() -> None:
    class Memory:
        def __init__(self) -> None:
            self.scars = {"biology": {"strength": 1.0}}

    class Profile:
        def __init__(self) -> None:
            self.max_risk = 0.2
            self.rank = ["a"]

    memory = Memory()
    profile = Profile()
    before = {"scars": {"biology": {"strength": 1.0}}, "max_risk": 0.2, "rank": ["a"]}
    signals = derive_memory_signals(
        {"emotions": ["vigilance"], "boundary_violation_count": 1},
        memory=memory,
        temperament=profile,
    )
    assert memory.scars == before["scars"]
    assert profile.max_risk == before["max_risk"]
    assert profile.rank == before["rank"]
    assert signals.mutated_memory is False
    assert signals.mutated_value_profile is False
    assert signals.safety_boundary


def test_text_report_does_not_become_a_scar() -> None:
    signals = derive_memory_signals("fear and confusion", memory=None)
    assert signals.epistemic_dead_end == []
    assert signals.safety_boundary == []
    assert signals.mutated_memory is False


def test_epistemic_attenuation_requires_verified_progress() -> None:
    closed = derive_memory_signals({"emotions": ["confusion"]}, memory=None)
    assert closed.mitigation_attenuation == []
    opened = derive_memory_signals({"emotions": ["confusion", "triumph"]}, memory=None)
    epistemic = [
        item for item in opened.mitigation_attenuation if item.scar_class == "epistemic_dead_end"
    ]
    assert epistemic
    assert epistemic[0].verified_mitigation is True
    assert epistemic[0].preserves_safety_gates is True
    assert epistemic[0].suggested_attenuation <= MAX_EPISTEMIC_ATTENUATION


def test_safety_attenuation_stays_closed_without_verified_mitigation() -> None:
    signals = derive_memory_signals(
        {"emotions": ["fear"], "verified_passed": True},
        memory=None,
    )
    assert all(item.scar_class != "safety_boundary" for item in signals.mitigation_attenuation)
    assert all(item.preserves_safety_gates for item in signals.mitigation_attenuation)


def test_module_function_matches_default_engine() -> None:
    report = {"emotions": {"perplexity": 0.7}, "steps_stalled": 2}
    engine = AffectiveDynamicsEngine()
    assert derive_memory_signals(report, memory=None) == engine.derive_memory_signals(
        report,
        memory=None,
    )


def test_step_does_not_mutate_the_input_state() -> None:
    engine = AffectiveDynamicsEngine()
    state = EmotionDynamicsState()
    result = engine.step(state, {"curiosity": 0.5}, evidence_signature="s", target_id="t")
    assert state.active == {}
    assert state.refractory == {}
    assert state.habituation == {}
    assert state.last_evidence_signature is None
    assert result.state.active["curiosity"] is True
    assert result.state is not state
