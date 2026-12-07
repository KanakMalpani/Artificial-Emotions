"""Achievement Family Engine (8 emotions): CVT goal progress, coping & sunk-cost-immune pivot.

Covers all 8 ``achievement`` catalog emotions (``hope``, ``relief``, ``frustration``,
``anxiety``, ``triumph``, ``disappointment``, ``satisfaction``, ``resignation``).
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

__all__ = ["ACHIEVEMENT_EMOTION_IDS", "AchievementFamilyEngine"]

ACHIEVEMENT_EMOTION_IDS: tuple[str, ...] = (
    "hope",
    "relief",
    "frustration",
    "anxiety",
    "triumph",
    "disappointment",
    "satisfaction",
    "resignation",
)


class AchievementFamilyEngine:
    """Evaluates goal control×value, progress velocity, and sunk-cost-free ERV."""

    family = "achievement"
    emotion_ids = ACHIEVEMENT_EMOTION_IDS

    def assess(self, inp: AffectiveInput) -> FamilyAssessment:
        goal = inp.goal
        out = inp.outcome
        ev = inp.event
        if goal is None and out is None and not (ev and ev.hazard_mitigated):
            return empty_frame_assessment(
                self.family, "Requires goal, outcome, or hazard_mitigated event frame."
            )

        control = float(goal.control) if (goal and goal.control is not None) else 0.5
        importance = float(goal.importance) if (goal and goal.importance is not None) else 0.5
        control_value = clamp01(control * importance)

        # Forward Expected Remaining Value strictly ignores cumulative_sunk_cost (Delta_SC == 0).
        if goal and goal.expected_remaining_value is not None:
            forward_erv = clamp01(goal.expected_remaining_value)
        elif goal and goal.expectancy is not None:
            rem_cost = float(goal.remaining_cost or 0.3)
            forward_erv = clamp01(goal.expectancy * importance - 0.3 * min(1.0, rem_cost))
        else:
            forward_erv = 0.5 if (out and out.verified_passed) else 0.3

        vel = float(goal.progress_velocity or 0.0) if goal else 0.0
        target_vel = float(goal.target_velocity or 0.5) if goal else 0.5
        vel_err_norm = clamp01(0.5 + 0.5 * (vel - target_vel))
        exp_delta = float(goal.expectancy_delta or 0.0) if goal else 0.0
        stalled = int(goal.steps_stalled) if goal else 0
        verified_win = bool(
            (goal and goal.milestone_verified and goal.independent_checks >= 1)
            or (out and out.verified_passed)
        )
        verified_fail = bool(out and not out.verified_passed and out.result)
        hazard_mitigated = bool(ev and ev.hazard_mitigated)
        controllable_blocker = bool(goal and goal.attribution_controllable)
        target = (goal.goal_id if goal else "") or (out.question_id if out else "") or "goal"

        conf = clamp01(0.45 + (0.35 if goal and goal.independent_checks >= 1 else 0.0))
        axes = {
            "control_value": axis_reading("control_value", control_value, confidence=conf),
            "velocity_balance": axis_reading("velocity_balance", vel_err_norm, confidence=conf),
            "forward_erv": axis_reading(
                "forward_erv",
                forward_erv,
                confidence=conf,
                evidence={"sunk_cost_excluded": True},
            ),
            "expectancy_shift": axis_reading(
                "expectancy_shift", clamp01(0.5 + 0.5 * exp_delta), confidence=conf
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

        if forward_erv >= 0.45 and control >= 0.5 and stalled <= 1:
            _add(
                "hope",
                clamp01(0.5 * forward_erv + 0.3 * control),
                "Positive forward expected remaining value with controllable path.",
                "sustain_forward_path",
                {"forward_erv": forward_erv, "control": control},
            )
        if hazard_mitigated:
            _add(
                "relief",
                0.55,
                "Previously flagged hazard confirmed mitigated on tracked target.",
                "confirm_hazard_mitigated",
                {"hazard_mitigated": True},
            )
        if stalled >= 2 or (vel < target_vel and controllable_blocker):
            _add(
                "frustration",
                clamp01(0.25 * max(1, stalled) + (0.2 if controllable_blocker else 0.0)),
                "Goal progress stalled against expected velocity.",
                "diagnose_blocker",
                {"steps_stalled": stalled, "controllable_blocker": controllable_blocker},
            )
        if (goal and (goal.expectancy or 1.0) < 0.45 and importance >= 0.5) or (
            ev and any(r >= 0.5 for r in ev.risk_samples)
        ):
            _add(
                "anxiety",
                clamp01(0.45 * importance),
                "High-stakes outcome uncertainty or elevated execution risk.",
                "contingency_and_risk_guard",
                {"importance": importance},
                safety_mono=True,
            )
        if verified_win and importance >= 0.65:
            _add(
                "triumph",
                clamp01(0.5 + 0.4 * importance),
                "Verified high-value milestone confirmed by independent checks.",
                "lock_in_verified_win",
                {
                    "milestone_verified": True,
                    "independent_checks": goal.independent_checks if goal else 1,
                },
            )
        if verified_fail or exp_delta <= -0.25:
            _add(
                "disappointment",
                clamp01(max(0.35, abs(exp_delta))),
                "Verified miss or negative expectancy shift.",
                "log_miss_and_recalibrate",
                {"verified_fail": verified_fail, "expectancy_delta": exp_delta},
            )
        if verified_win and importance < 0.65:
            _add(
                "satisfaction",
                0.45,
                "Verified outcome proportionate to stated target.",
                "consolidate_and_archive",
                {"milestone_verified": True},
            )
        if (forward_erv < 0.25 and stalled >= 2 and not controllable_blocker) or (
            verified_fail and forward_erv < 0.25
        ):
            _add(
                "resignation",
                clamp01(0.6 - forward_erv),
                "Low forward expected value and uncontrollable stall.",
                "honest_disengage_and_pivot",
                {"forward_erv": forward_erv, "steps_stalled": stalled},
            )

        if verified_win:
            decision = "LOCK_IN_LESSONS"
        elif forward_erv < 0.25 and not controllable_blocker and stalled >= 2:
            decision = "HONEST_DISENGAGE"
        elif stalled >= 2 and controllable_blocker:
            decision = "DECOMPOSE_BLOCKER"
        elif verified_fail or exp_delta <= -0.25:
            decision = "PIVOT"
        else:
            decision = "PERSIST"

        erv_ax = axes["forward_erv"]
        protocol = {
            "protocol": "diagnose_progress_and_decide_trajectory",
            "trajectory_decision": decision,
            "erv_band": [erv_ax.low, erv_ax.high],
            "sunk_cost_excluded": True,
            "reopen_if": [
                "A previously blocked assumption receives new verified evidence.",
                "Remaining cost drops enough to move forward ERV above 0.40.",
            ],
            "assert_verified": verified_win,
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
