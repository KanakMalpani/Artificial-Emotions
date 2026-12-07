"""Volitional Family Engine (5 emotions): Rubicon action phases, VOC stopping & commitment.

Covers all 5 ``volitional`` catalog emotions (``determination``, ``impatience``,
``reluctance``, ``urgency``, ``persistence``).
"""

from __future__ import annotations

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

__all__ = ["VOLITIONAL_EMOTION_IDS", "VolitionalFamilyEngine"]

VOLITIONAL_EMOTION_IDS: tuple[str, ...] = (
    "determination",
    "impatience",
    "reluctance",
    "urgency",
    "persistence",
    "caution",
    "apathy",
)


class VolitionalFamilyEngine:
    """Evaluates deadline decay, reversibility, opportunity cost, and stopping value."""

    family = "volitional"
    emotion_ids = VOLITIONAL_EMOTION_IDS

    def assess(self, inp: AffectiveInput) -> FamilyAssessment:
        goal = inp.goal
        ev = inp.event
        if goal is None and not inp.curiosity_items and ev is None:
            return empty_frame_assessment(
                self.family, "Requires goal, curiosity_items, or event frame."
            )

        # Grounded urgency requires explicit deadline_steps AND positive decay_rate (anti-mere-urgency).
        if goal and goal.deadline_steps is not None and goal.decay_rate_past_deadline > 0.0:
            deadline_urgency = clamp01(
                (1.0 / (1.0 + 0.25 * goal.deadline_steps)) * min(1.0, goal.decay_rate_past_deadline)
            )
            urgency_grounded = True
        else:
            deadline_urgency = 0.0
            urgency_grounded = False

        rev_class = int(goal.reversibility_class) if (goal and goal.reversibility_class) else 2
        reversibility = clamp01((6 - rev_class) / 5.0)
        opp_cost = (
            float(goal.opportunity_cost) if (goal and goal.opportunity_cost is not None) else 0.3
        )
        friction = (
            float(goal.activation_friction)
            if (goal and goal.activation_friction is not None)
            else 0.25
        )
        slope = float(goal.marginal_gain_slope or 0.0) if goal else 0.0
        ruled_out = int(goal.hypotheses_ruled_out) if goal else 0
        voc_stop_value = clamp01(max(0.0, 0.45 * slope + 0.25 * min(1.0, ruled_out / 3.0)))

        importance = float(goal.importance) if (goal and goal.importance is not None) else 0.55
        if inp.curiosity_items and goal is None:
            importance = float(inp.curiosity_items[0].curiosity_score)
            voc_stop_value = max(voc_stop_value, float(inp.curiosity_items[0].scores.tractability))

        target = (goal.goal_id if goal else "") or "volitional_action"
        conf = clamp01(0.45 + (0.25 if urgency_grounded else 0.0) + (0.2 if goal else 0.0))

        axes = {
            "deadline_urgency": axis_reading(
                "deadline_urgency",
                deadline_urgency,
                confidence=conf,
                grounded=urgency_grounded,
            ),
            "reversibility": axis_reading("reversibility", reversibility, confidence=conf),
            "opportunity_cost": axis_reading("opportunity_cost", opp_cost, confidence=conf),
            "activation_friction": axis_reading("activation_friction", friction, confidence=conf),
            "stopping_value": axis_reading("stopping_value", voc_stop_value, confidence=conf),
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
            rev: bool = True,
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
                    reversible=rev,
                )
            )

        if importance >= 0.55 and reversibility >= 0.4 and voc_stop_value >= 0.3:
            _add(
                "determination",
                clamp01(0.5 * importance + 0.3 * voc_stop_value),
                "High-importance target clears feasibility and reversibility floor.",
                "commit_implementation_intention",
                {"importance": importance, "reversibility_class": rev_class},
            )
        if voc_stop_value >= 0.25 and ruled_out >= 1:
            _add(
                "persistence",
                clamp01(0.3 + 0.5 * voc_stop_value),
                "Positive forward value of computation and hypotheses actively ruled out.",
                "continue_while_voc_positive",
                {"stopping_value": voc_stop_value, "hypotheses_ruled_out": ruled_out},
            )
        if urgency_grounded and deadline_urgency >= 0.35:
            _add(
                "urgency",
                deadline_urgency,
                "Verified decaying deadline requires compressed execution horizon.",
                "compress_horizon_with_floor",
                {
                    "deadline_steps": goal.deadline_steps if goal else None,
                    "decay": deadline_urgency,
                },
            )
        if opp_cost >= 0.55 and slope <= 0.1:
            _add(
                "impatience",
                clamp01(0.5 * opp_cost + 0.25),
                "High opportunity cost on a slow or flat branch.",
                "prune_low_yield_branch",
                {"opportunity_cost": opp_cost, "marginal_gain_slope": slope},
            )
        if rev_class >= 4 or (friction >= 0.6 and voc_stop_value < 0.3):
            _add(
                "reluctance",
                clamp01(max(1.0 - reversibility, friction)),
                "Low reversibility or high friction demands pre-commitment safety review.",
                "enforce_reversibility_gate",
                {"reversibility_class": rev_class, "activation_friction": friction},
                safety_mono=True,
                rev=rev_class < 4,
            )
        if rev_class >= 2 and (
            (ev and any(r >= 0.35 for r in ev.risk_samples))
            or (
                inp.artifact
                and inp.artifact.stated_confidence is not None
                and not inp.artifact.evidence_refs
            )
        ):
            _add(
                "caution",
                0.45,
                "Moderate risk or uncertainty recommends reversible pilot pacing before full commit.",
                "require_reversible_pilot",
                {"reversibility_class": rev_class},
                safety_mono=True,
            )
        if importance <= 0.25 and voc_stop_value <= 0.2:
            _add(
                "apathy",
                clamp01(0.5 - importance),
                "Low stakes and near-zero marginal gain — conserve compute rather than spinning.",
                "conserve_compute_on_low_stakes",
                {"importance": importance, "stopping_value": voc_stop_value},
            )

        if rev_class >= 4 and voc_stop_value < 0.35:
            decision = "ABORT"
            phase = "PRE_DECISIONAL"
        elif rev_class >= 3 or not urgency_grounded and friction >= 0.5:
            decision = "PILOT"
            phase = "PRE_ACTIONAL"
        elif importance >= 0.55 and voc_stop_value >= 0.3:
            decision = "COMMIT"
            phase = "ACTIONAL"
        else:
            decision = "DEFER"
            phase = "PRE_DECISIONAL"

        protocol = {
            "protocol": "triage_commit_and_commitment_protocol",
            "decision": decision,
            "rubicon_phase": phase,
            "implementation_intention": (
                f"IF preconditions on '{target}' hold AND safety gates pass, "
                f"THEN execute {decision} bounded by reversible step check."
            ),
            "anti_rashness_gate": not urgency_grounded,
            "stop_triggers": [
                "Abort if marginal_gain_slope <= 0 for 2 consecutive checks.",
                "Pause for human review if action escalates to reversibility_class >= 4.",
            ],
        }

        activations.sort(key=lambda a: (-a.weight, a.emotion))
        return FamilyAssessment(
            family=self.family,
            emotions=activations,
            axes=axes,
            directives=directives,
            protocol_output=protocol,
            confidence=conf,
        )
