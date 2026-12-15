"""HTTP routes for the 6-family Emotional Layer and 60-emotion deepeners."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter
from fastapi import Path as FastAPIPath
from pydantic import BaseModel, Field

from artificial_emotions.affect_dynamics import AffectiveDynamicsEngine
from artificial_emotions.deepen import deepen_emotion, list_deepened_emotions
from artificial_emotions.emotional_core import (
    AffectiveInput,
    AgentFrame,
    ArtifactFrame,
    EventFrame,
    GoalFrame,
    OutcomeFrame,
    assess_situation,
)
from artificial_emotions.families import list_families, run_family

router = APIRouter()


class AssessAffectRequest(BaseModel):
    """Structured multi-frame request for ``/v1/affect/assess`` and ``/v1/families/{family}/assess``."""

    event: EventFrame | None = None
    goal: GoalFrame | None = None
    agent: AgentFrame | None = None
    artifact: ArtifactFrame | None = None
    outcome: OutcomeFrame | None = None
    history: dict[str, Any] = Field(default_factory=dict)
    families: list[str] | None = Field(default=None, max_length=12)
    enable_dynamics: bool = False
    dynamics_state: dict[str, Any] | None = None
    evidence_signature: str | None = Field(default=None, max_length=256)
    domain: str = Field(default="general", max_length=64)


class DeepenEmotionRequest(BaseModel):
    """Request body for ``POST /v1/affect/deepen/{emotion}``."""

    target: str = Field(default="", max_length=2000)
    operationalization: str = Field(default="", max_length=2000)
    depth: int = Field(default=1, ge=1, le=3)
    context: dict[str, Any] | None = None
    affective_input: AssessAffectRequest | None = None


def _to_affective_input(body: AssessAffectRequest) -> AffectiveInput:
    return AffectiveInput(
        event=body.event,
        goal=body.goal,
        agent=body.agent,
        artifact=body.artifact,
        outcome=body.outcome,
        history=body.history,
    )


@router.get("/v1/families")
def get_families() -> dict[str, Any]:
    """List all 6 emotion-family engines and their 60 catalog emotions."""
    return list_families()


@router.post("/v1/families/{family}/assess")
def post_family_assess(
    body: AssessAffectRequest,
    family: str = FastAPIPath(..., max_length=64),
) -> dict[str, Any]:
    """Run one named emotion-family engine over a multi-frame input."""
    return run_family(family, _to_affective_input(body)).model_dump(mode="json")


@router.post("/v1/affect/assess")
def post_affect_assess(body: AssessAffectRequest) -> dict[str, Any]:
    """Assess a situation across all 6 emotion-family engines (or a subset)."""
    use_dyn = (
        body.enable_dynamics
        or body.dynamics_state is not None
        or body.evidence_signature is not None
    )
    return assess_situation(
        _to_affective_input(body),
        families=body.families,
        dynamics_engine=AffectiveDynamicsEngine() if use_dyn else None,
        dynamics_state=body.dynamics_state,
        evidence_signature=body.evidence_signature,
        domain=body.domain,
    ).model_dump(mode="json")


@router.get("/v1/affect/deepen")
def get_affect_deepen_list(family: str | None = None) -> dict[str, Any]:
    """List all 60 per-emotion deepening specs (optionally filtered by family)."""
    return list_deepened_emotions(family=family)


@router.post("/v1/affect/deepen/{emotion}")
def post_affect_deepen(
    body: DeepenEmotionRequest,
    emotion: str = FastAPIPath(..., max_length=64),
) -> dict[str, Any]:
    """Deepen a single emotion into multi-depth diagnostic probes, falsifiers & coping tiers."""
    inp = _to_affective_input(body.affective_input) if body.affective_input is not None else None
    return deepen_emotion(
        emotion,
        target=body.target,
        operationalization=body.operationalization,
        depth=body.depth,
        affective_input=inp,
        context=body.context,
    ).model_dump(mode="json")
