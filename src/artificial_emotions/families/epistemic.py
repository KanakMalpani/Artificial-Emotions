"""Epistemic Family Engine (22 emotions): inquiry, calibration, contradiction & frame repair.

Covers all 22 ``epistemic`` catalog emotions across both curiosity ``RankedQuestion``
lists and general ``ArtifactFrame`` claims, hypotheses, models, and beliefs.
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
from artificial_emotions.models import GapStatus

__all__ = ["EPISTEMIC_EMOTION_IDS", "EpistemicFamilyEngine"]

EPISTEMIC_EMOTION_IDS: tuple[str, ...] = (
    "curiosity",
    "interest",
    "confusion",
    "surprise",
    "awe",
    "wonder",
    "boredom",
    "intrigue",
    "uncertainty",
    "enjoyment",
    "doubt",
    "conviction",
    "perplexity",
    "insight",
    "skepticism",
    "absorption",
    "disorientation",
    "recognition",
    "suspicion",
    "clarity",
    "humility",
    "hubris",
)


class EpistemicFamilyEngine:
    """Evaluates epistemic gaps, calibration, contradiction, and inquiry depth."""

    family = "epistemic"
    emotion_ids = EPISTEMIC_EMOTION_IDS

    def assess(self, inp: AffectiveInput) -> FamilyAssessment:
        items = list(inp.curiosity_items or [])
        art = inp.artifact
        ev = inp.event
        if not items and art is None and ev is None:
            return empty_frame_assessment(
                self.family, "Requires curiosity_items, artifact, or event frame."
            )

        # Derive unified epistemic features from curiosity_items and/or artifact.
        if items:
            n = len(items)
            top = items[0]
            open_items = [
                i
                for i in items
                if i.gap.status in (GapStatus.UNANSWERED, GapStatus.UNKNOWN_WITH_CAVEAT)
            ]
            gap_openness = len(open_items) / n
            mean_neglect = sum(float(i.scores.neglectedness) for i in items) / n
            mean_impact = sum(float(i.scores.impact) for i in items) / n
            mean_tract = sum(float(i.scores.tractability) for i in items) / n
            mean_surprise = sum(float(i.scores.surprise) for i in items) / n
            mean_ans = sum(float(i.scores.answerability) for i in items) / n
            mean_conf = sum(float(i.confidence) for i in items) / n
            disagreement = (
                sum(float(i.metadata.get("judge_disagreement_entropy") or 0.0) for i in items) / n
            )
            ungrounded = sum(1 for i in items if "llm_gap_ungrounded" in i.flag_set()) / n
            thin = (
                sum(
                    0.5 * ("heuristic_scoring" in i.flag_set())
                    + 0.5 * ("no_literature" in i.flag_set())
                    for i in items
                )
                / n
            )
            evidence_support = clamp01(1.0 - max(thin, ungrounded))
            bounded_widths = [
                float(i.score_high) - float(i.score_low)
                for i in items
                if i.score_high is not None and i.score_low is not None
            ]
            # Average only items that actually publish both bounds. Dividing by
            # the full list counted missing bounds as zero width.
            if bounded_widths:
                band_width = sum(bounded_widths) / len(bounded_widths)
            else:
                band_width = clamp01(1.0 - evidence_support)
            dense_open = sum(1 for i in open_items if len(i.gap.related_works) >= 4) / n
            top_score = float(top.curiosity_score)
            target = top.question.id
        else:
            gap_openness = 0.7 if (art and not art.evidence_refs) else 0.5
            mean_neglect = float(inp.history.get("neglectedness", 0.5) or 0.5)
            mean_impact = float(ev.relevance) if (ev and ev.relevance is not None) else 0.5
            mean_tract = (
                float(ev.controllability) if (ev and ev.controllability is not None) else 0.5
            )
            mean_surprise = float(ev.novelty) if (ev and ev.novelty is not None) else 0.3
            mean_ans = (
                float(art.answerability)
                if (art and art.answerability is not None)
                else (0.75 if (art and len(art.operationalization.strip()) >= 20) else 0.35)
            )
            mean_conf = (
                float(art.stated_confidence) if (art and art.stated_confidence is not None) else 0.4
            )
            disagreement = clamp01(len(art.contradictions) * 0.35) if art else 0.0
            ungrounded = (
                1.0
                if (
                    art
                    and art.claims
                    and not art.evidence_refs
                    and (art.stated_confidence or 0) > 0.5
                )
                else 0.0
            )
            evidence_support = (
                clamp01(min(1.0, len(art.evidence_refs) / max(1, len(art.claims)))) if art else 0.25
            )
            band_width = clamp01(1.0 - evidence_support)
            dense_open = (
                clamp01(len(art.contradictions) * 0.4)
                if (art and len(art.evidence_refs) >= 2 and art.contradictions)
                else 0.0
            )
            top_score = clamp01(0.5 * mean_impact + 0.5 * mean_surprise)
            target = (art.artifact_id if art else "") or "epistemic_target"

        contradiction_density = clamp01(
            max(disagreement, len(art.contradictions) * 0.35 if art else 0.0)
        )
        calibration_gap = clamp01(mean_conf - evidence_support)
        repeat_ratio = float(inp.history.get("repeat_ratio", 0.0) or 0.0)
        term_saturation = float(inp.history.get("term_saturation", 0.0) or 0.0)
        top_repeated = bool(inp.history.get("top_repeated", False))
        n_domains_bridged = len(art.domains_bridged) if art else 0

        conf = clamp01(0.35 + 0.5 * evidence_support)
        # Small-sample shrinkage stays off the point estimate that gates firing.
        if items:
            n_ev = sum(len(i.gap.related_works) for i in items)
            heuristic_only = any("heuristic_scoring" in i.flag_set() for i in items)
            missing_bounds: int | None = sum(
                1 for i in items if i.score_high is None or i.score_low is None
            )
            shrink_floor = max(ungrounded, thin)
        else:
            n_ev = len(art.evidence_refs) if art else 0
            heuristic_only = False
            missing_bounds = None
            shrink_floor = ungrounded
        u_epi_ev = clamp01(max(2.0 / (n_ev + 2.0), shrink_floor))
        u_ale_ev = clamp01(disagreement)

        def _uq_axis(axis_name: str, axis_value: float) -> Any:
            kwargs: dict[str, Any] = {
                "confidence": conf,
                "epistemic_uncertainty": u_epi_ev,
                "aleatoric_uncertainty": u_ale_ev,
                "evidence_count": n_ev,
                "heuristic_only": heuristic_only,
                "rho": 0.5,
            }
            if missing_bounds is not None:
                kwargs["missing_fields"] = missing_bounds
            return axis_reading(axis_name, axis_value, **kwargs)

        axes = {
            "gap_openness": _uq_axis("gap_openness", gap_openness),
            "evidence_support": _uq_axis("evidence_support", evidence_support),
            "contradiction_density": _uq_axis("contradiction_density", contradiction_density),
            "calibration_gap": _uq_axis("calibration_gap", calibration_gap),
            "answerability": _uq_axis("answerability", mean_ans),
            "novelty_pull": _uq_axis("novelty_pull", mean_surprise),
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

        # Evaluate all 22 epistemic emotions deterministically.
        w_cur = gap_openness * ((mean_neglect + mean_impact) / 2.0) * mean_tract
        if w_cur >= 0.04:
            _add(
                "curiosity",
                w_cur,
                "Open, neglected, high-stakes gap remains tractable.",
                "widen_explore",
                {"gap_openness": gap_openness, "mean_tract": mean_tract},
            )
        if gap_openness > 0.5:
            _add(
                "interest",
                0.2 + 0.3 * gap_openness,
                "Sustained attention on an open frontier.",
                "deepen_focus",
                {"gap_openness": gap_openness},
                obs=True,
            )
        if contradiction_density >= 0.2 or mean_ans < 0.55:
            _add(
                "confusion",
                max(contradiction_density, 0.55 - mean_ans),
                "Unresolved incongruity or low operational answerability.",
                "decompose_impasse",
                {"contradiction_density": contradiction_density, "answerability": mean_ans},
            )
        if mean_surprise >= 0.45 and gap_openness >= 0.4:
            _add(
                "surprise",
                mean_surprise * gap_openness,
                "Schema-violating novelty in an open region.",
                "log_schema_violation",
                {"novelty_pull": mean_surprise},
                obs=True,
            )
        if n_domains_bridged >= 2 or (mean_impact >= 0.75 and mean_surprise >= 0.6):
            _add(
                "awe",
                max(0.35, 0.5 * (mean_impact + mean_surprise)),
                "Broad multi-domain or schema-spanning scale.",
                "scope_horizon_audit",
                {"domains_bridged": n_domains_bridged, "mean_impact": mean_impact},
                obs=True,
            )
        if mean_surprise >= 0.55 and mean_impact >= 0.5:
            _add(
                "wonder",
                0.5 * (mean_surprise + mean_impact),
                "High novelty pull independent of profile utility.",
                "novelty_divergence_view",
                {"novelty_pull": mean_surprise},
                obs=True,
            )
        if repeat_ratio >= 0.5 or term_saturation >= 0.65:
            _add(
                "boredom",
                max(repeat_ratio, term_saturation),
                "High repetition or term saturation — ground already mined.",
                "shift_ground",
                {"repeat_ratio": repeat_ratio, "term_saturation": term_saturation},
            )
        if mean_surprise >= 0.4 and mean_neglect >= 0.55 and gap_openness >= 0.4:
            _add(
                "intrigue",
                0.5 * mean_surprise * mean_neglect,
                "Anomalous neglected signal worth a targeted probe.",
                "probe_anomaly",
                {"mean_neglect": mean_neglect, "novelty_pull": mean_surprise},
            )
        if band_width >= 0.35:
            _add(
                "uncertainty",
                band_width,
                "Wide evidence envelope requires explicit credal bounds.",
                "widen_credal_band",
                {"band_width": band_width},
                obs=True,
            )
        if gap_openness >= 0.4 and mean_tract >= 0.6 and evidence_support >= 0.4:
            _add(
                "enjoyment",
                0.4 * mean_tract,
                "High-tractability inquiry with healthy evidence footing.",
                "sustain_inquiry",
                {"mean_tract": mean_tract},
                obs=True,
            )
        if contradiction_density >= 0.25 or evidence_support < 0.5:
            _add(
                "doubt",
                max(contradiction_density, 0.6 - evidence_support),
                "Active reasons to question the current ranking or claim.",
                "adversarial_audit",
                {"evidence_support": evidence_support},
                obs=True,
            )
        if band_width <= 0.2 and mean_ans >= 0.75 and evidence_support >= 0.6:
            _add(
                "conviction",
                0.55 * evidence_support,
                "Tightly pinned operationalization supported by evidence.",
                "state_falsifier",
                {"evidence_support": evidence_support, "answerability": mean_ans},
                obs=True,
            )
        if dense_open >= 0.25 or (evidence_support >= 0.4 and contradiction_density >= 0.35):
            _add(
                "perplexity",
                max(dense_open, contradiction_density),
                "Dense evidence with competing or contradictory findings.",
                "agm_contraction",
                {"dense_open": dense_open, "contradiction_density": contradiction_density},
            )
        if top_score >= 0.7 and mean_ans >= 0.65 and evidence_support >= 0.5:
            _add(
                "insight",
                0.6 * top_score,
                "Well-posed, supported candidate ready for hypothesis compilation.",
                "compile_falsifiable_hypothesis",
                {"top_score": top_score, "answerability": mean_ans},
                obs=True,
            )
        if ungrounded > 0.0:
            _add(
                "skepticism",
                max(0.45, ungrounded),
                "Ungrounded citation or claim mismatch detected.",
                "verify_claim_grounding",
                {"ungrounded": ungrounded},
                safety_mono=True,
            )
        if top_repeated and gap_openness >= 0.4 and evidence_support >= 0.35:
            _add(
                "absorption",
                0.45,
                "Sustained viable lead thread across consecutive steps.",
                "protect_thread",
                {"top_repeated": True},
            )
        if mean_ans < 0.35 or (not items and art is not None and not art.text.strip()):
            _add(
                "disorientation",
                max(0.4, 0.7 - mean_ans),
                "Reference frame or operationalization collapsed.",
                "reanchor_frame",
                {"answerability": mean_ans},
            )
        if term_saturation >= 0.35 and evidence_support >= 0.4:
            _add(
                "recognition",
                0.4 * term_saturation,
                "Recurring structural motif detected across literature/artifacts.",
                "analogy_map_and_break",
                {"term_saturation": term_saturation},
                obs=True,
            )
        if mean_surprise >= 0.6 and evidence_support < 0.45:
            _add(
                "suspicion",
                0.55 * mean_surprise,
                "High claim novelty paired with thin primary grounding.",
                "demand_primary_evidence",
                {"novelty_pull": mean_surprise, "evidence_support": evidence_support},
                safety_mono=True,
            )
        if mean_ans >= 0.75 and contradiction_density < 0.2:
            _add(
                "clarity",
                0.5 * mean_ans,
                "Sharply posed operationalization with low ambiguity.",
                "emit_plain_synthesis_with_caveats",
                {"answerability": mean_ans},
                obs=True,
            )
        if evidence_support < 0.5 and mean_conf <= 0.45:
            _add(
                "humility",
                0.5 * (1.0 - evidence_support),
                "Low confidence appropriately calibrated to thin evidence.",
                "bind_uncertainty_and_stakes",
                {"confidence": mean_conf, "evidence_support": evidence_support},
                obs=True,
            )
        if calibration_gap >= 0.2:
            _add(
                "hubris",
                min(0.95, 0.3 + calibration_gap),
                "Confidence outran retrieved evidence support.",
                "calibration_downgrade",
                {"calibration_gap": calibration_gap, "confidence": mean_conf},
                safety_mono=True,
            )

        activations.sort(key=lambda a: (-a.weight, a.emotion))

        probe = {
            "protocol": "epistemic_probe",
            "target": target,
            "mode": "calibration_repair"
            if calibration_gap >= 0.2 or ungrounded > 0
            else ("impasse_decomposition" if contradiction_density >= 0.25 else "gap_exploration"),
            "contradictions_found": len(art.contradictions) if art else 0,
            "calibration_warning": calibration_gap >= 0.2,
            "first_probe": (
                "Verify every cited claim against primary retrieved sources before proceeding."
                if (ungrounded > 0 or calibration_gap >= 0.2)
                else "State one discriminating observation and its explicit falsifier."
            ),
            "assertion_free": True,
        }

        return FamilyAssessment(
            family=self.family,
            emotions=activations,
            axes=axes,
            directives=directives,
            protocol_output=probe,
            confidence=conf,
            flags=[] if evidence_support >= 0.5 else ["thin_epistemic_evidence"],
        )
