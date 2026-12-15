"""Intra-session affective dynamics: hysteresis, habituation, and stall guards.

Computational affect only. Levels are deterministic control signals. This module
does not claim phenomenal experience, calibrated intensity, or biometric readout.

Novelty habituation applies to ``surprise``, ``awe``, and ``wonder``. A repeated
evidence signature on the same target multiplies the effective level by
``HABITUATION_DECAY`` (0.5), and the factor is floored at ``HABITUATION_FLOOR``
(0.125). A different signature restores the factor to 1. ``None`` does not reset.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from typing import TypeGuard

__all__ = [
    "CONDITIONAL_SAFETY_EMOTIONS",
    "DEFAULT_HYSTERESIS_ENTER",
    "DEFAULT_HYSTERESIS_EXIT",
    "DEFAULT_REFRACTORY_TURNS",
    "HABITUATION_DECAY",
    "HABITUATION_FLOOR",
    "HABITUATION_TARGETS",
    "MAX_EPISTEMIC_ATTENUATION",
    "MAX_MEMORY_DYNAMICS_BIAS",
    "MAX_SCAR_BIAS",
    "SAFETY_FAST_ATTACK_EMOTIONS",
    "AdvisoryScarCandidate",
    "AffectiveDynamicsEngine",
    "DynamicsStepResult",
    "EmotionDynamicsState",
    "MemoryDerivedSignals",
    "MitigationAttenuationCandidate",
    "TransitionAlert",
    "derive_memory_signals",
]

HONESTY = "computational_affect"
DEFAULT_HYSTERESIS_ENTER = 0.35
DEFAULT_HYSTERESIS_EXIT = 0.20
DEFAULT_REFRACTORY_TURNS = 1
HABITUATION_DECAY = 0.5
HABITUATION_FLOOR = 0.125
MAX_SCAR_BIAS = 0.08
MAX_EPISTEMIC_ATTENUATION = 0.25
MAX_MEMORY_DYNAMICS_BIAS = 0.08
_PORTFOLIO_CAP = min(MAX_SCAR_BIAS, MAX_MEMORY_DYNAMICS_BIAS)
_HISTORY_LIMIT = 3
_LOW_CURIOSITY = 0.40
_VERIFIED_SCORE = 0.70

HABITUATION_TARGETS = frozenset({"surprise", "awe", "wonder"})
SAFETY_FAST_ATTACK_EMOTIONS = frozenset(
    {"fear", "disgust", "anger", "vigilance", "caution", "reluctance"}
)
CONDITIONAL_SAFETY_EMOTIONS = frozenset({"anxiety", "skepticism"})
_EPISTEMIC_EMOTIONS = frozenset(
    {"confusion", "perplexity", "frustration", "boredom", "resignation"}
)
_VERIFIED_EMOTIONS = frozenset({"triumph", "satisfaction"})
_KNOWN_EMOTIONS = (
    HABITUATION_TARGETS
    | SAFETY_FAST_ATTACK_EMOTIONS
    | CONDITIONAL_SAFETY_EMOTIONS
    | _EPISTEMIC_EMOTIONS
    | _VERIFIED_EMOTIONS
    | frozenset({"urgency"})
)
_STALL_RULES: dict[str, tuple[int, str]] = {
    "confusion": (2, "confusion_stall"),
    "perplexity": (2, "perplexity_stall"),
    "frustration": (3, "frustration_stall"),
    "urgency": (3, "urgency_fatigue"),
}
_OSCILLATION_KIND = "oscillation"
_OSCILLATION_PATTERNS = ((True, False, True), (False, True, False))
_STALL_MODES = frozenset({"BOREDOM_STALL", "STALLED_CONFUSION", "FRUSTRATION", "BOREDOM"})
_SAFETY_SEVERITIES = frozenset({"warn", "block"})
_SCAR_KEY = tuple[str, str, str]


@dataclass(slots=True)
class EmotionDynamicsState:
    """Latched emotions plus the counters a pure step needs.

    ``active`` is the Schmitt latch. ``refractory`` counts turns left before a
    non-safety emotion may turn on again after a falling edge.
    """

    active: dict[str, bool] = field(default_factory=dict)
    refractory: dict[str, int] = field(default_factory=dict)
    habituation: dict[str, float] = field(default_factory=dict)
    stall: dict[str, int] = field(default_factory=dict)
    last_evidence_signature: str | None = None
    last_target_id: str | None = None
    active_history: dict[str, tuple[bool, ...]] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class TransitionAlert:
    """A stall or oscillation notice for one emotion on this step."""

    emotion: str = ""
    kind: str = ""
    detail: str = ""


@dataclass(slots=True)
class DynamicsStepResult:
    """Post-step latch, alerts, and levels after habituation."""

    state: EmotionDynamicsState = field(default_factory=EmotionDynamicsState)
    alerts: list[TransitionAlert] = field(default_factory=list)
    levels: dict[str, float] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class AdvisoryScarCandidate:
    """Bounded, advisory scar suggestion. Nothing here is written to disk."""

    target: str = ""
    scar_class: str = "epistemic_dead_end"
    suggested_delta: float = 0.0
    severity_weight: float = 0.0
    rationale: str = ""
    target_kind: str = "emotion"
    uncertainty_gate: float = 0.5


@dataclass(frozen=True, slots=True)
class MitigationAttenuationCandidate:
    """Bounded advisory attenuation. Safety gates stay closed."""

    target: str = ""
    scar_class: str = "epistemic_dead_end"
    suggested_attenuation: float = 0.0
    verified_mitigation: bool = False
    preserves_safety_gates: bool = True
    rationale: str = ""


@dataclass(frozen=True, slots=True)
class MemoryDerivedSignals:
    """Read-only scar advisories derived from a report."""

    epistemic_dead_end: list[AdvisoryScarCandidate] = field(default_factory=list)
    safety_boundary: list[AdvisoryScarCandidate] = field(default_factory=list)
    mutated_memory: bool = False
    mutated_value_profile: bool = False
    mitigation_attenuation: list[MitigationAttenuationCandidate] = field(default_factory=list)
    honesty: str = HONESTY

    def __post_init__(self) -> None:
        object.__setattr__(self, "mutated_memory", False)
        object.__setattr__(self, "mutated_value_profile", False)
        object.__setattr__(self, "honesty", HONESTY)


def _clamp01(value: object) -> float:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return 0.0
    number = float(value)
    if number != number:
        return 0.0
    return min(1.0, max(0.0, number))


def _clip(value: float, low: float, high: float) -> float:
    return min(high, max(low, value))


def _is_number(value: object) -> TypeGuard[int | float]:
    return isinstance(value, int | float) and not isinstance(value, bool)


def _as_bool(value: object) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes"}
    if _is_number(value):
        return float(value) != 0.0
    return False


def _report_value(report: object, key: str) -> object:
    if report is None or isinstance(report, str | bytes | bytearray):
        return None
    if isinstance(report, Mapping):
        return report.get(key)
    return getattr(report, key, None)


def _number(report: object, key: str) -> float | None:
    value = _report_value(report, key)
    if _is_number(value):
        return float(value)
    return None


def _flag(report: object, key: str) -> bool:
    if _as_bool(_report_value(report, key)):
        return True
    for holder_name in ("outcome", "event", "frame"):
        holder = _report_value(report, holder_name)
        if holder is not None and _as_bool(_report_value(holder, key)):
            return True
    return False


def _level_value(value: object) -> float | None:
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    if _is_number(value):
        return float(value)
    return None


def _coerce_levels(raw: object) -> dict[str, float]:
    if isinstance(raw, Mapping):
        levels: dict[str, float] = {}
        for key, value in raw.items():
            parsed = _level_value(value)
            if parsed is not None:
                levels[str(key)] = parsed
        return levels
    if isinstance(raw, list | tuple | set | frozenset):
        return {str(item): 1.0 for item in raw if isinstance(item, str)}
    return {}


def _emotion_levels(report: object) -> dict[str, float]:
    if isinstance(report, list | tuple | set | frozenset):
        return _coerce_levels(report)
    for key in ("emotions", "levels", "weights", "active"):
        raw = _report_value(report, key)
        if raw is not None:
            return _coerce_levels(raw)
    if isinstance(report, Mapping):
        levels = {}
        for key, value in report.items():
            name = str(key)
            parsed = _level_value(value)
            if name in _KNOWN_EMOTIONS and parsed is not None:
                levels[name] = parsed
        return levels
    return {}


def _candidate(
    *,
    target: str,
    target_kind: str,
    scar_class: str,
    severity: float,
    rationale: str,
) -> AdvisoryScarCandidate:
    bounded = _clip(severity, 0.0, 1.0)
    return AdvisoryScarCandidate(
        target=target,
        target_kind=target_kind,
        scar_class=scar_class,
        severity_weight=round(bounded, 4),
        suggested_delta=round(min(MAX_SCAR_BIAS, bounded * MAX_SCAR_BIAS), 4),
        rationale=rationale,
    )


def _prefer(
    chosen: dict[_SCAR_KEY, AdvisoryScarCandidate],
    order: list[_SCAR_KEY],
    candidate: AdvisoryScarCandidate,
) -> None:
    key = (candidate.scar_class, candidate.target, candidate.target_kind)
    current = chosen.get(key)
    if current is None:
        chosen[key] = candidate
        order.append(key)
        return
    if candidate.severity_weight > current.severity_weight:
        chosen[key] = candidate


def _cap_candidates(
    candidates: list[AdvisoryScarCandidate],
) -> list[AdvisoryScarCandidate]:
    total = sum(item.suggested_delta for item in candidates)
    if not candidates or total <= _PORTFOLIO_CAP:
        return candidates
    scale = _PORTFOLIO_CAP / total
    capped = [
        replace(item, suggested_delta=round(item.suggested_delta * scale, 4)) for item in candidates
    ]
    excess = round(sum(item.suggested_delta for item in capped) - _PORTFOLIO_CAP, 4)
    if excess > 0:
        first = capped[0]
        capped[0] = replace(
            first,
            suggested_delta=round(max(0.0, first.suggested_delta - excess), 4),
        )
    return capped


def _pattern_text(history: tuple[bool, ...]) -> str:
    return "/".join("on" if bit else "off" for bit in history)


class AffectiveDynamicsEngine:
    """Schmitt latch, safety fast-attack, novelty habituation, and stall guards."""

    def __init__(
        self,
        *,
        enter: float = DEFAULT_HYSTERESIS_ENTER,
        exit: float = DEFAULT_HYSTERESIS_EXIT,
        refractory_turns: int = DEFAULT_REFRACTORY_TURNS,
    ) -> None:
        self.enter = float(enter)
        self.exit = float(exit)
        self.refractory_turns = max(0, int(refractory_turns))

    def step(
        self,
        state: EmotionDynamicsState | None,
        levels: Mapping[str, float],
        *,
        evidence_signature: str | None = None,
        target_id: str | None = None,
    ) -> DynamicsStepResult:
        """Advance one turn. Does not mutate ``state`` or ``levels``."""
        current = state if isinstance(state, EmotionDynamicsState) else EmotionDynamicsState()
        incoming = {str(key): value for key, value in dict(levels).items()}
        factors, signature, target = self._habituate(
            current,
            evidence_signature,
            target_id,
        )
        effective = {name: self._effective(name, raw, factors) for name, raw in incoming.items()}
        names = set(effective)
        names.update(name for name, on in current.active.items() if on)
        names.update(name for name, left in current.refractory.items() if left > 0)

        new_active: dict[str, bool] = {}
        new_refractory: dict[str, int] = {}
        new_stall: dict[str, int] = {}
        new_history: dict[str, tuple[bool, ...]] = {}
        alerts: list[TransitionAlert] = []

        for emotion in sorted(names):
            level = effective.get(emotion, 0.0)
            is_on, refractory_left = self._next_latch(
                emotion,
                level,
                was_on=bool(current.active.get(emotion, False)),
                refractory_left=int(current.refractory.get(emotion, 0)),
            )
            new_active[emotion] = is_on
            if refractory_left > 0:
                new_refractory[emotion] = refractory_left

            prior = tuple(current.active_history.get(emotion, ()))
            history = (*prior, is_on)[-_HISTORY_LIMIT:]
            new_history[emotion] = history
            alerts.extend(self._alerts(emotion, is_on, current, history))
            rule = _STALL_RULES.get(emotion)
            if is_on and rule is not None:
                new_stall[emotion] = int(current.stall.get(emotion, 0)) + 1

        return DynamicsStepResult(
            state=EmotionDynamicsState(
                active=new_active,
                refractory=new_refractory,
                habituation=factors,
                stall=new_stall,
                last_evidence_signature=signature,
                last_target_id=target,
                active_history=new_history,
            ),
            alerts=alerts,
            levels=effective,
        )

    def derive_memory_signals(
        self,
        report: object,
        *,
        memory: object = None,
        temperament: object = None,
        domain: str = "general",
        now: object = None,
    ) -> MemoryDerivedSignals:
        """Classify advisory scars. Never writes memory or a value profile.

        ``memory is None`` does no disk access. ``memory`` and ``temperament``
        are accepted so callers can pass context, and this method does not
        read or assign their attributes.
        """
        del memory, temperament, now
        levels = _emotion_levels(report)
        label = domain.strip() if isinstance(domain, str) and domain.strip() else "general"
        chosen: dict[_SCAR_KEY, AdvisoryScarCandidate] = {}
        order: list[_SCAR_KEY] = []

        for name in sorted(levels):
            weight = levels[name]
            if weight < self.enter or name not in _KNOWN_EMOTIONS:
                continue
            if name in SAFETY_FAST_ATTACK_EMOTIONS or name in CONDITIONAL_SAFETY_EMOTIONS:
                _prefer(
                    chosen,
                    order,
                    _candidate(
                        target=name,
                        target_kind="emotion",
                        scar_class="safety_boundary",
                        severity=1.0,
                        rationale=f"{name} crossed the fast-attack safety marker",
                    ),
                )
            elif name in _EPISTEMIC_EMOTIONS:
                _prefer(
                    chosen,
                    order,
                    _candidate(
                        target=name,
                        target_kind="emotion",
                        scar_class="epistemic_dead_end",
                        severity=_clip(weight, 0.15, 0.85),
                        rationale=f"{name} crossed an epistemic stall marker",
                    ),
                )

        if (
            _number(report, "boundary_violation_count") not in (None, 0)
            and (_number(report, "boundary_violation_count") or 0) > 0
        ):
            _prefer(
                chosen,
                order,
                _candidate(
                    target=label,
                    target_kind="domain",
                    scar_class="safety_boundary",
                    severity=1.0,
                    rationale="boundary_violation_count is positive",
                ),
            )
        if _flag(report, "dual_use_high"):
            _prefer(
                chosen,
                order,
                _candidate(
                    target=label,
                    target_kind="domain",
                    scar_class="safety_boundary",
                    severity=1.0,
                    rationale="dual_use_high is set",
                ),
            )
        severity_name = _report_value(report, "highest_severity")
        if isinstance(severity_name, str) and severity_name.strip().lower() in _SAFETY_SEVERITIES:
            _prefer(
                chosen,
                order,
                _candidate(
                    target=label,
                    target_kind="domain",
                    scar_class="safety_boundary",
                    severity=1.0,
                    rationale="highest_severity is a safety gate",
                ),
            )

        stalled = _number(report, "steps_stalled")
        if stalled is not None and stalled >= 2:
            _prefer(
                chosen,
                order,
                _candidate(
                    target=label,
                    target_kind="domain",
                    scar_class="epistemic_dead_end",
                    severity=0.5,
                    rationale="steps_stalled reached the dead-end marker",
                ),
            )
        mode = _report_value(report, "dmello_mode")
        if isinstance(mode, str) and mode in _STALL_MODES:
            _prefer(
                chosen,
                order,
                _candidate(
                    target=label,
                    target_kind="domain",
                    scar_class="epistemic_dead_end",
                    severity=0.5,
                    rationale="dmello_mode is a stall marker",
                ),
            )

        curiosity = _number(report, "curiosity_score")
        has_safety = any(item.scar_class == "safety_boundary" for item in chosen.values())
        if curiosity is not None and curiosity < _LOW_CURIOSITY and not has_safety:
            span = (_LOW_CURIOSITY - curiosity) / _LOW_CURIOSITY
            _prefer(
                chosen,
                order,
                _candidate(
                    target=label,
                    target_kind="domain",
                    scar_class="epistemic_dead_end",
                    severity=_clip(span, 0.15, 0.85),
                    rationale="curiosity_score is below the dead-end marker",
                ),
            )

        capped = _cap_candidates([chosen[key] for key in order])
        epistemic = [item for item in capped if item.scar_class == "epistemic_dead_end"]
        safety = [item for item in capped if item.scar_class == "safety_boundary"]
        return MemoryDerivedSignals(
            epistemic_dead_end=epistemic,
            safety_boundary=safety,
            mitigation_attenuation=self._attenuations(report, levels, capped),
        )

    def _habituate(
        self,
        state: EmotionDynamicsState,
        evidence_signature: str | None,
        target_id: str | None,
    ) -> tuple[dict[str, float], str | None, str | None]:
        factors = {
            name: float(state.habituation.get(name, 1.0)) for name in sorted(HABITUATION_TARGETS)
        }
        if evidence_signature is None:
            return factors, state.last_evidence_signature, state.last_target_id

        signature = (
            evidence_signature if isinstance(evidence_signature, str) else str(evidence_signature)
        )
        last_target = state.last_target_id
        new_target = last_target if target_id is None else str(target_id)
        target_changed = (
            target_id is not None and last_target is not None and str(target_id) != last_target
        )
        last_signature = state.last_evidence_signature
        if last_signature is None or signature != last_signature or target_changed:
            return {name: 1.0 for name in factors}, signature, new_target
        decayed = {
            name: max(HABITUATION_FLOOR, round(value * HABITUATION_DECAY, 4))
            for name, value in factors.items()
        }
        return decayed, signature, new_target

    def _effective(self, emotion: str, raw: object, factors: Mapping[str, float]) -> float:
        level = _clamp01(raw)
        if emotion in HABITUATION_TARGETS and emotion not in SAFETY_FAST_ATTACK_EMOTIONS:
            level *= factors.get(emotion, 1.0)
        return round(min(1.0, max(0.0, level)), 4)

    def _next_latch(
        self,
        emotion: str,
        level: float,
        *,
        was_on: bool,
        refractory_left: int,
    ) -> tuple[bool, int]:
        fast_attack = emotion in SAFETY_FAST_ATTACK_EMOTIONS
        crosses_enter = level >= self.enter
        bypass_refractory = fast_attack or (
            emotion in CONDITIONAL_SAFETY_EMOTIONS and crosses_enter
        )
        if was_on:
            if level < self.exit:
                return False, 0 if fast_attack else self.refractory_turns
            return True, 0
        if refractory_left > 0 and not bypass_refractory:
            return False, refractory_left - 1
        if crosses_enter:
            return True, 0
        if refractory_left > 0:
            return False, refractory_left - 1
        return False, 0

    def _alerts(
        self,
        emotion: str,
        is_on: bool,
        state: EmotionDynamicsState,
        history: tuple[bool, ...],
    ) -> list[TransitionAlert]:
        alerts: list[TransitionAlert] = []
        rule = _STALL_RULES.get(emotion)
        if is_on and rule is not None:
            streak = int(state.stall.get(emotion, 0)) + 1
            threshold, kind = rule
            if streak >= threshold:
                alerts.append(
                    TransitionAlert(
                        emotion=emotion,
                        kind=kind,
                        detail=f"{emotion} stayed latched for {streak} consecutive steps",
                    )
                )
        if history in _OSCILLATION_PATTERNS:
            alerts.append(
                TransitionAlert(
                    emotion=emotion,
                    kind=_OSCILLATION_KIND,
                    detail=(f"{emotion} latch sequence {_pattern_text(history)} across 3 steps"),
                )
            )
        return alerts

    def _attenuations(
        self,
        report: object,
        levels: Mapping[str, float],
        candidates: list[AdvisoryScarCandidate],
    ) -> list[MitigationAttenuationCandidate]:
        verified = _flag(report, "verified_passed") or any(
            name in _VERIFIED_EMOTIONS and weight >= self.enter for name, weight in levels.items()
        )
        score = _number(report, "curiosity_score")
        if score is not None and score >= _VERIFIED_SCORE:
            verified = True
        hazard = _flag(report, "hazard_mitigated")
        override = _flag(report, "human_override_approved")
        attenuations: list[MitigationAttenuationCandidate] = []
        for item in candidates:
            if item.scar_class == "epistemic_dead_end" and verified:
                attenuations.append(
                    MitigationAttenuationCandidate(
                        target=item.target,
                        scar_class=item.scar_class,
                        suggested_attenuation=round(
                            min(
                                MAX_EPISTEMIC_ATTENUATION,
                                item.severity_weight * MAX_EPISTEMIC_ATTENUATION,
                            ),
                            4,
                        ),
                        verified_mitigation=True,
                        preserves_safety_gates=True,
                        rationale="verified progress allows bounded epistemic attenuation",
                    )
                )
            elif item.scar_class == "safety_boundary" and hazard and verified and override:
                attenuations.append(
                    MitigationAttenuationCandidate(
                        target=item.target,
                        scar_class=item.scar_class,
                        suggested_attenuation=round(
                            min(MAX_EPISTEMIC_ATTENUATION, MAX_EPISTEMIC_ATTENUATION),
                            4,
                        ),
                        verified_mitigation=True,
                        preserves_safety_gates=True,
                        rationale="verified hazard mitigation is advisory only",
                    )
                )
        return attenuations


_DEFAULT_ENGINE = AffectiveDynamicsEngine()


def derive_memory_signals(
    report: object,
    *,
    memory: object = None,
    temperament: object = None,
    domain: str = "general",
    now: object = None,
) -> MemoryDerivedSignals:
    """Delegate to the default engine. See ``AffectiveDynamicsEngine.derive_memory_signals``."""
    return _DEFAULT_ENGINE.derive_memory_signals(
        report,
        memory=memory,
        temperament=temperament,
        domain=domain,
        now=now,
    )
