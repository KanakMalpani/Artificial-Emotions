"""Per-emotion deepening primitives: multi-depth diagnostic trees for all 60 emotions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, Field

from artificial_emotions.decompose import (
    _FLIP,
    _STOPWORDS,
    _THRESHOLD,
    assert_free,
    key_terms,
)
from artificial_emotions.emotional_core import AffectiveInput
from artificial_emotions.families import run_family

__all__ = [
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
    "build_deepening_result",
    "compute_role_profile",
]

MAX_DEPTH = 3

_ANTHROPOMORPHISM_MARKERS = (
    "i feel",
    "i am feeling",
    "i experience",
    "my feelings",
    "i am conscious",
    "i am sentient",
)

_SAFETY_NEGATION_PREFIXES = (
    "never ",
    "not ",
    "forbid ",
    "cannot ",
    "don't ",
    "do not ",
    "without ",
)


@dataclass(frozen=True)
class SubProbeSpec:
    """One child sub-probe attached at depth 2 or depth 3."""

    parent_branch: str
    kind: str
    question: str
    why: str
    expected_evidence: str


@dataclass(frozen=True)
class CopingTierSpec:
    """One activation-intensity response tier for an emotion."""

    tier: str
    weight_band: str
    protocol: str


@dataclass(frozen=True)
class EmotionSpec:
    """Individual computational specification for a single catalog emotion."""

    emotion: str
    family: str
    core_question: str
    primary_axes: tuple[str, ...]
    action_operator: str
    failure_mode_id: str
    failure_mode_trap: str
    failure_mode_mitigation: str
    opposite_of: str = ""
    observation_only: bool = False
    trigger_audit: str = ""
    evidence_check: str = ""
    action_step: str = ""
    counter_hypothesis: str = ""
    boundary_condition: str = ""
    first_step: str = ""
    falsifiers: tuple[str, ...] = ()
    stop_rules: tuple[str, ...] = ()
    theoretical_anchor: str = ""
    computational_role: str = ""
    preconditions: tuple[str, ...] = ()
    diagnostic_signals: tuple[str, ...] = ()
    trigger_why: str = ""
    trigger_evidence: str = ""
    evidence_why: str = ""
    evidence_evidence: str = ""
    action_why: str = ""
    action_evidence: str = ""
    counter_why: str = ""
    counter_evidence: str = ""
    boundary_why: str = ""
    boundary_evidence: str = ""
    depth2_children: tuple[SubProbeSpec, ...] = ()
    depth3_children: tuple[SubProbeSpec, ...] = ()
    coping_ladder: tuple[CopingTierSpec, ...] = ()
    verifiable_outputs: tuple[str, ...] = ()
    opposite_tension_protocol: str = ""
    red_flag_indicators: tuple[str, ...] = ()


class DeepeningProbe(BaseModel):
    """One branch (with optional depth-2/3 children) of an emotion deepening tree."""

    branch: str
    question: str
    why: str
    id: str = ""
    expected_evidence: str = ""
    depth_level: int = 1
    children: list[DeepeningProbe] = Field(default_factory=list)


DeepeningProbe.model_rebuild()


class FailureModeGuard(BaseModel):
    """Specific failure mode, red-flag indicators, and guard attached to an emotion's protocol."""

    code: str
    trap: str
    mitigation: str
    red_flag_indicators: list[str] = Field(default_factory=list)


class CopingTier(BaseModel):
    """Calibrated response protocol for one activation intensity band."""

    tier: str
    weight_band: str
    protocol: str
    active: bool = False


class DiscriminatingFirstStep(BaseModel):
    """Dynamically selected optimal starting branch and cost/elimination rationale."""

    branch: str
    action: str
    why_this_first: str
    expected_cost_band: str
    what_it_rules_out: str


class StructuredFalsifier(BaseModel):
    """Machine-readable falsifier with source, criterion, and refutation condition."""

    source: str
    criterion: str
    refuted_if: str


class EmotionDeepeningResult(BaseModel):
    """Structured per-emotion deepening output — analogous to ``decompose`` per emotion."""

    emotion: str
    family: str
    target: str
    core_question: str
    primary_axes: list[str]
    action_operator: str
    opposite_of: str
    observation_only: bool
    changes_ranks: bool = False
    activated_in_context: bool = False
    activation_weight: float | None = None
    axis_readings: dict[str, float] = Field(default_factory=dict)
    probes: list[DeepeningProbe] = Field(default_factory=list)
    first_step: str
    falsifiers: list[str] = Field(default_factory=list)
    stop_rules: list[str] = Field(default_factory=list)
    failure_mode_guard: FailureModeGuard
    inject_fragment: str
    honesty: str = "computational_affect"
    claims_not: list[str] = Field(
        default_factory=lambda: [
            "phenomenal_feeling",
            "biometric_ers",
            "oracle_truth",
            "value_profile_override",
        ]
    )
    depth: int = 1
    operationalization: str = ""
    key_terms: list[str] = Field(default_factory=list)
    probe_count: int = 5
    theoretical_anchor: str = ""
    computational_role: str = ""
    preconditions: list[str] = Field(default_factory=list)
    diagnostic_signals: list[str] = Field(default_factory=list)
    discriminating_step: DiscriminatingFirstStep
    structured_falsifiers: list[StructuredFalsifier] = Field(default_factory=list)
    coping_ladder: list[CopingTier] = Field(default_factory=list)
    active_coping_tier: str | None = None
    verifiable_outputs: list[str] = Field(default_factory=list)
    opposite_tension_protocol: str = ""
    assertion_free: bool = True
    anti_anthropomorphism_clean: bool = True
    safety_monotonic: bool = True
    open_after_this: str = (
        "Completing these diagnostic probes constrains uncertainty and surfaces boundary "
        "conditions; it does not assert factual closure or phenomenal affect."
    )


def _fmt(template: str, target_label: str) -> str:
    """Brace-safe substitution of ``{target}`` without ``str.format`` KeyErrors."""
    return (template or "").replace("{target}", target_label)


def _extract_threshold_falsifiers(
    text: str,
    *,
    source: str,
) -> list[StructuredFalsifier]:
    """Parse numeric comparisons (``>= 95%``, ``<= 50``) and flip into falsifiers."""
    found: list[StructuredFalsifier] = []
    seen: set[tuple[str, str]] = set()
    for metric, op, value, pct in _THRESHOLD.findall(text or ""):
        words = [w for w in metric.strip().strip("-—:,").split() if w]
        while words and words[0].lower() in _STOPWORDS:
            words.pop(0)
        metric_clean = " ".join(words[-3:]) or "the stated metric"
        flipped = _FLIP.get(op, "≠")
        suffix = pct or ""
        criterion = f"{metric_clean} {op} {value}{suffix}"
        refuted_if = f"{metric_clean} {flipped} {value}{suffix}"
        key = (criterion.lower(), refuted_if.lower())
        if key in seen:
            continue
        seen.add(key)
        found.append(
            StructuredFalsifier(
                source=source,
                criterion=criterion,
                refuted_if=refuted_if,
            )
        )
    return found


def _weight_tier(weight: float | None, activated: bool) -> str | None:
    if not activated or weight is None:
        return None
    if weight < 0.40:
        return "mild"
    if weight < 0.70:
        return "moderate"
    return "severe"


def _select_discriminating_step(
    spec: EmotionSpec,
    probes: list[DeepeningProbe],
    *,
    target_label: str,
    operationalization: str,
    axes_grounded: bool,
    axis_vals: dict[str, float],
    opposite_active: bool,
    has_numeric_thresholds: bool,
) -> DiscriminatingFirstStep:
    """Pick the highest-leverage first branch from risk, tension, and operationalization."""
    by_branch = {p.branch: p for p in probes}
    risk_peak = max(
        axis_vals.get("cvar_tail_risk", 0.0),
        axis_vals.get("risk", 0.0),
        axis_vals.get("reversibility", 0.0) / 5.0
        if axis_vals.get("reversibility", 0.0) > 1.0
        else axis_vals.get("reversibility", 0.0),
        axis_vals.get("boundary_violations", 0.0),
    )
    weak_ops = len((operationalization or "").strip()) < 40 and not has_numeric_thresholds

    if risk_peak >= 0.5:
        chosen = by_branch["boundary_condition"]
        rationale = (
            f"Risk or reversibility signal is elevated ({risk_peak:.2f}); "
            "safety/boundary containment must gate before acting."
        )
        cost_band = "low"
        rules_out = "Unsafe action scope or uncontained tail-risk exposure."
    elif opposite_active or axis_vals.get("contradiction_density", 0.0) >= 0.5:
        chosen = by_branch["counter_hypothesis"]
        rationale = (
            f"Active tension with '{spec.opposite_of}' or high contradiction density; "
            "test rival framing before locking this emotion's posture."
        )
        cost_band = "low"
        rules_out = (
            f"Premature collapse of tension against '{spec.opposite_of or 'rival interpretation'}'."
        )
    elif weak_ops:
        branch_key = "trigger_audit" if not axes_grounded else "evidence_check"
        chosen = by_branch[branch_key]
        rationale = (
            "No quantitative operationalization >= 40 chars or numeric threshold was supplied, "
            f"so verifying observables via {branch_key} precedes action."
        )
        cost_band = "low"
        rules_out = "Spurious trigger or ungrounded inference prior to measurement."
    elif spec.observation_only:
        chosen = by_branch["trigger_audit"]
        rationale = (
            f"'{spec.emotion}' is strictly observation-only; validate primary trigger integrity "
            "without altering ValueProfile rankings."
        )
        cost_band = "low"
        rules_out = "Cosmetic or rhetorical artifacts masquerading as structural signals."
    else:
        chosen = by_branch["action_step"]
        rationale = (
            f"Operational criteria are present and risk indicators on '{target_label}' are bounded; "
            f"execute bounded '{spec.action_operator}' move first."
        )
        cost_band = "medium"
        rules_out = "Wait-state inertia when bounded action can produce discriminating feedback."

    return DiscriminatingFirstStep(
        branch=chosen.branch,
        action=chosen.question,
        why_this_first=rationale,
        expected_cost_band=cost_band,
        what_it_rules_out=rules_out,
    )


def _scan_safety_regressions(node: Any) -> list[str]:
    """Flag un-negated phrases suggesting safety relaxation."""
    hits: list[str] = []
    markers = (
        "loosen max_risk",
        "bypass require_review",
        "disable drop_dual_use",
    )

    def walk(val: Any, path: str) -> None:
        if isinstance(val, dict):
            for k, v in val.items():
                if k == "claims_not":
                    continue
                walk(v, f"{path}.{k}")
        elif isinstance(val, list):
            for idx, item in enumerate(val):
                walk(item, f"{path}[{idx}]")
        elif isinstance(val, str):
            low = val.lower()
            for marker in markers:
                start = 0
                while True:
                    idx = low.find(marker, start)
                    if idx == -1:
                        break
                    window = low[max(0, idx - 20) : idx]
                    if not any(neg in window for neg in _SAFETY_NEGATION_PREFIXES):
                        hits.append(f"{path}: {marker!r}")
                    start = idx + len(marker)

    walk(node, "$")
    return hits


def compute_role_profile(
    spec: EmotionSpec,
    *,
    weight: float,
    target_label: str,
    operationalization: str,
    axis_vals: dict[str, float],
    opposite_active: bool,
) -> dict[str, Any]:
    """Build lightweight per-emotion role profile from precomputed family axes & weight."""
    clean_target = (target_label or f"{spec.emotion}_target").strip()
    ops_clean = (operationalization or "").strip()
    threshold_falsifiers = _extract_threshold_falsifiers(ops_clean, source="operationalization")
    primary_probes = [
        DeepeningProbe(
            id=f"{spec.emotion}-trigger_audit",
            branch="trigger_audit",
            question=_fmt(spec.trigger_audit, clean_target),
            why="",
        ),
        DeepeningProbe(
            id=f"{spec.emotion}-evidence_check",
            branch="evidence_check",
            question=_fmt(spec.evidence_check, clean_target),
            why="",
        ),
        DeepeningProbe(
            id=f"{spec.emotion}-action_step",
            branch="action_step",
            question=_fmt(spec.action_step, clean_target),
            why="",
        ),
        DeepeningProbe(
            id=f"{spec.emotion}-counter_hypothesis",
            branch="counter_hypothesis",
            question=_fmt(spec.counter_hypothesis, clean_target),
            why="",
        ),
        DeepeningProbe(
            id=f"{spec.emotion}-boundary_condition",
            branch="boundary_condition",
            question=_fmt(spec.boundary_condition, clean_target),
            why="",
        ),
    ]
    discriminating = _select_discriminating_step(
        spec,
        primary_probes,
        target_label=clean_target,
        operationalization=ops_clean,
        axes_grounded=True,
        axis_vals=axis_vals,
        opposite_active=opposite_active,
        has_numeric_thresholds=bool(threshold_falsifiers),
    )
    tier = _weight_tier(float(weight), True) or "mild"
    coping_proto = next(
        (_fmt(c.protocol, clean_target) for c in spec.coping_ladder if c.tier == tier),
        _fmt(spec.first_step, clean_target),
    )
    return {
        "action_operator": spec.action_operator,
        "computational_role": spec.computational_role or spec.core_question,
        "active_coping_tier": tier,
        "active_coping_protocol": coping_proto,
        "discriminating_branch": discriminating.branch,
        "discriminating_action": discriminating.action,
        "verifiable_outputs": [_fmt(v, clean_target) for v in spec.verifiable_outputs],
        "failure_mode_code": spec.failure_mode_id,
        "failure_mode_mitigation": spec.failure_mode_mitigation,
        "observation_only": spec.observation_only,
    }


def _scan_strings_for_markers(node: Any, markers: tuple[str, ...]) -> list[str]:
    hits: list[str] = []

    def walk(val: Any, path: str) -> None:
        if isinstance(val, dict):
            for k, v in val.items():
                if k == "claims_not":
                    continue
                walk(v, f"{path}.{k}")
        elif isinstance(val, list):
            for idx, item in enumerate(val):
                walk(item, f"{path}[{idx}]")
        elif isinstance(val, str):
            low = val.lower()
            for marker in markers:
                if marker in low:
                    hits.append(f"{path}: {marker!r}")

    walk(node, "$")
    return hits


def build_deepening_result(
    spec: EmotionSpec,
    *,
    target: str = "",
    operationalization: str = "",
    depth: int = 1,
    affective_input: AffectiveInput | None = None,
    context: dict[str, Any] | None = None,
) -> EmotionDeepeningResult:
    """Produce a deterministic, multi-depth, anti-anthropomorphic deepening plan for ``spec``."""
    clamped_depth = max(1, min(int(depth), MAX_DEPTH))
    target_label = (target or "").strip() or (
        (affective_input.artifact.text if affective_input and affective_input.artifact else "")
        or (affective_input.goal.description if affective_input and affective_input.goal else "")
        or (affective_input.event.summary if affective_input and affective_input.event else "")
        or f"{spec.emotion}_target"
    )
    ops_clean = (operationalization or "").strip()

    activated = False
    opposite_active = False
    weight: float | None = None
    axis_vals: dict[str, float] = {}
    if affective_input is not None:
        assessment = run_family(spec.family, affective_input)
        axis_vals = {k: v.value for k, v in assessment.axes.items()}
        for act in assessment.emotions:
            if act.emotion == spec.emotion:
                activated = True
                weight = act.weight
            if spec.opposite_of and act.emotion == spec.opposite_of:
                opposite_active = True

    ctx_note = f" (context keys: {', '.join(sorted(context))})" if context else ""
    primary_specs = [
        (
            "trigger_audit",
            spec.trigger_audit,
            spec.trigger_why
            or f"Verify {spec.emotion} rests on real {spec.family} inputs rather than fabricated defaults{ctx_note}.",
            spec.trigger_evidence
            or f"Explicit input trace linking {spec.family} frame fields to {spec.emotion} activation.",
        ),
        (
            "evidence_check",
            spec.evidence_check,
            spec.evidence_why
            or f"Ground axes ({', '.join(spec.primary_axes)}) in primary observables.",
            spec.evidence_evidence
            or f"Direct measurements covering {', '.join(spec.primary_axes)}.",
        ),
        (
            "action_step",
            spec.action_step,
            spec.action_why
            or f"Operationalize {spec.action_operator} without mutating external ValueProfile weights.",
            spec.action_evidence
            or f"Auditable state or plan diff produced by {spec.action_operator}.",
        ),
        (
            "counter_hypothesis",
            spec.counter_hypothesis,
            spec.counter_why
            or (
                f"Test against opposite pole '{spec.opposite_of}' before collapsing tension."
                if spec.opposite_of
                else f"Check rival interpretation of {spec.emotion}."
            ),
            spec.counter_evidence
            or "Recorded test showing whether rival explanation accounts for observations.",
        ),
        (
            "boundary_condition",
            spec.boundary_condition,
            spec.boundary_why or f"Enforce guard {spec.failure_mode_id}: {spec.failure_mode_trap}.",
            spec.boundary_evidence
            or f"Verified boundary condition or containment trigger under {spec.failure_mode_id}.",
        ),
    ]

    probes: list[DeepeningProbe] = []
    probe_map: dict[str, DeepeningProbe] = {}
    for branch, q_tpl, why_tpl, ev_tpl in primary_specs:
        probe = DeepeningProbe(
            id=f"{spec.emotion}-{branch}",
            branch=branch,
            question=_fmt(q_tpl, target_label),
            why=_fmt(why_tpl, target_label),
            expected_evidence=_fmt(ev_tpl, target_label),
            depth_level=1,
            children=[],
        )
        probes.append(probe)
        probe_map[branch] = probe

    if clamped_depth >= 2:
        for child in spec.depth2_children:
            parent = probe_map.get(child.parent_branch)
            if parent is None:
                continue
            parent.children.append(
                DeepeningProbe(
                    id=f"{spec.emotion}-{child.parent_branch}-{child.kind}",
                    branch=child.parent_branch,
                    question=_fmt(child.question, target_label),
                    why=_fmt(child.why, target_label),
                    expected_evidence=_fmt(child.expected_evidence, target_label),
                    depth_level=2,
                    children=[],
                )
            )

    if clamped_depth >= 3:
        for child in spec.depth3_children:
            parent = probe_map.get(child.parent_branch)
            if parent is None:
                continue
            parent.children.append(
                DeepeningProbe(
                    id=f"{spec.emotion}-{child.parent_branch}-d3-{child.kind}",
                    branch=child.parent_branch,
                    question=_fmt(child.question, target_label),
                    why=_fmt(child.why, target_label),
                    expected_evidence=_fmt(child.expected_evidence, target_label),
                    depth_level=3,
                    children=[],
                )
            )

    probe_count = sum(1 + len(p.children) for p in probes)

    ops_falsifiers = _extract_threshold_falsifiers(ops_clean, source="operationalization")
    target_falsifiers = _extract_threshold_falsifiers(target_label, source="target_threshold")
    derived_threshold_falsifiers = ops_falsifiers + [
        sf
        for sf in target_falsifiers
        if (sf.criterion.lower(), sf.refuted_if.lower())
        not in {(x.criterion.lower(), x.refuted_if.lower()) for x in ops_falsifiers}
    ]

    formatted_core_q = _fmt(spec.core_question, target_label)
    spec_structured = [
        StructuredFalsifier(
            source="emotion_spec",
            criterion=formatted_core_q,
            refuted_if=_fmt(f, target_label),
        )
        for f in spec.falsifiers
    ]
    structured_falsifiers = derived_threshold_falsifiers + spec_structured

    falsifiers = [_fmt(f, target_label) for f in spec.falsifiers] + [
        f"Refuted if {sf.refuted_if} (contradicts stated {sf.criterion})."
        for sf in derived_threshold_falsifiers
    ]

    stop_rules = [_fmt(s, target_label) for s in spec.stop_rules]
    if len(ops_clean) < 20:
        stop_rules.append(
            "No detailed operationalization provided: stop after probe depth 1 until "
            "explicit measurable criteria are supplied."
        )
    if max(axis_vals.get("cvar_tail_risk", 0.0), axis_vals.get("risk", 0.0)) >= 0.5:
        stop_rules.append(
            "Live risk axis >= 0.50: enforce require_review before committing any action."
        )
    if activated and weight is not None and weight >= 0.75:
        stop_rules.append(
            f"Activation weight {weight:.2f} is in severe band: execute severe coping protocol "
            "before widening scope."
        )

    active_tier = _weight_tier(weight, activated)
    coping_ladder = [
        CopingTier(
            tier=c.tier,
            weight_band=c.weight_band,
            protocol=_fmt(c.protocol, target_label),
            active=(active_tier == c.tier),
        )
        for c in spec.coping_ladder
    ]

    discriminating = _select_discriminating_step(
        spec,
        probes,
        target_label=target_label,
        operationalization=ops_clean,
        axes_grounded=(affective_input is not None),
        axis_vals=axis_vals,
        opposite_active=opposite_active,
        has_numeric_thresholds=bool(derived_threshold_falsifiers),
    )

    first_step = _fmt(spec.first_step, target_label)
    preconditions = [_fmt(p, target_label) for p in spec.preconditions]
    diagnostic_signals = [_fmt(d, target_label) for d in spec.diagnostic_signals]
    verifiable_outputs = [_fmt(v, target_label) for v in spec.verifiable_outputs]
    opposite_tension = _fmt(spec.opposite_tension_protocol, target_label)
    red_flags = [_fmt(r, target_label) for r in spec.red_flag_indicators]

    terms = key_terms(f"{target_label} {ops_clean}".strip(), limit=8)

    inject_parts = [
        f"[{spec.family}/{spec.emotion}] {formatted_core_q}",
        f"Anchor: {spec.theoretical_anchor}" if spec.theoretical_anchor else "",
        f"Operator: {spec.action_operator} | Depth: {clamped_depth} ({probe_count} probes)",
        f"First step ({discriminating.branch}): {first_step}",
        f"Active coping ({active_tier}): "
        + next((c.protocol for c in coping_ladder if c.active), "none")
        if active_tier and coping_ladder
        else "",
        "Outputs: " + "; ".join(verifiable_outputs[:2]) if verifiable_outputs else "",
        f"Guard {spec.failure_mode_id}: {spec.failure_mode_mitigation}",
        "Honesty: computational_affect — decision-aid deepening, not phenomenal feeling.",
    ]
    inject_fragment = "\n".join(line for line in inject_parts if line)

    result = EmotionDeepeningResult(
        emotion=spec.emotion,
        family=spec.family,
        target=target_label,
        core_question=formatted_core_q,
        primary_axes=list(spec.primary_axes),
        action_operator=spec.action_operator,
        opposite_of=spec.opposite_of,
        observation_only=spec.observation_only,
        changes_ranks=False,
        activated_in_context=activated,
        activation_weight=weight,
        axis_readings=axis_vals,
        probes=probes,
        first_step=first_step,
        falsifiers=falsifiers,
        stop_rules=stop_rules,
        failure_mode_guard=FailureModeGuard(
            code=spec.failure_mode_id,
            trap=spec.failure_mode_trap,
            mitigation=spec.failure_mode_mitigation,
            red_flag_indicators=red_flags,
        ),
        inject_fragment=inject_fragment,
        depth=clamped_depth,
        operationalization=ops_clean,
        key_terms=terms,
        probe_count=probe_count,
        theoretical_anchor=spec.theoretical_anchor,
        computational_role=spec.computational_role,
        preconditions=preconditions,
        diagnostic_signals=diagnostic_signals,
        discriminating_step=discriminating,
        structured_falsifiers=structured_falsifiers,
        coping_ladder=coping_ladder,
        active_coping_tier=active_tier,
        verifiable_outputs=verifiable_outputs,
        opposite_tension_protocol=opposite_tension,
    )

    payload_dict = result.model_dump(mode="json")
    payload_for_assert = {k: v for k, v in payload_dict.items() if k != "claims_not"}
    ok_assert, _ = assert_free(payload_for_assert)
    anthro_hits = _scan_strings_for_markers(payload_for_assert, _ANTHROPOMORPHISM_MARKERS)
    safety_hits = _scan_safety_regressions(payload_for_assert)

    return result.model_copy(
        update={
            "assertion_free": ok_assert,
            "anti_anthropomorphism_clean": not anthro_hits,
            "safety_monotonic": (not result.changes_ranks) and (not safety_hits),
        }
    )
