"""Aesthetic Family Engine (4 emotions): ArtifactGraph, MDL parsimony & ECHO dissonance.

Covers all 4 ``aesthetic`` catalog emotions (``elegance``, ``sublimity``,
``dissonance``, ``parsimony``). Strictly rank-preserving (``changes_ranks = False``).
"""

from __future__ import annotations

import re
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

__all__ = ["AESTHETIC_EMOTION_IDS", "AestheticFamilyEngine"]

AESTHETIC_EMOTION_IDS: tuple[str, ...] = (
    "elegance",
    "sublimity",
    "dissonance",
    "parsimony",
    "harmony",
)


def _artifact_stats(inp: AffectiveInput) -> dict[str, Any]:
    art = inp.artifact
    if art is not None:
        text = art.text or " ".join(art.claims)
        tokens = re.findall(r"[a-zA-Z0-9_]+", text.lower())
        clauses = max(1, text.count(";") + text.count("?") + text.count("\n") + 1)
        n_nodes = max(len(art.nodes), len(art.claims), clauses)
        n_contradict = len(art.contradictions) + sum(
            1 for e in art.edges if len(e) == 3 and e[2] == "contradicts"
        )
        n_edges = max(len(art.edges), n_contradict)
        prior_len = art.prior_description_len or max(len(tokens), 1)
        cur_len = max(1, len(tokens))
        compression_ratio = max(0.0, (prior_len - cur_len) / max(1, prior_len))
        domains_bridged = len(art.domains_bridged)
        target = art.artifact_id or "artifact"
    else:
        top = inp.curiosity_items[0]
        ops = top.question.operationalization or ""
        text = f"{top.question.question} {ops}"
        tokens = re.findall(r"[a-zA-Z0-9_]+", text.lower())
        clauses = max(1, top.question.question.count("?") + ops.count(";"))
        n_nodes = max(1, clauses)
        n_contradict = int(float(top.metadata.get("judge_disagreement_entropy") or 0.0) >= 0.35)
        n_edges = n_contradict
        compression_ratio = 0.25 if len(ops) <= 140 and clauses == 1 else 0.05
        domains_bridged = 1
        target = top.question.id

    unique_ratio = len(set(tokens)) / max(1, len(tokens))
    return {
        "target": target,
        "n_tokens": len(tokens),
        "clauses": clauses,
        "n_nodes": n_nodes,
        "n_edges": n_edges,
        "n_contradict": n_contradict,
        "unique_ratio": unique_ratio,
        "compression_ratio": compression_ratio,
        "domains_bridged": domains_bridged,
    }


class AestheticFamilyEngine:
    """Structural artifact critique (MDL parsimony, compression elegance, ECHO dissonance)."""

    family = "aesthetic"
    emotion_ids = AESTHETIC_EMOTION_IDS

    def assess(self, inp: AffectiveInput) -> FamilyAssessment:
        if inp.artifact is None and not inp.curiosity_items:
            return empty_frame_assessment(
                self.family, "Requires artifact or curiosity_items frame."
            )

        st = _artifact_stats(inp)
        mdl_economy = clamp01(
            1.0 - min(1.0, (st["clauses"] - 1) * 0.22 + (1.0 - st["unique_ratio"]) * 0.4)
        )
        comp_progress = clamp01(
            max(st["compression_ratio"], 0.45 * mdl_economy if st["n_tokens"] >= 6 else 0.0)
        )
        echo_dissonance = clamp01(st["n_contradict"] * 0.4 + (0.2 * max(0, st["clauses"] - 2)))
        unification_reach = clamp01(
            0.35 * max(0, st["domains_bridged"] - 1)
            + (0.25 if st["n_nodes"] >= 3 and st["n_contradict"] == 0 else 0.0)
        )

        conf = 0.65 if inp.artifact is not None else 0.5
        axes = {
            "mdl_economy": axis_reading("mdl_economy", mdl_economy, confidence=conf),
            "compression_progress": axis_reading(
                "compression_progress", comp_progress, confidence=conf
            ),
            "echo_dissonance": axis_reading("echo_dissonance", echo_dissonance, confidence=conf),
            "unification_reach": axis_reading(
                "unification_reach", unification_reach, confidence=conf
            ),
        }
        ax_map = {k: v.value for k, v in axes.items()}

        activations: list[EmotionActivation] = []
        directives: list[ActionDirective] = []

        def _add(eid: str, w: float, because: str, role: str, ev_data: dict[str, Any]) -> None:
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
                    observation_only=True,
                )
            )
            directives.append(
                make_directive(
                    family=self.family,
                    operator=role,
                    target=st["target"],
                    rationale=because,
                    drivers=[eid],
                    claims_not=["value_profile_override", "rank_mutation"],
                )
            )

        if mdl_economy >= 0.55 and st["n_tokens"] >= 4:
            _add(
                "parsimony",
                mdl_economy,
                "Minimal clause count and low redundancy preserve coverage cleanly.",
                "flag_redundant_clauses",
                {"clauses": st["clauses"], "mdl_economy": mdl_economy},
            )
        if comp_progress >= 0.35 and echo_dissonance < 0.3:
            _add(
                "elegance",
                comp_progress,
                "High structural compression with internal coherence.",
                "highlight_high_compression_structure",
                {"compression_progress": comp_progress},
            )
        if echo_dissonance >= 0.2:
            _add(
                "dissonance",
                echo_dissonance,
                "Contradicting edges or multi-clause structural tension detected.",
                "localize_contradicting_seams",
                {"n_contradict": st["n_contradict"], "clauses": st["clauses"]},
            )
        if unification_reach >= 0.35:
            _add(
                "sublimity",
                unification_reach,
                "Cross-domain structural unification across multiple graph regions.",
                "surface_cross_domain_unification",
                {"domains_bridged": st["domains_bridged"]},
            )
        if echo_dissonance < 0.15 and st["clauses"] <= 2 and mdl_economy >= 0.55:
            _add(
                "harmony",
                clamp01(0.5 * mdl_economy + 0.3 * (1.0 - echo_dissonance)),
                "Global structural coherence with zero contradicting seams.",
                "verify_coherence_against_edge_cases",
                {"echo_dissonance": echo_dissonance, "mdl_economy": mdl_economy},
            )

        protocol = {
            "protocol": "compress_and_unify",
            "artifact_graph": {
                "n_nodes": st["n_nodes"],
                "n_edges": st["n_edges"],
                "n_contradictions": st["n_contradict"],
            },
            "compression_proposals": (
                ["Split multi-clause bundle into minimal independent claims."]
                if st["clauses"] >= 3
                else []
            ),
            "contradiction_seams": (list(inp.artifact.contradictions) if inp.artifact else []),
            "unification_bridges": (list(inp.artifact.domains_bridged) if inp.artifact else []),
            "changes_ranks": False,
            "coverage_preserved": True,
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
