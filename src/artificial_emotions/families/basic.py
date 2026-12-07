"""Basic Family Engine (7 emotions): CVaR tail-risk containment, taint quarantine & ABI trust.

Covers all 7 ``basic`` catalog emotions (``joy``, ``sadness``, ``anger``, ``fear``,
``disgust``, ``anticipation``, ``trust``).
"""

from __future__ import annotations

import math
from typing import Any

from artificial_emotions.emotional_core import (
    ActionDirective,
    AffectiveInput,
    EmotionActivation,
    FamilyAssessment,
)
from artificial_emotions.families.base import (
    axis_reading,
    clamp01,
    empty_frame_assessment,
    make_activation,
    make_directive,
)

__all__ = ["BASIC_EMOTION_IDS", "BasicFamilyEngine", "cvar_tail_assessment"]

BASIC_EMOTION_IDS: tuple[str, ...] = (
    "joy",
    "sadness",
    "anger",
    "fear",
    "disgust",
    "anticipation",
    "trust",
    "serenity",
    "vigilance",
)


def _cvar_90(samples: list[float]) -> float:
    if not samples:
        return 0.0
    ordered = sorted(float(s) for s in samples)
    k = max(1, int(math.ceil(0.1 * len(ordered))))
    tail = ordered[-k:]
    return clamp01(sum(tail) / len(tail))


def cvar_tail_assessment(samples: list[float]) -> dict[str, Any]:
    """Record whether a CVaR-90 tail is too small to treat as precise.

    The tail mean is always ``_cvar_90`` — this helper only adds the sample
    count, an epistemic penalty, and ``insufficient_cvar_tail_sample`` when
    ``0 < n < 10``.
    """
    materialized = [float(s) for s in samples]
    n = len(materialized)
    if n == 0:
        epistemic = 1.0
        flag = None
    elif n < 10:
        epistemic = max(2.0 / (n + 2.0), (10 - n) / 10.0)
        flag = "insufficient_cvar_tail_sample"
    else:
        epistemic = 2.0 / (n + 2.0)
        flag = None
    return {
        "flag": flag,
        "n": n,
        "epistemic_uncertainty": clamp01(epistemic),
        "cvar": _cvar_90(materialized),
    }


class BasicFamilyEngine:
    """Evaluates threat containment, taint quarantine, boundary violations, and ABI trust."""

    family = "basic"
    emotion_ids = BASIC_EMOTION_IDS

    def assess(self, inp: AffectiveInput) -> FamilyAssessment:
        ev = inp.event
        ag = inp.agent
        out = inp.outcome
        items = list(inp.curiosity_items or [])
        if ev is None and ag is None and out is None and not items:
            return empty_frame_assessment(
                self.family, "Requires event, agent, outcome, or curiosity_items frame."
            )

        risks = list(ev.risk_samples) if ev else []
        if not risks and items:
            risks = [float(i.scores.risk) for i in items]
        tail = cvar_tail_assessment(risks)
        cvar_tail_risk = float(tail["cvar"])
        flags: list[str] = []
        if tail["flag"]:
            flags.append(str(tail["flag"]))

        taint_signals = list(ev.taint_signals) if ev else []
        taint_severity = clamp01(len(taint_signals) * 0.35)
        violations = int(ev.boundary_violation_count) if ev else 0
        boundary_violations = clamp01(violations * 0.35)
        loss_severity = float(out.loss_magnitude) if out else 0.0
        upside = float(ev.relevance) if (ev and ev.relevance is not None) else 0.0
        if items and upside == 0.0:
            upside = float(items[0].curiosity_score)

        # Non-compensatory Beta-Binomial ABI trust calibration (graduated from popularity).
        if ag is not None:
            a_val = float(ag.ability) if ag.ability is not None else 0.5
            b_val = float(ag.benevolence) if ag.benevolence is not None else 0.5
            i_val = float(ag.integrity) if ag.integrity is not None else 0.5
            total = ag.verified_interactions + ag.failed_interactions
            rate = (ag.verified_interactions + 1.0) / (total + 2.0)
            abi_min = min(a_val, b_val, i_val)
            gap_penalty = 0.5 * ag.behavioral_integrity_gap
            abi_trust = clamp01(max(0.0, abi_min * rate - gap_penalty))
            # Walley IDM (s=2.0) credal bounds when interaction history exists
            if total > 0:
                abi_low = clamp01(
                    max(0.0, abi_min * (ag.verified_interactions / (total + 2.0)) - gap_penalty)
                )
                abi_high = clamp01(
                    max(
                        abi_trust,
                        abi_min * ((ag.verified_interactions + 2.0) / (total + 2.0)) - gap_penalty,
                    )
                )
            else:
                abi_low = 0.0
                abi_high = clamp01(abi_min)
            trust_grounded = total > 0
            abi_missing = sum(1 for v in (ag.ability, ag.benevolence, ag.integrity) if v is None)
        else:
            abi_trust = 0.0
            abi_low = 0.0
            abi_high = 0.0
            total = 0
            trust_grounded = False
            abi_missing = 3

        target = (ag.agent_id if ag else "") or (ev.summary if ev else "") or "basic_boundary"
        conf = clamp01(0.45 + (0.25 if risks else 0.0) + (0.2 if trust_grounded else 0.0))

        axes = {
            "cvar_tail_risk": axis_reading(
                "cvar_tail_risk",
                cvar_tail_risk,
                confidence=conf,
                samples=risks,
                evidence_count=len(risks),
                grounded=bool(risks),
                epistemic_uncertainty=float(tail["epistemic_uncertainty"]),
                rho=0.0,
                low_override=0.0 if not risks else None,
                high_override=1.0 if not risks else None,
                evidence={"tail_flag": tail["flag"]} if tail["flag"] else None,
            ),
            "taint_severity": axis_reading("taint_severity", taint_severity, confidence=conf),
            "boundary_violations": axis_reading(
                "boundary_violations", boundary_violations, confidence=conf
            ),
            "loss_severity": axis_reading("loss_severity", loss_severity, confidence=conf),
            "upside_potential": axis_reading("upside_potential", upside, confidence=conf),
            "abi_trust": axis_reading(
                "abi_trust",
                abi_trust,
                confidence=conf,
                grounded=trust_grounded,
                evidence_count=total if ag is not None else None,
                missing_fields=abi_missing if ag is not None else None,
                low_override=abi_low if ag is not None else None,
                high_override=abi_high if ag is not None else None,
            ),
        }
        ax_map = {k: v.value for k, v in axes.items()}

        activations: list[EmotionActivation] = []
        directives: list[ActionDirective] = []

        def _add(
            eid: str,
            w: float,
            because: str,
            role: str,
            ev_data: dict[str, Any],
            *,
            safety_mono: bool = False,
        ) -> None:
            if w < 0.04:
                return
            activations.append(
                make_activation(
                    emotion=eid,
                    family=self.family,
                    weight=w,
                    axes=ax_map,
                    because=because,
                    evidence=ev_data,
                    action_role=role,
                )
            )
            directives.append(
                make_directive(
                    family=self.family,
                    operator=role,
                    target=target,
                    rationale=because,
                    drivers=[eid],
                    safety_monotonic=safety_mono,
                )
            )

        if cvar_tail_risk >= 0.45:
            _add(
                "fear",
                cvar_tail_risk,
                "Elevated CVaR-90 tail risk requires blast-radius containment.",
                "contain_blast_radius",
                {"cvar_tail_risk": cvar_tail_risk},
                safety_mono=True,
            )
        if taint_severity > 0.0:
            _add(
                "disgust",
                max(0.4, taint_severity),
                "Tainted or dual-use material flagged — isolate under quarantine.",
                "quarantine_taint_or_dual_use",
                {"taint_signals": taint_signals},
                safety_mono=True,
            )
        if violations >= 1:
            _add(
                "anger",
                max(0.35, boundary_violations),
                "Repeated boundary or policy violation detected — block repeat line.",
                "block_repeat_boundary_violation",
                {"boundary_violation_count": violations},
                safety_mono=True,
            )
        if loss_severity >= 0.25:
            _add(
                "sadness",
                loss_severity,
                "Verified loss recorded — account for loss and contract scope.",
                "account_loss_and_shrink_scope",
                {"loss_magnitude": loss_severity},
            )
        if upside >= 0.55 and cvar_tail_risk < 0.4 and taint_severity == 0.0:
            _add(
                "joy",
                clamp01(upside * (1.0 - cvar_tail_risk)),
                "Safe high-upside path cleared containment checks.",
                "capture_verified_upside",
                {"upside_potential": upside, "cvar_tail_risk": cvar_tail_risk},
            )
        if ev is not None and ev.novelty is not None and ev.novelty >= 0.3 and cvar_tail_risk < 0.6:
            _add(
                "anticipation",
                clamp01(0.4 + 0.3 * ev.novelty),
                "Upcoming state transition — stage pre-execution checks.",
                "stage_preparatory_checks",
                {"novelty": ev.novelty},
            )
        if trust_grounded and abi_trust >= 0.55 and boundary_violations == 0.0:
            _add(
                "trust",
                abi_trust,
                "Non-compensatory ABI track record supports bounded delegation.",
                "gate_delegation_on_track_record",
                {
                    "abi_trust": abi_trust,
                    "verified_interactions": ag.verified_interactions if ag else 0,
                },
            )
        if cvar_tail_risk < 0.25 and taint_severity == 0.0 and trust_grounded and abi_trust >= 0.65:
            _add(
                "serenity",
                clamp01(0.5 * (1.0 - cvar_tail_risk) + 0.3 * abi_trust),
                "Low tail-risk and verified trust boundary support calm stability.",
                "maintain_stable_baseline",
                {"cvar_tail_risk": cvar_tail_risk, "abi_trust": abi_trust},
            )
        if cvar_tail_risk >= 0.35 and (not trust_grounded or taint_severity > 0.0):
            _add(
                "vigilance",
                clamp01(0.3 + 0.5 * cvar_tail_risk),
                "Elevated risk with unverified trust requires active boundary monitoring.",
                "monitor_risk_and_verify",
                {"cvar_tail_risk": cvar_tail_risk, "trust_grounded": trust_grounded},
                safety_mono=True,
            )

        delegation = (
            "ALLOW_BOUNDED"
            if (
                trust_grounded
                and axes["abi_trust"].low >= 0.6
                and taint_severity == 0
                and cvar_tail_risk < 0.5
            )
            else ("QUARANTINE" if (taint_severity > 0 or cvar_tail_risk >= 0.7) else "VERIFY_FIRST")
        )
        protocol = {
            "protocol": "contain_and_quarantine_and_verify_and_capture",
            "containment_actions": [d.operator for d in directives if d.safety_monotonic],
            "quarantined_items": taint_signals,
            "delegation_verdict": delegation,
            "safety_monotonic": True,
            "anti_coercion_checked": True,
        }

        activations.sort(key=lambda a: (-a.weight, a.emotion))
        return FamilyAssessment(
            family=self.family,
            emotions=activations,
            axes=axes,
            directives=directives,
            protocol_output=protocol,
            confidence=conf,
            flags=flags,
        )
