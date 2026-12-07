"""Base protocol and deterministic helpers for the 6 emotion-family engines."""

from __future__ import annotations

import math
import statistics
from collections.abc import Sequence
from typing import Any, Protocol

from artificial_emotions.emotional_core import (
    ActionDirective,
    AffectiveInput,
    AxisReading,
    EmotionActivation,
    FamilyAssessment,
)
from artificial_emotions.emotions_catalog import _load_catalog_raw

__all__ = [
    "FamilyEngine",
    "axis_reading",
    "catalog_family_ids",
    "clamp01",
    "empty_frame_assessment",
    "make_activation",
    "make_directive",
]


class FamilyEngine(Protocol):
    """Contract implemented by every emotion family engine."""

    family: str
    emotion_ids: tuple[str, ...]

    def assess(self, inp: AffectiveInput) -> FamilyAssessment: ...


def clamp01(value: float) -> float:
    """Clamp any scalar cleanly to ``[0.0, 1.0]``."""
    return round(max(0.0, min(1.0, float(value))), 4)


def axis_reading(
    name: str,
    value: float,
    *,
    confidence: float = 0.6,
    grounded: bool = True,
    evidence: dict[str, Any] | None = None,
    samples: Sequence[float] | None = None,
    missing_fields: int | None = None,
    heuristic_only: bool = False,
    rho: float = 0.0,
    epistemic_uncertainty: float | None = None,
    aleatoric_uncertainty: float | None = None,
    evidence_count: int | None = None,
    low_override: float | None = None,
    high_override: float | None = None,
    abstain_threshold: float = 0.55,
) -> AxisReading:
    """Build a bounded axis reading with an evidence-width envelope.

    Omitted uncertainty inputs keep the legacy half-width
    ``max(0.04, 0.35 * (1 - confidence))`` bit-for-bit. Correlation, samples,
    missing fields, or a heuristic-only reading widen that band with
    correlated quadrature (Fréchet comonotonic bound when rho is 1).
    """
    v = clamp01(value)
    c = clamp01(confidence)
    legacy_half = max(0.04, 0.35 * (1.0 - c))
    legacy = (
        samples is None
        and missing_fields is None
        and not heuristic_only
        and rho == 0.0
        and epistemic_uncertainty is None
        and aleatoric_uncertainty is None
        and evidence_count is None
        and low_override is None
        and high_override is None
    )
    if legacy:
        return AxisReading(
            name=name,
            value=v,
            low=clamp01(v - legacy_half),
            high=clamp01(v + legacy_half),
            grounded=bool(grounded),
            evidence=dict(evidence or {}),
        )

    sample_list = [float(s) for s in samples] if samples is not None else []
    miss = 0 if missing_fields is None else max(0, int(missing_fields))
    if evidence_count is not None:
        n = max(0, int(evidence_count))
    elif samples is not None:
        n = len(sample_list)
    else:
        n = 0

    if epistemic_uncertainty is not None:
        u_epi = clamp01(epistemic_uncertainty)
    else:
        base_epi = max(1.0 - c, 0.35 if heuristic_only else 0.0)
        idm_term = 2.0 / (n + 2.0) if (evidence_count is not None or samples is not None) else 0.0
        miss_term = min(0.4, 0.15 * miss)
        unground_term = 0.42 if not grounded else 0.0
        u_epi = clamp01(
            math.sqrt(
                (0.7 * base_epi) ** 2 + (0.7 * idm_term) ** 2 + miss_term**2 + unground_term**2
            )
        )

    if aleatoric_uncertainty is not None:
        u_ale = clamp01(aleatoric_uncertainty)
    elif len(sample_list) >= 2:
        u_ale = clamp01(2.0 * statistics.pstdev(sample_list))
    else:
        u_ale = 0.0

    rho_eff = 1.0 if (heuristic_only and float(rho) == 0.0) else max(0.0, min(1.0, float(rho)))
    half_floor = 0.02 if (grounded and n >= 3 and not heuristic_only and miss == 0) else 0.04
    a_epi = 0.35 * u_epi
    a_ale = 0.25 * u_ale
    # sqrt(a^2 + b^2 + 2 rho a b) is independent quadrature at rho=0 and the
    # Fréchet comonotonic (perfect positive dependence) bound at rho=1.
    quad = math.sqrt(max(0.0, a_epi**2 + a_ale**2 + 2.0 * rho_eff * a_epi * a_ale))
    half_width = max(half_floor, quad, legacy_half)
    widen = (
        heuristic_only
        or miss > 0
        or (samples is not None and n < 10)
        or (rho_eff > 0.0 and a_ale > 0.0 and a_epi > 0.0)
    )
    if widen and low_override is None and high_override is None:
        half_width = max(half_width, legacy_half + 0.02)

    low = (
        clamp01(min(v, float(low_override)))
        if low_override is not None
        else clamp01(v - half_width)
    )
    high = (
        clamp01(max(v, float(high_override)))
        if high_override is not None
        else clamp01(v + half_width)
    )
    too_thin = (samples is not None and n < 2) or (
        samples is None and evidence_count is not None and n < 2
    )
    abstain = bool(
        u_epi >= float(abstain_threshold)
        or (heuristic_only and samples is None)
        or too_thin
        or (not grounded and n == 0)
    )
    return AxisReading(
        name=name,
        value=v,
        low=low,
        high=high,
        grounded=bool(grounded),
        evidence=dict(evidence or {}),
        epistemic_uncertainty=u_epi,
        aleatoric_uncertainty=u_ale,
        evidence_count=n,
        abstain=abstain,
    )


def catalog_family_ids(family: str) -> tuple[str, ...]:
    """Return all emotion IDs registered in ``emotion_catalog.json`` for ``family``."""
    raw = _load_catalog_raw()
    return tuple(
        str(entry["id"])
        for entry in raw.get("emotions") or []
        if str(entry.get("family", "")).lower() == family.lower()
    )


def make_activation(
    *,
    emotion: str,
    family: str,
    weight: float,
    axes: dict[str, float],
    because: str,
    evidence: dict[str, Any],
    action_role: str,
    observation_only: bool = False,
) -> EmotionActivation:
    return EmotionActivation(
        emotion=emotion,
        family=family,
        weight=clamp01(weight),
        axes={k: clamp01(v) for k, v in axes.items()},
        because=because,
        evidence=evidence,
        action_role=action_role,
        observation_only=observation_only,
    )


def make_directive(
    *,
    family: str,
    operator: str,
    target: str,
    rationale: str,
    drivers: list[str],
    safety_monotonic: bool = False,
    reversible: bool = True,
    claims_not: list[str] | None = None,
) -> ActionDirective:
    return ActionDirective(
        family=family,
        operator=operator,
        target=target,
        rationale=rationale,
        drivers=drivers,
        safety_monotonic=safety_monotonic,
        reversible=reversible,
        claims_not=claims_not or ["phenomenal_feeling", "oracle_truth"],
    )


def empty_frame_assessment(family: str, missing_reason: str) -> FamilyAssessment:
    """Anti-fabrication return when a family's required frames are absent."""
    return FamilyAssessment(
        family=family,
        emotions=[],
        axes={},
        directives=[],
        protocol_output={"status": "silent_missing_frame", "reason": missing_reason},
        confidence=0.0,
        flags=["missing_input_frame"],
    )
