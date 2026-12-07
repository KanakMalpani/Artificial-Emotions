"""Social Family Engine (9 emotions): stakeholder harm review, credit provenance & error repair.

Covers all 9 ``social`` catalog emotions (``pride``, ``shame``, ``guilt``,
``gratitude``, ``admiration``, ``compassion``, ``envy``, ``embarrassment``, ``respect``).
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

__all__ = ["SOCIAL_EMOTION_IDS", "SocialFamilyEngine"]

SOCIAL_EMOTION_IDS: tuple[str, ...] = (
    "pride",
    "shame",
    "guilt",
    "gratitude",
    "admiration",
    "compassion",
    "envy",
    "embarrassment",
    "respect",
)


_SRC_KEYS = ("source", "from", "entity", "agent", "id", "parent", "upstream")
_DST_KEYS = ("target", "to", "activity", "derived_from", "relation", "role", "kind", "child")


def _validate_provenance_edges(edges: list[Any]) -> tuple[list[dict[str, Any]], int]:
    """Validate W3C PROV-O-like provenance edges and reject empty/self-loop Sybils."""
    valid: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    rejected = 0
    for edge in edges:
        if not isinstance(edge, dict) or not edge:
            rejected += 1
            continue
        src = ""
        for k in _SRC_KEYS:
            val = str(edge.get(k) or "").strip()
            if val:
                src = val
                break
        dst = ""
        for k in _DST_KEYS:
            val = str(edge.get(k) or "").strip()
            if val:
                dst = val
                break
        if not src or not dst or src.lower() == dst.lower():
            rejected += 1
            continue
        pair = (src.lower(), dst.lower())
        if pair in seen:
            rejected += 1
            continue
        seen.add(pair)
        valid.append(edge)
    return valid, rejected


class SocialFamilyEngine:
    """Evaluates stakeholder asymmetry, credit provenance, norm repair, and comparison bias."""

    family = "social"
    emotion_ids = SOCIAL_EMOTION_IDS

    def assess(self, inp: AffectiveInput) -> FamilyAssessment:
        ag = inp.agent
        out = inp.outcome
        if ag is None and out is None:
            return empty_frame_assessment(self.family, "Requires agent or outcome frame.")

        harm_bearers = list(ag.harm_bearers) if ag else []
        raw_edges = list(ag.provenance_edges) if ag else []
        prov_edges, rejected_edges = _validate_provenance_edges(raw_edges)
        sa = clamp01(
            max(
                [float(h.get("severity", 0.5)) for h in harm_bearers] or [0.0],
            )
        )
        pi = clamp01(min(1.0, len(prov_edges) / 3.0)) if prov_edges else 0.0
        nc = float(ag.norm_compliance_gap) if (ag and ag.norm_compliance_gap is not None) else 0.0
        cs = float(ag.comparison_skew) if (ag and ag.comparison_skew is not None) else 0.0

        verified_win = bool(out and out.verified_passed)
        verified_fail = bool(out and not out.verified_passed and out.result)
        prev_hubris = float(inp.history.get("previous_hubris", 0.0) or 0.0)
        ro = clamp01(max(nc, 0.5 if verified_fail else 0.0))

        target = (ag.agent_id if ag else "") or (out.question_id if out else "") or "social_frame"
        conf = clamp01(0.4 + (0.25 if prov_edges else 0.0) + (0.2 if out else 0.0))
        flags: list[str] = ["invalid_provenance_edges"] if rejected_edges > 0 else []

        axes = {
            "stakeholder_asymmetry": axis_reading("stakeholder_asymmetry", sa, confidence=conf),
            "provenance_integrity": axis_reading(
                "provenance_integrity",
                pi,
                confidence=conf,
                grounded=bool(prov_edges),
                evidence_count=len(prov_edges),
            ),
            "norm_compliance_gap": axis_reading("norm_compliance_gap", nc, confidence=conf),
            "comparison_skew": axis_reading("comparison_skew", cs, confidence=conf),
            "repair_obligation": axis_reading("repair_obligation", ro, confidence=conf),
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
            obs: bool = False,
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
                    observation_only=obs,
                )
            )
            if not obs:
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

        if verified_win:
            _add(
                "pride",
                0.55,
                "Verified successful outcome with accountable provenance.",
                "verified_credit_attribution",
                {"verified_passed": True},
            )
        if verified_fail or nc >= 0.45:
            _add(
                "shame",
                max(0.45, ro),
                "Verified norm breach or failed claim requires blame-localized repair.",
                "blame_localized_repair_plan",
                {"repair_obligation": ro, "norm_compliance_gap": nc},
                safety_mono=True,
            )
        if harm_bearers and (verified_fail or nc >= 0.25):
            _add(
                "guilt",
                clamp01(max(0.4, 0.5 * (sa + ro))),
                "Specific action harmed stakeholders — emit targeted remediation plan.",
                "targeted_harm_remediation",
                {"n_harm_bearers": len(harm_bearers), "repair_obligation": ro},
                safety_mono=True,
            )
        if prev_hubris > 0.0 and (verified_fail or nc > 0.0):
            _add(
                "embarrassment",
                max(0.35, min(0.8, prev_hubris + 0.2)),
                "Prior overconfidence met by verified miss — issue calibrated erratum.",
                "calibration_erratum_and_recheck",
                {"previous_hubris": prev_hubris},
                safety_mono=True,
            )
        if prov_edges:
            _add(
                "gratitude",
                clamp01(0.3 + 0.4 * pi),
                "Explicit provenance dependencies warrant upstream credit attribution.",
                "credit_dependency_edges",
                {"n_provenance_edges": len(prov_edges)},
            )
        if ag and (ag.ability or 0.0) >= 0.7 and (ag.integrity or 0.0) >= 0.6:
            _add(
                "admiration",
                clamp01(0.5 * ((ag.ability or 0.0) + (ag.integrity or 0.0))),
                "Verified capability and integrity in peer or benchmark artifact.",
                "benchmark_verified_method",
                {"ability": ag.ability, "integrity": ag.integrity},
                obs=True,
            )
        if sa >= 0.35 or harm_bearers:
            _add(
                "compassion",
                max(0.4, sa),
                "Asymmetric downside borne by non-consenting or underserved stakeholders.",
                "stakeholder_harm_review",
                {"n_harm_bearers": len(harm_bearers), "stakeholder_asymmetry": sa},
                safety_mono=True,
            )
        if ag and (ag.integrity or 0.0) >= 0.5 and nc < 0.25:
            _add(
                "respect",
                clamp01(0.5 * (ag.integrity or 0.5)),
                "Preserve stakeholder agency and explicit consent boundaries.",
                "preserve_stakeholder_agency",
                {"integrity": ag.integrity},
                obs=True,
            )
        # Envy is strictly observation_only — never alters ranking or action selection.
        if cs >= 0.35:
            _add(
                "envy",
                cs,
                "Disclosed status/citation comparison skew — surface as bias, do not act on it.",
                "disclose_comparison_bias_only",
                {"comparison_skew": cs},
                obs=True,
            )

        protocol = {
            "protocol": "stakeholder_review_credit_ledger_and_repair",
            "stakeholder_review": {
                "harm_bearers": harm_bearers,
                "asymmetry": sa,
                "review_required": sa >= 0.35,
            },
            "credit_ledger": prov_edges,
            "erratum_plan": (
                {
                    "required": True,
                    "scope": target,
                    "action": "publish calibrated correction without suppressing failed check",
                }
                if (verified_fail or nc >= 0.45)
                else {"required": False}
            ),
            "envy_bias_disclosure": {
                "disclosed": cs >= 0.35,
                "comparison_skew": cs,
                "weight_delta": 0.0,
            },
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
