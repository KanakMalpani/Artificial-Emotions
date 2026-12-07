"""Per-emotion deepening registry covering all 60 catalog emotions individually."""

from __future__ import annotations

from typing import Any

from artificial_emotions.deepen.achievement import ACHIEVEMENT_SPECS
from artificial_emotions.deepen.aesthetic import AESTHETIC_SPECS
from artificial_emotions.deepen.base import (
    MAX_DEPTH,
    CopingTier,
    CopingTierSpec,
    DeepeningProbe,
    DiscriminatingFirstStep,
    EmotionDeepeningResult,
    EmotionSpec,
    FailureModeGuard,
    StructuredFalsifier,
    SubProbeSpec,
    build_deepening_result,
)
from artificial_emotions.deepen.basic import BASIC_SPECS
from artificial_emotions.deepen.epistemic import EPISTEMIC_SPECS
from artificial_emotions.deepen.social import SOCIAL_SPECS
from artificial_emotions.deepen.volitional import VOLITIONAL_SPECS
from artificial_emotions.emotional_core import AffectiveInput
from artificial_emotions.errors import ERR_UNKNOWN_EMOTION, ERR_UNKNOWN_FAMILY, CuriosityError

__all__ = [
    "EMOTION_SPECS",
    "MAX_DEPTH",
    "CopingTier",
    "CopingTierSpec",
    "DeepeningProbe",
    "DiscriminatingFirstStep",
    "EmotionDeepeningResult",
    "EmotionSpec",
    "FailureModeGuard",
    "StructuredFalsifier",
    "SubProbeSpec",
    "deepen_emotion",
    "deepen_family",
    "list_deepened_emotions",
]

EMOTION_SPECS: dict[str, EmotionSpec] = {
    **EPISTEMIC_SPECS,
    **BASIC_SPECS,
    **SOCIAL_SPECS,
    **ACHIEVEMENT_SPECS,
    **AESTHETIC_SPECS,
    **VOLITIONAL_SPECS,
}

_KNOWN_FAMILIES = frozenset(
    {"epistemic", "basic", "social", "achievement", "aesthetic", "volitional"}
)


def list_deepened_emotions(*, family: str | None = None) -> dict[str, Any]:
    """List all 60 deepened emotion specs (optionally filtered by family)."""
    fam = (family or "").strip().lower() or None
    if fam is not None and fam not in _KNOWN_FAMILIES:
        raise CuriosityError(
            ERR_UNKNOWN_FAMILY,
            f"Unknown emotion family '{family}'. Known: {', '.join(sorted(_KNOWN_FAMILIES))}",
            details={"known": sorted(_KNOWN_FAMILIES)},
        )
    rows = [
        {
            "emotion": spec.emotion,
            "family": spec.family,
            "core_question": spec.core_question,
            "primary_axes": list(spec.primary_axes),
            "action_operator": spec.action_operator,
            "failure_mode_id": spec.failure_mode_id,
            "opposite_of": spec.opposite_of,
            "observation_only": spec.observation_only,
            "theoretical_anchor": spec.theoretical_anchor,
            "computational_role": spec.computational_role,
            "depth_max": MAX_DEPTH,
            "coping_tiers": len(spec.coping_ladder),
            "verifiable_outputs_count": len(spec.verifiable_outputs),
        }
        for spec in EMOTION_SPECS.values()
        if fam is None or spec.family == fam
    ]
    return {
        "count": len(rows),
        "family": fam,
        "emotions": rows,
        "honesty": "computational_affect",
    }


def deepen_emotion(
    emotion: str,
    *,
    target: str = "",
    operationalization: str = "",
    depth: int = 1,
    affective_input: AffectiveInput | None = None,
    context: dict[str, Any] | None = None,
) -> EmotionDeepeningResult:
    """Deepen a single named emotion into a multi-depth diagnostic tree, falsifiers & coping ladder."""
    key = (emotion or "").strip().lower()
    spec = EMOTION_SPECS.get(key)
    if spec is None:
        raise CuriosityError(
            ERR_UNKNOWN_EMOTION,
            f"Unknown emotion '{emotion}'.",
            details={"known_count": len(EMOTION_SPECS)},
        )
    return build_deepening_result(
        spec,
        target=target,
        operationalization=operationalization,
        depth=depth,
        affective_input=affective_input,
        context=context,
    )


def deepen_family(
    family: str,
    *,
    target: str = "",
    operationalization: str = "",
    depth: int = 1,
    affective_input: AffectiveInput | None = None,
    context: dict[str, Any] | None = None,
) -> list[EmotionDeepeningResult]:
    """Run ``deepen_emotion`` for every emotion in one family."""
    fam = (family or "").strip().lower()
    if fam not in _KNOWN_FAMILIES:
        raise CuriosityError(
            ERR_UNKNOWN_FAMILY,
            f"Unknown emotion family '{family}'. Known: {', '.join(sorted(_KNOWN_FAMILIES))}",
            details={"known": sorted(_KNOWN_FAMILIES)},
        )
    return [
        build_deepening_result(
            spec,
            target=target,
            operationalization=operationalization,
            depth=depth,
            affective_input=affective_input,
            context=context,
        )
        for spec in EMOTION_SPECS.values()
        if spec.family == fam
    ]
