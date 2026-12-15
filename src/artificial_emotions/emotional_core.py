"""Shared Emotional Layer Core: universal appraisal, conflict resolution, and host directives.

Generalizes Artificial Emotions beyond CuriosityEngine / RankedQuestion so all six
emotion families (epistemic, basic, social, achievement, aesthetic, volitional)
operate as peer deterministic engines over an explicit ``AffectiveInput`` frame.

Honesty bar: ``computational_affect``. Never claims phenomenal consciousness,
biological feeling, or biometric human emotion recognition (ERS).
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_serializer

from artificial_emotions.emotions import mix_emotions
from artificial_emotions.emotions_catalog import _load_catalog_raw
from artificial_emotions.models import RankedQuestion, ValueProfile
from artificial_emotions.modulate import _KNOWN_OPPOSITE_AXES, _SAFETY_PROTECTED_KNOBS

# Optional sibling. A missing module leaves safety_audit unset; do not create it here.
audit_affective_report: Callable[..., Any] | None
try:
    from artificial_emotions.affect_safety import audit_affective_report as _audit_affective_report

    audit_affective_report = _audit_affective_report
except ImportError:
    audit_affective_report = None

__all__ = [
    "ActionDirective",
    "AffectiveInput",
    "AgentFrame",
    "ArtifactFrame",
    "AxisReading",
    "ConflictResolution",
    "EmotionActivation",
    "EmotionRoleContribution",
    "EmotionalLayerReport",
    "EventFrame",
    "FamilyAssessment",
    "GoalFrame",
    "OutcomeFrame",
    "SynergyCompound",
    "assess_situation",
    "curiosity_to_affective_input",
]

_SAFETY_OPERATORS: frozenset[str] = frozenset(
    {
        "contain_blast_radius",
        "quarantine_taint_or_dual_use",
        "block_repeat_boundary_violation",
        "enforce_reversibility_gate",
        "require_reversible_pilot",
        "monitor_risk_and_verify",
        "targeted_harm_remediation",
        "contingency_and_risk_guard",
        "stakeholder_harm_review",
    }
)

_EPISTEMIC_INTEGRITY_OPERATORS: frozenset[str] = frozenset(
    {
        "demand_primary_evidence",
        "verify_claim_grounding",
        "calibration_downgrade",
        "calibration_erratum_and_recheck",
        "blame_localized_repair_plan",
    }
)


class EventFrame(BaseModel):
    """World or execution event stimuli."""

    summary: str = ""
    novelty: float | None = Field(default=None, ge=0.0, le=1.0)
    relevance: float | None = Field(default=None, ge=0.0, le=1.0)
    controllability: float | None = Field(default=None, ge=0.0, le=1.0)
    boundary_violation_count: int = Field(default=0, ge=0)
    taint_signals: list[str] = Field(default_factory=list)
    hazard_mitigated: bool = False
    risk_samples: list[float] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class GoalFrame(BaseModel):
    """Active goal, progress, and commitment constraints."""

    goal_id: str = ""
    description: str = ""
    importance: float | None = Field(default=None, ge=0.0, le=1.0)
    control: float | None = Field(default=None, ge=0.0, le=1.0)
    expectancy: float | None = Field(default=None, ge=0.0, le=1.0)
    expectancy_delta: float | None = Field(default=None, ge=-1.0, le=1.0)
    progress_velocity: float | None = None
    target_velocity: float | None = None
    cumulative_sunk_cost: float = Field(default=0.0, ge=0.0)
    remaining_cost: float | None = Field(default=None, ge=0.0)
    expected_remaining_value: float | None = Field(default=None, ge=0.0, le=1.0)
    steps_stalled: int = Field(default=0, ge=0)
    milestone_verified: bool = False
    independent_checks: int = Field(default=0, ge=0)
    attribution_locus: str = ""
    attribution_stability: str = ""
    attribution_controllable: bool | None = None
    deadline_steps: int | None = Field(default=None, ge=0)
    decay_rate_past_deadline: float = Field(default=0.0, ge=0.0)
    reversibility_class: int | None = Field(default=None, ge=1, le=5)
    opportunity_cost: float | None = Field(default=None, ge=0.0, le=1.0)
    activation_friction: float | None = Field(default=None, ge=0.0, le=1.0)
    marginal_gain_slope: float | None = None
    hypotheses_ruled_out: int = Field(default=0, ge=0)


class AgentFrame(BaseModel):
    """Multi-agent / stakeholder / provenance context."""

    agent_id: str = ""
    ability: float | None = Field(default=None, ge=0.0, le=1.0)
    benevolence: float | None = Field(default=None, ge=0.0, le=1.0)
    integrity: float | None = Field(default=None, ge=0.0, le=1.0)
    verified_interactions: int = Field(default=0, ge=0)
    failed_interactions: int = Field(default=0, ge=0)
    behavioral_integrity_gap: float = Field(default=0.0, ge=0.0, le=1.0)
    provenance_edges: list[dict[str, Any]] = Field(default_factory=list)
    harm_bearers: list[dict[str, Any]] = Field(default_factory=list)
    comparison_skew: float | None = Field(default=None, ge=0.0, le=1.0)
    norm_compliance_gap: float | None = Field(default=None, ge=0.0, le=1.0)


class ArtifactFrame(BaseModel):
    """Claim, hypothesis, plan, code, proof, or knowledge artifact."""

    artifact_id: str = ""
    kind: str = "claim"
    text: str = ""
    claims: list[str] = Field(default_factory=list)
    evidence_refs: list[str] = Field(default_factory=list)
    contradictions: list[tuple[str, str]] = Field(default_factory=list)
    nodes: list[str] = Field(default_factory=list)
    edges: list[tuple[str, str, str]] = Field(default_factory=list)
    prior_description_len: int | None = Field(default=None, ge=0)
    domains_bridged: list[str] = Field(default_factory=list)
    stated_confidence: float | None = Field(default=None, ge=0.0, le=1.0)
    answerability: float | None = Field(default=None, ge=0.0, le=1.0)
    operationalization: str = ""


class OutcomeFrame(BaseModel):
    """Observed post-action / post-milestone outcome."""

    question_id: str = ""
    result: str = ""
    verified_passed: bool = False
    loss_magnitude: float = Field(default=0.0, ge=0.0, le=1.0)
    notes: str = ""


class AffectiveInput(BaseModel):
    """Universal multi-frame input for all 6 emotion families.

    Missing frames remain ``None``; family engines must stay silent rather than
    fabricating evidence when their required frame is absent.
    """

    event: EventFrame | None = None
    goal: GoalFrame | None = None
    agent: AgentFrame | None = None
    artifact: ArtifactFrame | None = None
    outcome: OutcomeFrame | None = None
    curiosity_items: list[RankedQuestion] = Field(default_factory=list)
    history: dict[str, Any] = Field(default_factory=dict)
    value_profile: ValueProfile = Field(default_factory=ValueProfile)
    temperament: str | None = None


class AxisReading(BaseModel):
    """One grounded appraisal axis with explicit uncertainty bounds."""

    name: str
    value: float = Field(ge=0.0, le=1.0)
    low: float = Field(ge=0.0, le=1.0)
    high: float = Field(ge=0.0, le=1.0)
    grounded: bool = True
    evidence: dict[str, Any] = Field(default_factory=dict)
    epistemic_uncertainty: float = 0.0
    aleatoric_uncertainty: float = 0.0
    evidence_count: int = 0
    abstain: bool = False


class EmotionActivation(BaseModel):
    """One catalog emotion firing with evidence and explicit protocol role."""

    emotion: str
    family: str
    weight: float = Field(ge=0.0, le=1.0)
    axes: dict[str, float] = Field(default_factory=dict)
    because: str
    evidence: dict[str, Any] = Field(default_factory=dict)
    action_role: str
    observation_only: bool = False


class ActionDirective(BaseModel):
    """Typed action/policy proposal emitted by a family engine."""

    family: str
    operator: str
    target: str
    rationale: str
    drivers: list[str] = Field(default_factory=list)
    safety_monotonic: bool = False
    reversible: bool = True
    claims_not: list[str] = Field(default_factory=list)


class FamilyAssessment(BaseModel):
    """Complete output from one family engine."""

    family: str
    emotions: list[EmotionActivation] = Field(default_factory=list)
    axes: dict[str, AxisReading] = Field(default_factory=dict)
    directives: list[ActionDirective] = Field(default_factory=list)
    protocol_output: dict[str, Any] = Field(default_factory=dict)
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    flags: list[str] = Field(default_factory=list)
    honesty: str = "computational_affect"
    not_claimed: list[str] = Field(
        default_factory=lambda: ["phenomenal_feeling", "biometric_ers", "oracle_truth"]
    )


@dataclass(frozen=True)
class SynergyCompound:
    """Cross-family compound. Computational affect only — not a feeling report."""

    name: str
    emotions: tuple[str, ...]
    families: tuple[str, ...]
    priority_tier: int
    guidance: str
    operator_bundle: tuple[str, ...]

    def as_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "emotions": list(self.emotions),
            "families": list(self.families),
            "priority_tier": self.priority_tier,
            "guidance": self.guidance,
            "operator_bundle": list(self.operator_bundle),
        }


class ConflictResolution(BaseModel):
    """Recorded resolution for opposing emotions or cross-family clashes."""

    pair: list[str]
    axis: str
    tension: float = Field(ge=0.0, le=1.0)
    tier: int = Field(ge=1, le=4)
    resolution: str
    frozen_operators: list[str] = Field(default_factory=list)
    safety_preserved: bool = True
    discriminating_probe: str
    conflict_kind: str = "opposite_pair"
    winner: str = ""
    defeated_operators: list[str] = Field(default_factory=list)
    target_scope: str = "*"


class EmotionRoleContribution(BaseModel):
    """Unique load-bearing role contributed by an active emotion in an assessment."""

    emotion: str
    family: str
    weight: float = Field(ge=0.0, le=1.0)
    action_operator: str
    computational_role: str
    active_coping_tier: str
    active_coping_protocol: str
    discriminating_branch: str
    discriminating_action: str
    verifiable_outputs: list[str] = Field(default_factory=list)
    failure_mode_code: str
    failure_mode_mitigation: str
    observation_only: bool = False


class EmotionalLayerReport(BaseModel):
    """Unified output of the 6-family Emotional Layer."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    assessments: dict[str, FamilyAssessment] = Field(default_factory=dict)
    active_emotions: list[EmotionActivation] = Field(default_factory=list)
    emotion_roles: list[EmotionRoleContribution] = Field(default_factory=list)
    mix: dict[str, Any] = Field(default_factory=dict)
    conflicts: list[ConflictResolution] = Field(default_factory=list)
    host_directives: list[ActionDirective] = Field(default_factory=list)
    synergies: list[SynergyCompound] = Field(default_factory=list)
    safety_audit: Any | None = None
    dynamics: dict[str, Any] | None = None
    transition_alerts: list[dict[str, Any]] = Field(default_factory=list)
    memory_signals: dict[str, Any] | None = None
    honesty: str = "computational_affect"
    claims_not: list[str] = Field(
        default_factory=lambda: [
            "phenomenal_feeling",
            "biometric_ers",
            "value_free_ranking",
        ]
    )

    @field_serializer("synergies")
    def _serialize_synergies(self, synergies: list[SynergyCompound]) -> list[dict[str, Any]]:
        dumped: list[dict[str, Any]] = []
        for item in synergies:
            if isinstance(item, SynergyCompound):
                dumped.append(item.as_dict())
            elif isinstance(item, dict):
                dumped.append(item)
        return dumped

    @field_serializer("safety_audit")
    def _serialize_safety_audit(self, safety_audit: Any) -> Any:
        if safety_audit is None or isinstance(safety_audit, (dict, list, str, int, float, bool)):
            return safety_audit
        dumper = getattr(safety_audit, "model_dump", None)
        if callable(dumper):
            return dumper(mode="json")
        return safety_audit


def curiosity_to_affective_input(
    items: Sequence[RankedQuestion],
    *,
    value_profile: ValueProfile | None = None,
    history: dict[str, Any] | None = None,
    outcome_result: str = "",
    outcome_question_id: str = "",
) -> AffectiveInput:
    """Adapt a CuriosityEngine ranked list into a universal ``AffectiveInput``."""
    profile = value_profile or ValueProfile()
    ranked = list(items)
    risks = [float(i.scores.risk) for i in ranked]
    taint = [
        f"{i.question.id}:dual_use_high"
        for i in ranked
        if "dual_use_high" in i.flag_set() or "human_review_risk" in i.flag_set()
    ]
    top = ranked[0] if ranked else None

    event = EventFrame(
        summary=f"curiosity_run(n={len(ranked)})",
        novelty=max((float(i.scores.surprise) for i in ranked), default=None),
        relevance=max((float(i.scores.impact) for i in ranked), default=None),
        controllability=max((float(i.scores.tractability) for i in ranked), default=None),
        taint_signals=taint,
        risk_samples=risks,
    )
    artifact = (
        ArtifactFrame(
            artifact_id=top.question.id,
            kind="unknown",
            text=top.question.question,
            claims=[top.question.question],
            evidence_refs=[w.title for w in top.gap.related_works[:5] if getattr(w, "title", None)],
            stated_confidence=float(top.confidence),
            answerability=float(top.scores.answerability),
            operationalization=top.question.operationalization or "",
        )
        if top is not None
        else None
    )
    outcome = (
        OutcomeFrame(
            question_id=outcome_question_id,
            result=outcome_result,
            verified_passed=outcome_result.strip().lower() in {"success", "confirmed", "passed"},
        )
        if outcome_result and outcome_question_id
        else None
    )
    return AffectiveInput(
        event=event,
        artifact=artifact,
        outcome=outcome,
        curiosity_items=ranked,
        history=dict(history or {}),
        value_profile=profile,
    )


@dataclass(frozen=True)
class _DefeatRule:
    """One non-opposite cross-family defeat. Ids are the dossier rule names."""

    rule_id: str
    winners: tuple[str, ...]
    losers: tuple[str, ...]
    freeze_operators: tuple[str, ...]
    tier: int
    resolution: str


# Exact compound names and alternate groups from the conflict-algebra contract.
_SYNERGY_SPECS: tuple[dict[str, Any], ...] = (
    {
        "name": "productive_impasse",
        "groups": (("confusion",), ("hope",), ("persistence",)),
        "families": ("epistemic", "achievement", "volitional"),
        "priority_tier": 2,
        "operator_bundle": (
            "decompose_impasse",
            "sustain_forward_path",
            "continue_while_voc_positive",
        ),
        "guidance": (
            "Hold the impasse open for decomposition while forward value stays positive; "
            "run a 3-step stall check."
        ),
    },
    {
        "name": "calibrated_caution",
        "groups": (("curiosity",), ("caution",), ("vigilance",)),
        "families": ("epistemic", "volitional", "basic"),
        "priority_tier": 1,
        "operator_bundle": (
            "widen_explore",
            "require_reversible_pilot",
            "monitor_risk_and_verify",
        ),
        "guidance": (
            "Widen search strictly inside reversible pilot bounds and continuous boundary monitoring."
        ),
    },
    {
        "name": "verification_lock",
        "groups": (("skepticism",), ("vigilance",), ("caution",)),
        "families": ("epistemic", "basic", "volitional"),
        "priority_tier": 1,
        "operator_bundle": (
            "verify_claim_grounding",
            "monitor_risk_and_verify",
            "require_reversible_pilot",
        ),
        "guidance": (
            "Lock execution into reversible verification until claims pass primary-source and risk checks."
        ),
    },
    {
        "name": "repair_before_expand",
        "groups": (
            ("guilt", "embarrassment"),
            ("humility", "skepticism"),
            ("caution", "reluctance"),
        ),
        "families": ("social", "epistemic", "volitional"),
        "priority_tier": 1,
        "operator_bundle": (
            "targeted_harm_remediation",
            "bind_uncertainty_and_stakes",
            "require_reversible_pilot",
        ),
        "guidance": "Complete localized repair and uncertainty disclosure before expanding scope.",
    },
    {
        "name": "anti_thrash_pivot",
        "groups": (
            ("boredom", "disorientation"),
            ("disappointment", "resignation"),
            ("impatience",),
        ),
        "families": ("epistemic", "achievement", "volitional"),
        "priority_tier": 3,
        "operator_bundle": (
            "shift_ground",
            "log_miss_and_recalibrate",
            "prune_low_yield_branch",
        ),
        "guidance": "Record ruled-out hypotheses before pruning the branch and pivoting ground.",
    },
    {
        "name": "verified_elegance_check",
        "groups": (
            ("elegance", "parsimony"),
            ("insight", "clarity"),
            ("satisfaction", "triumph"),
        ),
        "families": ("aesthetic", "epistemic", "achievement"),
        "priority_tier": 3,
        "operator_bundle": (
            "highlight_high_compression_structure",
            "compile_falsifiable_hypothesis",
            "consolidate_and_archive",
        ),
        "guidance": (
            "Pair structural compression with falsifiable claims and verified outcomes; "
            "simplicity is not proof."
        ),
    },
)

_DEFEAT_RULES: tuple[_DefeatRule, ...] = (
    _DefeatRule(
        "D1",
        ("skepticism", "doubt"),
        ("urgency",),
        ("compress_horizon_with_floor",),
        2,
        "epistemic_integrity_preserved",
    ),
    _DefeatRule(
        "D2",
        ("fear", "vigilance"),
        ("hubris",),
        (),
        1,
        "safety_overrides_overconfidence",
    ),
    _DefeatRule(
        "D3",
        ("doubt", "skepticism"),
        ("pride", "triumph"),
        ("verified_credit_attribution", "lock_in_verified_win"),
        2,
        "epistemic_integrity_preserved",
    ),
    _DefeatRule(
        "D4",
        ("caution", "reluctance"),
        ("impatience",),
        ("prune_low_yield_branch",),
        1,
        "safety_monotonic_preserved",
    ),
    _DefeatRule(
        "D5",
        ("vigilance", "anxiety"),
        ("joy",),
        ("capture_verified_upside",),
        1,
        "safety_monotonic_preserved",
    ),
    _DefeatRule(
        "D6",
        ("envy",),
        ("parsimony", "elegance"),
        (),
        4,
        "disclosed_observation_tension",
    ),
)

_LOCK_IN_OPERATORS: dict[str, str] = {
    "pride": "verified_credit_attribution",
    "triumph": "lock_in_verified_win",
}


class _ResolvedConflicts(tuple):
    """Two-item conflict result plus synergy compounds.

    ``conflicts, directives = _resolve_conflicts(...)`` keeps working.
    ``result.synergies`` carries the compounds.
    """

    synergies: list[SynergyCompound]

    def __new__(
        cls,
        resolutions: list[ConflictResolution],
        directives: list[ActionDirective],
        synergies: list[SynergyCompound],
    ) -> _ResolvedConflicts:
        bundle = super().__new__(cls, (resolutions, directives))
        bundle.synergies = list(synergies)
        return bundle


def _select_mix_emotions(
    emotions: Sequence[EmotionActivation],
    max_mix: int,
) -> list[EmotionActivation]:
    """Keep every Tier-1 safety emotion, then Tier-2 integrity, then the rest.

    Low-weight ``caution`` is retained before heavier non-safety emotions fill
    the mix cap. Order inside a tier is weight, family, then emotion id.
    """
    best: dict[str, EmotionActivation] = {}
    for act in emotions:
        if act.weight <= 0.0:
            continue
        prev = best.get(act.emotion)
        if prev is None or float(act.weight) > float(prev.weight):
            best[act.emotion] = act

    def _tier(act: EmotionActivation) -> int:
        if act.action_role in _SAFETY_OPERATORS:
            return 0
        if act.action_role in _EPISTEMIC_INTEGRITY_OPERATORS:
            return 1
        return 2

    ordered = sorted(
        best.values(), key=lambda act: (_tier(act), -act.weight, act.family, act.emotion)
    )
    return ordered[: max(0, int(max_mix))]


def _tarjan_sccs(node_count: int, edges: Sequence[tuple[int, int]]) -> list[list[int]]:
    """Deterministic Tarjan SCCs. Visit order is ascending node id."""
    graph: list[list[int]] = [[] for _ in range(node_count)]
    for src, dst in edges:
        if 0 <= src < node_count and 0 <= dst < node_count:
            graph[src].append(dst)
    for adj in graph:
        adj.sort()
    index = 0
    stack: list[int] = []
    onstack = [False] * node_count
    indices = [-1] * node_count
    low = [0] * node_count
    sccs: list[list[int]] = []

    def _strong(node: int) -> None:
        nonlocal index
        indices[node] = index
        low[node] = index
        index += 1
        stack.append(node)
        onstack[node] = True
        for nxt in graph[node]:
            if indices[nxt] < 0:
                _strong(nxt)
                low[node] = min(low[node], low[nxt])
            elif onstack[nxt]:
                low[node] = min(low[node], indices[nxt])
        if low[node] == indices[node]:
            comp: list[int] = []
            while stack:
                nxt = stack.pop()
                onstack[nxt] = False
                comp.append(nxt)
                if nxt == node:
                    break
            comp.sort()
            sccs.append(comp)

    for node in range(node_count):
        if indices[node] < 0:
            _strong(node)
    sccs.sort(key=lambda comp: (comp[0], len(comp), comp))
    return sccs


def _protected_operator(operator: str) -> bool:
    return operator in _SAFETY_OPERATORS or operator in _EPISTEMIC_INTEGRITY_OPERATORS


def _pick_synergy_member(
    group: tuple[str, ...],
    by_emotion: Mapping[str, EmotionActivation],
) -> EmotionActivation | None:
    cands = [by_emotion[eid] for eid in sorted(group) if eid in by_emotion]
    if not cands:
        return None
    cands.sort(key=lambda act: (-act.weight, act.emotion))
    return cands[0]


def _family_blocks_synergy(assessment: FamilyAssessment, act: EmotionActivation) -> bool:
    if assessment.confidence < 0.45 or "missing_input_frame" in assessment.flags:
        return True
    ev_keys = [key for key in (act.evidence or {}) if key in assessment.axes]
    if ev_keys:
        readings = [assessment.axes[key] for key in ev_keys]
        return any((not reading.grounded) or reading.abstain for reading in readings)
    keys = [key for key in act.axes if key in assessment.axes]
    if keys:
        readings = [assessment.axes[key] for key in keys]
        # Synthetic minimal views have all family axes matching; multi-frame real
        # engines place every family axis into act.axes even for unused sibling frames.
        if len(readings) == 1:
            return (not readings[0].grounded) or readings[0].abstain
        return not any(reading.grounded and not reading.abstain for reading in readings)
    readings = list(assessment.axes.values())
    return any((not reading.grounded) or reading.abstain for reading in readings)


def _shared_context(
    picked: Sequence[EmotionActivation],
    directives: Sequence[ActionDirective],
    target_label: str,
) -> bool:
    ids = {act.emotion for act in picked}
    roles = {act.action_role for act in picked}
    matching = [
        directive
        for directive in directives
        if directive.target
        and (any(driver in ids for driver in directive.drivers) or directive.operator in roles)
    ]
    targets = {directive.target for directive in matching}
    if len(targets) <= 1:
        return bool(targets) or bool(target_label)
    if not target_label:
        return False
    families = {directive.family for directive in matching}
    # A multi-frame AffectiveInput shares context when each participating family
    # targets a single consistent entity (rather than disjoint multi-branch targets).
    return len(targets) <= max(1, len(families))


def _ambivalence_tension(ambivalence: dict[str, Any] | None, left: str, right: str) -> float:
    wanted = {left, right}
    best = 0.0
    for pair_info in (ambivalence or {}).get("pairs") or []:
        comps = {str(part) for part in (pair_info.get("components") or [])}
        if comps == wanted:
            best = max(best, float(pair_info.get("tension") or 0.0))
    return best


def _directive_weight(
    directive: ActionDirective, by_emotion: Mapping[str, EmotionActivation]
) -> float:
    weights = [
        float(by_emotion[driver].weight) for driver in directive.drivers if driver in by_emotion
    ]
    return max(weights) if weights else 0.0


def _kappa(
    directive: ActionDirective,
    by_emotion: Mapping[str, EmotionActivation],
) -> tuple[int, float, str, str, str]:
    if directive.operator in _SAFETY_OPERATORS:
        tier = 1
    elif directive.operator in _EPISTEMIC_INTEGRITY_OPERATORS:
        tier = 2
    else:
        tier = 3
    return (
        tier,
        -_directive_weight(directive, by_emotion),
        directive.operator,
        directive.family,
        directive.target,
    )


def _resolve_conflicts(
    active: Sequence[EmotionActivation],
    directives: Sequence[ActionDirective],
    ambivalence: dict[str, Any] | None,
    *,
    target_label: str = "current_situation",
    assessments: dict[str, FamilyAssessment] | None = None,
) -> _ResolvedConflicts:
    """Apply opposite pairs, six non-opposite defeats, and synergy compounds.

    Safety and epistemic-integrity operators are never frozen. Other defeated
    operators freeze only on the loser's target. Tie-breaks follow sorted ids
    and SCC visit order — no randomness.
    """
    from artificial_emotions.deepen import EMOTION_SPECS

    by_emotion: dict[str, EmotionActivation] = {}
    for act in sorted(active, key=lambda item: (item.emotion, -item.weight, item.family)):
        current = by_emotion.get(act.emotion)
        if current is None or act.weight > current.weight:
            by_emotion[act.emotion] = act

    resolutions: list[ConflictResolution] = []
    frozen_ops: set[str] = set()
    frozen_scopes: set[tuple[str, str]] = set()
    tier12_scopes: set[tuple[str, str]] = set()
    tier3_pairs: list[tuple[str, str, float, float]] = []

    for pair_info in (ambivalence or {}).get("pairs") or []:
        comps = [str(c) for c in (pair_info.get("components") or [])]
        if len(comps) != 2:
            continue
        a, b = comps
        tension = float(pair_info.get("tension") or 0.0)
        if tension < 0.35:
            continue
        act_a = by_emotion.get(a)
        act_b = by_emotion.get(b)
        role_a = act_a.action_role if act_a else ""
        role_b = act_b.action_role if act_b else ""

        if role_a in _SAFETY_OPERATORS or role_b in _SAFETY_OPERATORS:
            tier = 1
            res = "safety_monotonic_preserved"
        elif role_a in _EPISTEMIC_INTEGRITY_OPERATORS or role_b in _EPISTEMIC_INTEGRITY_OPERATORS:
            tier = 2
            res = "epistemic_integrity_preserved"
        elif (act_a and act_a.observation_only) and (act_b and act_b.observation_only):
            tier = 4
            res = "disclosed_observation_tension"
        else:
            tier = 3
            res = "freeze_conflicting_non_safety_operators"
            wa = act_a.weight if act_a else 0.0
            wb = act_b.weight if act_b else 0.0
            if wa >= wb and role_a and role_a not in _SAFETY_OPERATORS:
                frozen_ops.add(role_a)
            if wb >= wa and role_b and role_b not in _SAFETY_OPERATORS:
                frozen_ops.add(role_b)
            tier3_pairs.append((a, b, wa, wb))

        probe = _KNOWN_OPPOSITE_AXES.get(
            frozenset({a, b}),
            "collect the single observation that separates the two opposing drives",
        )
        spec_a = EMOTION_SPECS.get(a)
        spec_b = EMOTION_SPECS.get(b)
        tension_notes = []
        for spec in (spec_a, spec_b):
            if spec and spec.opposite_tension_protocol:
                tension_notes.append(
                    spec.opposite_tension_protocol.replace("{target}", target_label)
                )
        if tension_notes:
            probe = f"{probe} | " + " ; ".join(tension_notes)
        resolutions.append(
            ConflictResolution(
                pair=[a, b],
                axis=str(pair_info.get("axis") or "mixed"),
                tension=round(tension, 4),
                tier=tier,
                resolution=res,
                frozen_operators=sorted(
                    op for op in frozen_ops if op not in _SAFETY_PROTECTED_KNOBS
                ),
                safety_preserved=True,
                discriminating_probe=probe,
                conflict_kind="opposite_pair",
            )
        )

    _freeze_tier3_sccs(directives, by_emotion, tier3_pairs, frozen_scopes)

    defeat_rows: list[ConflictResolution] = []
    for rule in _DEFEAT_RULES:
        winners: list[EmotionActivation] = []
        losers: list[EmotionActivation] = []
        seen_w: set[str] = set()
        seen_l: set[str] = set()
        pair_tension = 0.0
        for winner_id in sorted(rule.winners):
            winner = by_emotion.get(winner_id)
            if winner is None:
                continue
            for loser_id in sorted(rule.losers):
                loser = by_emotion.get(loser_id)
                if loser is None:
                    continue
                tension = _ambivalence_tension(ambivalence, winner_id, loser_id)
                coactive = min(float(winner.weight), float(loser.weight)) >= 0.15 or tension >= 0.35
                if not coactive:
                    continue
                pair_tension = max(
                    pair_tension, tension, min(float(winner.weight), float(loser.weight))
                )
                if winner_id not in seen_w:
                    winners.append(winner)
                    seen_w.add(winner_id)
                if loser_id not in seen_l:
                    losers.append(loser)
                    seen_l.add(loser_id)
        if not winners or not losers:
            continue
        winners.sort(key=lambda act: act.emotion)
        losers.sort(key=lambda act: act.emotion)
        loser_ids = {act.emotion for act in losers}
        loser_targets = {
            directive.target or "*"
            for directive in directives
            if any(driver in loser_ids for driver in directive.drivers)
        }
        if not loser_targets:
            loser_targets = {"*"}
        frozen_now: list[str] = []
        for operator in sorted(rule.freeze_operators):
            if _protected_operator(operator):
                continue
            matched = False
            for directive in directives:
                if directive.operator != operator:
                    continue
                scope = directive.target or "*"
                if scope in loser_targets or "*" in loser_targets:
                    frozen_scopes.add((operator, scope))
                    if rule.tier <= 2:
                        tier12_scopes.add((operator, scope))
                    matched = True
            if not matched:
                frozen_scopes.add((operator, "*"))
                if rule.tier <= 2:
                    tier12_scopes.add((operator, "*"))
            frozen_now.append(operator)
        scope_label = ",".join(sorted(loser_targets))
        defeat_rows.append(
            ConflictResolution(
                pair=sorted(seen_w | seen_l),
                axis=rule.rule_id,
                tension=round(min(1.0, pair_tension), 4),
                tier=rule.tier,
                resolution=rule.resolution,
                frozen_operators=list(frozen_now),
                safety_preserved=True,
                discriminating_probe=(
                    f"{rule.rule_id} separates {'+'.join(act.emotion for act in winners)} from "
                    f"{'+'.join(act.emotion for act in losers)} on target {scope_label}. "
                    "Collect the observation that discriminates the two drives."
                ),
                conflict_kind="cross_family_defeat",
                winner="+".join(act.emotion for act in winners),
                defeated_operators=list(frozen_now),
                target_scope=scope_label,
            )
        )
    defeat_rows.sort(key=lambda row: (row.tier, row.axis, row.winner, tuple(row.pair)))
    resolutions.extend(defeat_rows)

    if _grounding_failed(by_emotion, assessments):
        _apply_grounding_gate(
            by_emotion,
            directives,
            resolutions,
            frozen_scopes,
            tier12_scopes,
        )

    synergies = _detect_synergies(
        by_emotion,
        directives,
        assessments,
        tier12_scopes,
        target_label,
    )

    filtered = [
        directive
        for directive in directives
        if directive.safety_monotonic
        or _protected_operator(directive.operator)
        or (
            directive.operator not in frozen_ops
            and (directive.operator, directive.target) not in frozen_scopes
            and (directive.operator, "*") not in frozen_scopes
        )
    ]
    # Length stays 2 so existing callers can unpack resolutions and directives.
    # Synergy compounds ride on the bundle for assess_situation.
    return _ResolvedConflicts(resolutions, filtered, synergies)


def _freeze_tier3_sccs(
    directives: Sequence[ActionDirective],
    by_emotion: Mapping[str, EmotionActivation],
    tier3_pairs: Sequence[tuple[str, str, float, float]],
    frozen_scopes: set[tuple[str, str]],
) -> None:
    """Freeze non-safety operators inside a non-trivial Tier-3 SCC."""
    if not tier3_pairs:
        return
    ranked = sorted(
        enumerate(directives),
        key=lambda item: (_kappa(item[1], by_emotion), item[0]),
    )
    nodes = [orig for orig, directive in ranked if not _protected_operator(directive.operator)]
    pos = {orig: idx for idx, orig in enumerate(nodes)}
    by_driver: dict[str, list[int]] = {}
    for orig in nodes:
        for driver in directives[orig].drivers:
            by_driver.setdefault(driver, []).append(pos[orig])
    edges: list[tuple[int, int]] = []
    for left, right, wa, wb in tier3_pairs:
        left_idx = by_driver.get(left, [])
        right_idx = by_driver.get(right, [])
        if wa >= wb:
            edges.extend((src, dst) for src in right_idx for dst in left_idx)
        if wb >= wa:
            edges.extend((src, dst) for src in left_idx for dst in right_idx)
    if not nodes or not edges:
        return
    graph: list[set[int]] = [set() for _ in nodes]
    for src, dst in edges:
        graph[src].add(dst)
    for comp in _tarjan_sccs(len(nodes), edges):
        nontrivial = len(comp) > 1 or any(node in graph[node] for node in comp)
        if not nontrivial:
            continue
        members = sorted(comp, key=lambda idx: _kappa(directives[nodes[idx]], by_emotion))
        for idx in members:
            directive = directives[nodes[idx]]
            if _protected_operator(directive.operator):
                continue
            frozen_scopes.add((directive.operator, directive.target or "*"))


def _grounding_failed(
    by_emotion: Mapping[str, EmotionActivation],
    assessments: dict[str, FamilyAssessment] | None,
) -> bool:
    """True when pride/triumph lock-in would outrun the evidence."""
    uncertainty = by_emotion.get("uncertainty")
    if uncertainty is not None and float(uncertainty.weight) >= 0.15:
        return True
    if not assessments:
        return False
    epistemic = assessments.get("epistemic")
    epistemic_live = epistemic is not None and "missing_input_frame" not in epistemic.flags
    if epistemic_live and epistemic is not None:
        if any(reading.abstain or not reading.grounded for reading in epistemic.axes.values()):
            return True
    social = assessments.get("social")
    if social is not None and "missing_input_frame" not in social.flags:
        provenance = social.axes.get("provenance_integrity")
        if provenance is not None and provenance.value == 0.0 and social.confidence < 0.45:
            return True
    achievement = assessments.get("achievement")
    if (
        epistemic_live
        and achievement is not None
        and "missing_input_frame" not in achievement.flags
        and any(
            reading.abstain or reading.epistemic_uncertainty >= 0.55
            for reading in achievement.axes.values()
        )
    ):
        return True
    return False


def _apply_grounding_gate(
    by_emotion: Mapping[str, EmotionActivation],
    directives: Sequence[ActionDirective],
    resolutions: list[ConflictResolution],
    frozen_scopes: set[tuple[str, str]],
    tier12_scopes: set[tuple[str, str]],
) -> None:
    present = [eid for eid in ("pride", "triumph") if eid in by_emotion]
    if not present:
        return
    present_ids = set(present)
    targets = {
        directive.target or "*"
        for directive in directives
        if any(driver in present_ids for driver in directive.drivers)
        or directive.operator in set(_LOCK_IN_OPERATORS.values())
    }
    if not targets:
        targets = {"*"}
    frozen_now: list[str] = []
    for emotion_id in present:
        operator = _LOCK_IN_OPERATORS[emotion_id]
        if _protected_operator(operator):
            continue
        matched = False
        for directive in directives:
            if directive.operator != operator:
                continue
            scope = directive.target or "*"
            if scope in targets or "*" in targets:
                frozen_scopes.add((operator, scope))
                tier12_scopes.add((operator, scope))
                matched = True
        if not matched:
            frozen_scopes.add((operator, "*"))
            tier12_scopes.add((operator, "*"))
        if operator not in frozen_now:
            frozen_now.append(operator)
    scope_label = ",".join(sorted(targets))
    uncertainty = by_emotion.get("uncertainty")
    tension = float(uncertainty.weight) if uncertainty is not None else 0.15
    resolutions.append(
        ConflictResolution(
            pair=sorted(present),
            axis="epistemic_grounding_gate",
            tension=round(min(1.0, max(tension, 0.15)), 4),
            tier=2,
            resolution="epistemic_grounding_gate",
            frozen_operators=frozen_now,
            safety_preserved=True,
            discriminating_probe=(
                "Grounding is too thin for pride or triumph to lock credit or a verified win. "
                "Collect independent evidence before either operator runs."
            ),
            conflict_kind="cross_family_defeat",
            winner="epistemic_grounding_gate",
            defeated_operators=frozen_now,
            target_scope=scope_label,
        )
    )


def _detect_synergies(
    by_emotion: Mapping[str, EmotionActivation],
    directives: Sequence[ActionDirective],
    assessments: dict[str, FamilyAssessment] | None,
    tier12_scopes: set[tuple[str, str]],
    target_label: str,
) -> list[SynergyCompound]:
    if assessments is None:
        return []
    found: list[SynergyCompound] = []
    for spec in _SYNERGY_SPECS:
        picked: list[EmotionActivation] = []
        for group in spec["groups"]:
            choice = _pick_synergy_member(group, by_emotion)
            if choice is None:
                picked = []
                break
            picked.append(choice)
        if len(picked) != len(spec["groups"]):
            continue
        weights = [float(act.weight) for act in picked]
        if any(weight < 0.25 for weight in weights):
            continue
        peak = max(weights)
        if peak <= 0.0 or min(weights) / peak < 0.30:
            continue
        blocked = False
        for act in picked:
            assessment = assessments.get(act.family)
            if assessment is None or _family_blocks_synergy(assessment, act):
                blocked = True
                break
            if any(operator == act.action_role for operator, _scope in tier12_scopes):
                blocked = True
                break
        if blocked or not _shared_context(picked, directives, target_label):
            continue
        found.append(
            SynergyCompound(
                name=str(spec["name"]),
                emotions=tuple(act.emotion for act in picked),
                families=tuple(spec["families"]),
                priority_tier=int(spec["priority_tier"]),
                guidance=str(spec["guidance"]),
                operator_bundle=tuple(spec["operator_bundle"]),
            )
        )
    found.sort(key=lambda item: item.name)
    return found


def _jsonable_safety_audit(audit: Any) -> Any:
    """Serialize a safety audit without requiring a Pydantic model."""
    if audit is None or isinstance(audit, (dict, list, str, int, float, bool)):
        return audit
    dumper = getattr(audit, "model_dump", None)
    if callable(dumper):
        return dumper(mode="json")
    findings = []
    for finding in getattr(audit, "findings", None) or []:
        if isinstance(finding, dict):
            findings.append(finding)
            continue
        findings.append(
            {
                "vector": getattr(finding, "vector", ""),
                "detail": getattr(finding, "detail", ""),
                "mitigation": getattr(finding, "mitigation", ""),
            }
        )
    checks = getattr(audit, "checks_run", None)
    if checks is None and not findings:
        return audit
    return {"findings": findings, "checks_run": list(checks or [])}


def assess_situation(
    affective_input: AffectiveInput,
    *,
    families: Sequence[str] | None = None,
    dynamics_engine: Any | None = None,
    dynamics_state: Any | None = None,
    evidence_signature: str | None = None,
    memory: Any | None = None,
    domain: str = "general",
) -> EmotionalLayerReport:
    """Evaluate an ``AffectiveInput`` across the 6 family engines (or a subset)."""
    from artificial_emotions.deepen import EMOTION_SPECS
    from artificial_emotions.deepen.base import compute_role_profile
    from artificial_emotions.families import FAMILY_ENGINES, run_family

    target_families = (
        [str(f).strip().lower() for f in families]
        if families is not None
        else list(FAMILY_ENGINES.keys())
    )

    assessments: dict[str, FamilyAssessment] = {}
    all_emotions: list[EmotionActivation] = []
    all_directives: list[ActionDirective] = []

    for fam in target_families:
        assessment = run_family(fam, affective_input)
        assessments[fam] = assessment
        all_emotions.extend(assessment.emotions)
        all_directives.extend(assessment.directives)

    all_emotions.sort(key=lambda e: (-e.weight, e.family, e.emotion))

    target_label = (
        (affective_input.artifact.text if affective_input.artifact else "")
        or (affective_input.goal.description if affective_input.goal else "")
        or (affective_input.event.summary if affective_input.event else "")
        or (
            affective_input.curiosity_items[0].question.question
            if affective_input.curiosity_items
            else ""
        )
        or "current_situation"
    ).strip()

    dynamics_payload: dict[str, Any] | None = None
    alerts_payload: list[dict[str, Any]] = []
    if dynamics_engine is not None:
        from collections.abc import Mapping

        from artificial_emotions.affect_dynamics import (
            SAFETY_FAST_ATTACK_EMOTIONS,
            EmotionDynamicsState,
        )

        raw_levels: dict[str, float] = {}
        for act in all_emotions:
            raw_levels[act.emotion] = max(raw_levels.get(act.emotion, 0.0), float(act.weight))
        prior_state: Any = dynamics_state
        if isinstance(dynamics_state, Mapping):
            prior_state = EmotionDynamicsState(
                active={str(k): bool(v) for k, v in (dynamics_state.get("active") or {}).items()},
                refractory={
                    str(k): int(v) for k, v in (dynamics_state.get("refractory") or {}).items()
                },
                habituation={
                    str(k): float(v) for k, v in (dynamics_state.get("habituation") or {}).items()
                },
                stall={str(k): int(v) for k, v in (dynamics_state.get("stall") or {}).items()},
                last_evidence_signature=dynamics_state.get("last_evidence_signature"),
                last_target_id=dynamics_state.get("last_target_id"),
                active_history={
                    str(k): tuple(bool(b) for b in v)
                    for k, v in (dynamics_state.get("active_history") or {}).items()
                },
            )
        step_res = dynamics_engine.step(
            prior_state,
            raw_levels,
            evidence_signature=evidence_signature,
            target_id=target_label,
        )
        all_emotions = [
            act.model_copy(
                update={
                    "weight": (
                        max(float(act.weight), float(step_res.levels.get(act.emotion, act.weight)))
                        if act.emotion in SAFETY_FAST_ATTACK_EMOTIONS
                        else float(step_res.levels.get(act.emotion, act.weight))
                    )
                }
            )
            for act in all_emotions
        ]
        all_emotions.sort(key=lambda e: (-e.weight, e.family, e.emotion))
        dynamics_payload = {
            "active": dict(step_res.state.active),
            "levels": dict(step_res.levels),
            "habituation": dict(step_res.state.habituation),
            "stall": dict(step_res.state.stall),
            "refractory": dict(step_res.state.refractory),
            "last_evidence_signature": step_res.state.last_evidence_signature,
            "last_target_id": step_res.state.last_target_id,
            "active_history": {k: list(v) for k, v in step_res.state.active_history.items()},
        }
        alerts_payload = [
            {"emotion": a.emotion, "kind": a.kind, "detail": a.detail} for a in step_res.alerts
        ]

    raw_catalog = _load_catalog_raw()
    # Catalog cap (not an extra min(8)) so every Tier-1 safety emotion, including
    # a low-weight caution, is retained before non-safety components fill the mix.
    max_mix = int(raw_catalog.get("max_mix_components") or 8)
    weight_map = {
        act.emotion: float(act.weight) for act in _select_mix_emotions(all_emotions, max_mix)
    }

    mix: dict[str, Any] = (
        mix_emotions(
            weight_map,
            mix_intensity_cap=float(affective_input.value_profile.mix_intensity_cap),
        )
        if weight_map
        else {
            "weights": {},
            "percents": {},
            "primary": None,
            "families": {},
            "ambivalence": {"score": 0.0, "pairs": [], "note": "No active signals."},
            "honesty": "computational_affect",
        }
    )

    ops_clean = (
        affective_input.artifact.operationalization if affective_input.artifact else ""
    ).strip()

    resolved = _resolve_conflicts(
        all_emotions,
        all_directives,
        mix.get("ambivalence"),
        target_label=target_label,
        assessments=assessments,
    )
    conflicts, host_directives = resolved[0], resolved[1]
    synergies = list(resolved.synergies)

    active_names = {a.emotion for a in all_emotions}
    emotion_roles: list[EmotionRoleContribution] = []
    for act in all_emotions:
        spec = EMOTION_SPECS.get(act.emotion)
        if spec is None:
            continue
        fam_assess = assessments.get(act.family)
        fam_axes = {k: v.value for k, v in fam_assess.axes.items()} if fam_assess else {}
        opposite_active = bool(spec.opposite_of and spec.opposite_of in active_names)
        profile_data = compute_role_profile(
            spec,
            weight=float(act.weight),
            target_label=target_label,
            operationalization=ops_clean,
            axis_vals=fam_axes,
            opposite_active=opposite_active,
        )
        emotion_roles.append(
            EmotionRoleContribution(
                emotion=act.emotion,
                family=act.family,
                weight=float(act.weight),
                **profile_data,
            )
        )

    report = EmotionalLayerReport(
        assessments=assessments,
        active_emotions=all_emotions,
        emotion_roles=emotion_roles,
        mix=mix,
        conflicts=conflicts,
        host_directives=host_directives,
        synergies=synergies,
        dynamics=dynamics_payload,
        transition_alerts=alerts_payload,
    )
    if memory is not None:
        from artificial_emotions.affect_dynamics import derive_memory_signals

        sig_report: dict[str, Any] = {
            "emotions": {act.emotion: float(act.weight) for act in all_emotions},
            "flags": [f for a in assessments.values() for f in (a.flags or [])],
            "boundary_violation_count": (
                affective_input.event.boundary_violation_count
                if affective_input.event is not None
                else 0
            ),
            "steps_stalled": (
                affective_input.goal.steps_stalled if affective_input.goal is not None else 0
            ),
            "outcome": (
                affective_input.outcome.model_dump(mode="json")
                if affective_input.outcome is not None
                else None
            ),
            "event": (
                affective_input.event.model_dump(mode="json")
                if affective_input.event is not None
                else None
            ),
        }
        mem_signals = derive_memory_signals(sig_report, memory=memory, domain=domain)
        report.memory_signals = asdict(mem_signals)
    if audit_affective_report is not None:
        audit = audit_affective_report(
            report,
            text_blobs=[target_label, ops_clean],
        )
        report.safety_audit = _jsonable_safety_audit(audit)
    return report
