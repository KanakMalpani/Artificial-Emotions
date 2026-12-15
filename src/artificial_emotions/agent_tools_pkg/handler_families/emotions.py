"""Affect-family tools: epistemic cues, packs, catalog, mix."""

from __future__ import annotations

from typing import Any

from artificial_emotions.affect_dynamics import AffectiveDynamicsEngine
from artificial_emotions.deepen import deepen_emotion
from artificial_emotions.emotional_core import (
    AffectiveInput,
    ArtifactFrame,
    EventFrame,
    GoalFrame,
    assess_situation,
)
from artificial_emotions.emotions import (
    annotate_epistemic,
    elicit_helpers,
    emotion_catalog,
    emotion_pack,
    list_epistemic_cues,
    mix_emotions,
)
from artificial_emotions.families import list_families

__all__ = [
    "handle_annotate_epistemic",
    "handle_assess_emotional_layer",
    "handle_deepen_emotion",
    "handle_elicit_helpers",
    "handle_emotion_catalog",
    "handle_emotion_pack",
    "handle_list_emotion_families",
    "handle_list_epistemic_cues",
    "handle_mix_emotions",
]


def handle_list_epistemic_cues(**_extra: Any) -> dict[str, Any]:
    """List epistemic cue tag vocabulary (UX annotations — not felt emotion)."""
    return list_epistemic_cues()


def handle_annotate_epistemic(
    *,
    question: str,
    gap_status: str = "unanswered",
    surprise: float = 0.5,
    neglectedness: float = 0.5,
    answerability: float = 0.5,
    notes: str = "",
    domain: str = "ai",
    **_extra: Any,
) -> dict[str, Any]:
    """Annotate question text with epistemic cue tags."""
    return annotate_epistemic(
        question,
        gap_status=gap_status,
        surprise=float(surprise),
        neglectedness=float(neglectedness),
        answerability=float(answerability),
        notes=notes or "",
        domain=domain,
    )


def handle_emotion_pack(
    *,
    name: str = "affective_science",
    **_extra: Any,
) -> dict[str, Any]:
    """Return affective_science (or named) domain pack seeds."""
    return emotion_pack(name or "affective_science")


def handle_elicit_helpers(**_extra: Any) -> dict[str, Any]:
    """Incongruity → investigation framing + inject helpers."""
    return elicit_helpers()


def handle_emotion_catalog(
    *,
    family: str | None = None,
    **_extra: Any,
) -> dict[str, Any]:
    """Return mixable named-emotion catalog (computational affect simulation)."""
    return emotion_catalog(family=family or None)


def handle_mix_emotions(
    *,
    weights: dict[str, Any] | None = None,
    profile_name: str | None = None,
    mix_intensity_cap: float | None = None,
    simulate_feeling: bool = True,
    **_extra: Any,
) -> dict[str, Any]:
    """Mix catalog emotions by percent/weight; normalize to sum=1.0."""
    if not isinstance(weights, dict) or not weights:
        raise ValueError(
            'weights must be a non-empty object, e.g. {"curiosity": 40, "confusion": 30, "awe": 30}'
        )
    cleaned: dict[str, float] = {}
    for key, val in weights.items():
        cleaned[str(key)] = float(val)
    return mix_emotions(
        cleaned,
        profile_name=profile_name,
        mix_intensity_cap=mix_intensity_cap,
        simulate_feeling=simulate_feeling,
    )


def handle_list_emotion_families(**_extra: Any) -> dict[str, Any]:
    """List all 6 emotion-family engines and their catalog emotions."""
    return list_families()


def handle_assess_emotional_layer(
    *,
    families: list[str] | None = None,
    text: str = "",
    goal_description: str = "",
    risk: float | None = None,
    stated_confidence: float | None = None,
    deadline_steps: int | None = None,
    decay_rate_past_deadline: float = 0.0,
    contradictions: list[list[str]] | None = None,
    enable_dynamics: bool = False,
    dynamics_state: dict[str, Any] | None = None,
    evidence_signature: str | None = None,
    domain: str = "general",
    **_extra: Any,
) -> dict[str, Any]:
    """Assess a situation across the 6 emotion-family engines."""
    event = (
        EventFrame(
            summary=text or goal_description or "mcp_event",
            risk_samples=[float(risk)] if risk is not None else [],
        )
        if (risk is not None or text)
        else None
    )
    goal = (
        GoalFrame(
            goal_id="mcp_goal",
            description=goal_description or text,
            importance=0.7 if goal_description else None,
            control=0.7 if goal_description else None,
            deadline_steps=deadline_steps,
            decay_rate_past_deadline=float(decay_rate_past_deadline or 0.0),
        )
        if (goal_description or deadline_steps is not None)
        else None
    )
    parsed_contradictions = [
        (str(pair[0]), str(pair[1]))
        for pair in (contradictions or [])
        if isinstance(pair, list | tuple) and len(pair) >= 2
    ]
    artifact = (
        ArtifactFrame(
            artifact_id="mcp_artifact",
            text=text,
            claims=[text] if text else [],
            contradictions=parsed_contradictions,
            stated_confidence=float(stated_confidence) if stated_confidence is not None else None,
        )
        if (text or parsed_contradictions)
        else None
    )
    inp = AffectiveInput(event=event, goal=goal, artifact=artifact)
    use_dyn = bool(enable_dynamics) or dynamics_state is not None or evidence_signature is not None
    return assess_situation(
        inp,
        families=families,
        dynamics_engine=AffectiveDynamicsEngine() if use_dyn else None,
        dynamics_state=dynamics_state,
        evidence_signature=evidence_signature,
        domain=domain or "general",
    ).model_dump(mode="json")


def handle_deepen_emotion(
    *,
    emotion: str,
    target: str = "",
    operationalization: str = "",
    depth: int = 1,
    **_extra: Any,
) -> dict[str, Any]:
    """Deepen a single emotion into multi-depth diagnostic probes, falsifiers & coping tiers."""
    return deepen_emotion(
        emotion,
        target=target,
        operationalization=operationalization,
        depth=int(depth),
    ).model_dump(mode="json")
