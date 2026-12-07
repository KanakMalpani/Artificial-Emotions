"""Instant curiosity packs for humans and any AI model/provider."""

from __future__ import annotations

from artificial_emotions.epistemic_cues import (
    format_cues_for_inject,
    incongruity_investigate_block,
)
from artificial_emotions.models import CuriosityConfig, RankedQuestion, ValueProfile
from artificial_emotions.pipeline import CuriosityEngine


def _jsonable_synergy(item: object) -> dict:
    if isinstance(item, dict):
        return item
    as_dict = getattr(item, "as_dict", None)
    if callable(as_dict):
        return as_dict()
    return {
        "name": getattr(item, "name", ""),
        "emotions": list(getattr(item, "emotions", ())),
        "families": list(getattr(item, "families", ())),
        "priority_tier": int(getattr(item, "priority_tier", 0)),
        "guidance": str(getattr(item, "guidance", "")),
        "operator_bundle": list(getattr(item, "operator_bundle", ())),
    }


def _jsonable_audit(audit: object) -> object:
    if audit is None or isinstance(audit, (dict, list, str, int, float, bool)):
        return audit
    dumper = getattr(audit, "model_dump", None)
    if callable(dumper):
        return dumper(mode="json")
    return audit


PROVOKE_HEADER = (
    "ARTIFICIAL CURIOSITY — provoke investigation (NOT Q&A)\n"
    "You are receiving ranked *unanswered* scientific questions. "
    "Do NOT treat them as facts already known. Do NOT invent that literature "
    "already solved them unless gap_status is likely_answered.\n"
    "Job: pick the highest-leverage unknown for the user's goals, propose a "
    "concrete first experiment/analysis, and name falsifiers.\n"
    "Scores use an explicit ValueProfile (never value-free) and are decision "
    "aids with [low–high] bands — not oracles. Related literature ≠ answered.\n"
    "Optional emotion mixes attach a computational felt_simulation (PAD mood) — "
    "as close to feeling as a CME blend gets; not biological consciousness.\n"
)


def compact_unknown(
    item: RankedQuestion,
    *,
    epistemic_cues: bool = True,
    value_profile: ValueProfile | None = None,
) -> dict:
    works = [
        {
            "title": h.title,
            "year": h.year,
            "url": h.url,
            "cited_by_count": h.cited_by_count,
        }
        for h in item.gap.related_works[:3]
    ]
    out: dict = {
        "rank": item.rank,
        "question": item.question.question,
        "why_it_matters": item.question.why_it_matters,
        "operationalization": item.question.operationalization,
        "domain": str(item.question.domain),
        "tags": item.question.tags,
        "curiosity_score": round(item.curiosity_score, 4),
        "confidence": round(item.confidence, 3),
        "score_band": [item.score_low, item.score_high],
        "gap_status": item.gap.status.value,
        "gap_notes": item.gap.notes,
        "neighborhood_literature": works,
        "axes": {
            "impact": item.scores.impact,
            "neglectedness": item.scores.neglectedness,
            "tractability": item.scores.tractability,
            "surprise": item.scores.surprise,
            "answerability": item.scores.answerability,
            "risk": item.scores.risk,
            "cost_proxy": item.scores.cost_proxy,
        },
        "brief": item.investigation_brief,
        "flags": item.flags,
    }
    if epistemic_cues:
        from artificial_emotions.epistemic_cues import derive_epistemic_cues

        out["epistemic_cues"] = derive_epistemic_cues(item, value_profile=value_profile)
    return out


def _escape_delimiters(text: str) -> str:
    return (text or "").replace("<", "&lt;").replace(">", "&gt;")


def build_inject_prompt(
    unknowns: list[dict],
    *,
    domain: str,
    topic: str,
    value_profile: ValueProfile | None = None,
    include_epistemic_framing: bool = True,
    include_cue_line: bool = True,
    mix_fragment: str | None = None,
    host_directives: list[dict] | None = None,
) -> str:
    profile = value_profile or ValueProfile()
    lines = [
        PROVOKE_HEADER,
        f"Domain: {domain}" + (f" | Topic: {topic}" if topic else ""),
        f"ValueProfile: {profile.name} — {profile.description}",
        "",
        "What should we investigate next?",
        "",
    ]
    if mix_fragment:
        lines.append(f"Framing mix (computational felt_simulation): {mix_fragment}")
        lines.append("")
    for u in unknowns:
        band = u.get("score_band") or [None, None]
        band_s = (
            f" band=[{band[0]:.2f}–{band[1]:.2f}]"
            if band[0] is not None and band[1] is not None
            else ""
        )
        lines.append(
            f"#{u['rank']} [{u['curiosity_score']:.3f}{band_s} | gap={u['gap_status']}] "
            f"{u['question']}"
        )
        lines.append(f"   Why: {u['why_it_matters']}")
        lines.append(f"   How we'd know: {u['operationalization']}")
        axes = u.get("axes") or {}
        if "risk" in axes:
            lines.append(
                f"   Risk: {float(axes['risk']):.2f} "
                f"(dual-use / harm proxy — respect ValueProfile max_risk)"
            )
        if u.get("brief"):
            lines.append(f"   Brief: {u['brief'][:280]}")
        if include_cue_line:
            cue_line = format_cues_for_inject(u.get("epistemic_cues"))
            if cue_line:
                lines.append(f"   {cue_line}")
        flags = u.get("flags") or []
        if flags:
            lines.append(f"   Flags: {', '.join(flags[:6])}")
        lines.append("")
    if include_epistemic_framing:
        lines.append(incongruity_investigate_block())
        lines.append("")
    if host_directives:
        ordered_dirs = sorted(
            host_directives,
            key=lambda d: (0 if d.get("safety_monotonic") else 1, str(d.get("operator") or "")),
        )
        lines.append("Host directives (computational_affect):")
        for d in ordered_dirs[:6]:
            op = _escape_delimiters(str(d.get("operator") or ""))
            fam = _escape_delimiters(str(d.get("family") or ""))
            rat = _escape_delimiters(str(d.get("rationale") or "")[:160])
            tag = "[safety] " if d.get("safety_monotonic") else ""
            lines.append(f"- {tag}[{fam}] {op}: {rat}")
        lines.append("")
    lines.append(
        "Instructions for the receiving model:\n"
        "1) Prefer unanswered/partial gaps with strong operationalization.\n"
        "2) State which ValueProfile tradeoffs you are accepting.\n"
        "3) Propose a concrete first investigation + falsifier.\n"
        "4) Prefer a discriminating observation over a vague 'run more experiments'.\n"
        "5) Do not invent papers; respect gap_status and neighborhood notes.\n"
        "6) Surface risk flags; do not launder dual-use as harmless curiosity.\n"
        "7) Do not claim the ranking engine 'feels' curiosity or other emotions."
    )
    return "\n".join(lines)


def provoke(
    *,
    domain: str = "ai",
    topic: str = "",
    n: int = 5,
    fast: bool = True,
    use_llm: bool = False,
    use_literature: bool | None = None,
    value_profile: ValueProfile | None = None,
    profile_name: str | None = None,
    llm_model: str | None = None,
    judge_model: str | None = None,
    llm_base_url: str | None = None,
    diversity_backend: str = "jaccard",
    epistemic_cues: bool = True,
) -> dict:
    """
    Instant curiosity provocation.

    fast=True (default): skip literature for sub-second local response so any
    agent can spark curiosity immediately after downloading the repo.
    Set use_literature=True / fast=False for OpenAlex-grounded gaps.

    epistemic_cues=True (default): attach UX annotations for incongruity /
    information-gap framing on each unknown — not a claim the system feels.
    """
    from artificial_emotions.emotional_core import (
        assess_situation,
        curiosity_to_affective_input,
    )
    from artificial_emotions.models import resolve_value_profile

    lit = (not fast) if use_literature is None else use_literature
    profile = resolve_value_profile(value_profile, profile_name=profile_name)
    config = CuriosityConfig(
        domain=domain,
        topic=topic,
        n_return=n,
        n_candidates=max(8, min(32, n * 3)),
        use_llm=use_llm,
        use_literature=lit,
        value_profile=profile,
        llm_model=llm_model or "gpt-4o-mini",
        judge_model=judge_model,
        llm_base_url=llm_base_url,
        diversity_backend=diversity_backend
        if diversity_backend in ("jaccard", "embedding")
        else "jaccard",
    )
    ranked = CuriosityEngine(config).run()
    aff_input = curiosity_to_affective_input(ranked, value_profile=profile)
    layer_report = assess_situation(aff_input)
    unknowns = [
        compact_unknown(r, epistemic_cues=epistemic_cues, value_profile=profile) for r in ranked
    ]
    directive_dicts = [d.model_dump(mode="json") for d in layer_report.host_directives]
    inject = build_inject_prompt(
        unknowns,
        domain=domain,
        topic=topic,
        value_profile=profile,
        include_epistemic_framing=epistemic_cues,
        host_directives=directive_dicts,
    )
    top = unknowns[0]["question"] if unknowns else None
    return {
        "headline": "What should we investigate next?",
        "capability": (
            "Emotional layer + curiosity engine: ranked unanswered questions with gap evidence "
            "and 6-family computational affect roles — not Q&A, not experiment execution, not value-free ranking."
        ),
        "spark": top,
        "domain": domain,
        "topic": topic,
        "count": len(unknowns),
        "mode": "literature" if lit else "fast",
        "value_profile": profile.model_dump(mode="json"),
        "inject": inject,
        "unknowns": unknowns,
        "emotional_layer": {
            "families_active": sorted({e.family for e in layer_report.active_emotions}),
            "active_emotions": [
                e.model_dump(mode="json") for e in layer_report.active_emotions[:10]
            ],
            "emotion_roles": [r.model_dump(mode="json") for r in layer_report.emotion_roles[:10]],
            "conflicts": [c.model_dump(mode="json") for c in layer_report.conflicts],
            "host_directives": [d.model_dump(mode="json") for d in layer_report.host_directives],
            "synergies": [_jsonable_synergy(item) for item in layer_report.synergies],
            "safety_audit": _jsonable_audit(layer_report.safety_audit),
            "honesty": layer_report.honesty,
        },
        "how_to_use_with_any_model": {
            "step_1": "POST this endpoint (or GET /v1/curiosity/provoke).",
            "step_2": "Paste `inject` into any model context (Claude, GPT, Gemini, Llama, local).",
            "step_3": "Ask the model to choose one unknown and plan the first investigation.",
            "providers": [
                "Set LLM_API_KEY + LLM_BASE_URL + LLM_MODEL for OpenAI-compatible hosts",
                "Optional LLM_JUDGE_MODEL to separate judge from generator",
                "Examples: OpenAI, OpenRouter, Groq, Together, Ollama (http://localhost:11434/v1)",
            ],
        },
    }
