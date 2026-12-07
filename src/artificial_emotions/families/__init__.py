"""Registry and dispatch for the 6 emotion-family engines (covering all 54 emotions)."""

from __future__ import annotations

from typing import Any

from artificial_emotions.emotional_core import AffectiveInput, FamilyAssessment
from artificial_emotions.errors import ERR_UNKNOWN_FAMILY, CuriosityError
from artificial_emotions.families.achievement import AchievementFamilyEngine
from artificial_emotions.families.aesthetic import AestheticFamilyEngine
from artificial_emotions.families.base import FamilyEngine
from artificial_emotions.families.basic import BasicFamilyEngine
from artificial_emotions.families.epistemic import EpistemicFamilyEngine
from artificial_emotions.families.social import SocialFamilyEngine
from artificial_emotions.families.volitional import VolitionalFamilyEngine

__all__ = [
    "FAMILY_ENGINES",
    "AchievementFamilyEngine",
    "AestheticFamilyEngine",
    "BasicFamilyEngine",
    "EpistemicFamilyEngine",
    "SocialFamilyEngine",
    "VolitionalFamilyEngine",
    "list_families",
    "run_family",
]

FAMILY_ENGINES: dict[str, FamilyEngine] = {
    "epistemic": EpistemicFamilyEngine(),
    "basic": BasicFamilyEngine(),
    "social": SocialFamilyEngine(),
    "achievement": AchievementFamilyEngine(),
    "aesthetic": AestheticFamilyEngine(),
    "volitional": VolitionalFamilyEngine(),
}


def list_families() -> dict[str, Any]:
    """Return metadata for all 6 registered emotion-family engines."""
    rows = [
        {
            "family": name,
            "count": len(engine.emotion_ids),
            "emotions": list(engine.emotion_ids),
        }
        for name, engine in FAMILY_ENGINES.items()
    ]
    return {
        "count": len(rows),
        "total_emotions": sum(r["count"] for r in rows),
        "families": rows,
        "honesty": "computational_affect",
    }


def run_family(family: str, affective_input: AffectiveInput) -> FamilyAssessment:
    """Run one named family engine deterministically over ``affective_input``."""
    key = (family or "").strip().lower()
    engine = FAMILY_ENGINES.get(key)
    if engine is None:
        known = sorted(FAMILY_ENGINES.keys())
        raise CuriosityError(
            ERR_UNKNOWN_FAMILY,
            f"Unknown emotion family '{family}'. Known: {', '.join(known)}",
            details={"known": known},
        )
    return engine.assess(affective_input)
