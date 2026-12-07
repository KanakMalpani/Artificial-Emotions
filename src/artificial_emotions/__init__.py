"""Artificial Emotions — generate and rank valuable unanswered questions."""

from artificial_emotions.affect_dynamics import (
    AffectiveDynamicsEngine,
    DynamicsStepResult,
    EmotionDynamicsState,
    MemoryDerivedSignals,
    TransitionAlert,
    derive_memory_signals,
)
from artificial_emotions.affect_safety import (
    AffectiveSafetyAudit,
    SafetyFinding,
    audit_affective_report,
)
from artificial_emotions.deepen import (
    EMOTION_SPECS,
    MAX_DEPTH,
    CopingTier,
    CopingTierSpec,
    DiscriminatingFirstStep,
    EmotionDeepeningResult,
    StructuredFalsifier,
    SubProbeSpec,
    deepen_emotion,
    deepen_family,
    list_deepened_emotions,
)
from artificial_emotions.emotional_core import (
    AffectiveInput,
    EmotionalLayerReport,
    EmotionRoleContribution,
    FamilyAssessment,
    SynergyCompound,
    assess_situation,
    curiosity_to_affective_input,
)
from artificial_emotions.emotional_evals import run_emotional_layer_eval
from artificial_emotions.emotions import (
    annotate_epistemic,
    elicit_helpers,
    emotion_catalog,
    emotion_pack,
    feel,
    list_epistemic_cues,
    mix_emotions,
)
from artificial_emotions.errors import CuriosityError
from artificial_emotions.families import FAMILY_ENGINES, list_families, run_family
from artificial_emotions.models import (
    CuriosityConfig,
    RankedQuestion,
    UnansweredQuestion,
    ValueProfile,
    get_profile,
    list_profile_names,
)
from artificial_emotions.pipeline import CuriosityEngine
from artificial_emotions.provoke import provoke

__version__ = "1.0.0"

__all__ = [
    "EMOTION_SPECS",
    "FAMILY_ENGINES",
    "MAX_DEPTH",
    "AffectiveDynamicsEngine",
    "AffectiveInput",
    "AffectiveSafetyAudit",
    "CopingTier",
    "CopingTierSpec",
    "CuriosityConfig",
    "CuriosityEngine",
    "CuriosityError",
    "DiscriminatingFirstStep",
    "DynamicsStepResult",
    "EmotionDeepeningResult",
    "EmotionDynamicsState",
    "EmotionRoleContribution",
    "EmotionalLayerReport",
    "FamilyAssessment",
    "MemoryDerivedSignals",
    "RankedQuestion",
    "SafetyFinding",
    "StructuredFalsifier",
    "SubProbeSpec",
    "SynergyCompound",
    "TransitionAlert",
    "UnansweredQuestion",
    "ValueProfile",
    "__version__",
    "annotate_epistemic",
    "assess_situation",
    "audit_affective_report",
    "curiosity_to_affective_input",
    "deepen_emotion",
    "deepen_family",
    "derive_memory_signals",
    "elicit_helpers",
    "emotion_catalog",
    "emotion_pack",
    "feel",
    "get_profile",
    "list_deepened_emotions",
    "list_epistemic_cues",
    "list_families",
    "list_profile_names",
    "mix_emotions",
    "provoke",
    "run_emotional_layer_eval",
    "run_family",
]
