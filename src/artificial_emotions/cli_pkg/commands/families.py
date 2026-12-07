"""CLI handlers for the 6-family Emotional Layer and 60-emotion deepening."""

from __future__ import annotations

import argparse
import json
from typing import Any

__all__ = ["_assess", "_deepen", "_families"]


def _build_input_from_args(args: argparse.Namespace) -> Any:
    from artificial_emotions.emotional_core import (
        AffectiveInput,
        AgentFrame,
        ArtifactFrame,
        EventFrame,
        GoalFrame,
        OutcomeFrame,
    )

    text = (getattr(args, "text", None) or "").strip()
    goal_text = (getattr(args, "goal", None) or "").strip()
    risk = getattr(args, "risk", None)
    deadline = getattr(args, "deadline", None)
    decay = float(getattr(args, "decay", 0.0) or 0.0)
    confidence = getattr(args, "confidence", None)
    outcome_res = (getattr(args, "outcome", None) or "").strip()
    skew = getattr(args, "comparison_skew", None)

    event = (
        EventFrame(
            summary=text or goal_text or "cli_event",
            risk_samples=[float(risk)] if risk is not None else [],
        )
        if (risk is not None or text)
        else None
    )
    goal = (
        GoalFrame(
            goal_id="cli_goal",
            description=goal_text or text,
            importance=0.7 if goal_text else None,
            control=0.7 if goal_text else None,
            deadline_steps=deadline,
            decay_rate_past_deadline=decay,
        )
        if (goal_text or deadline is not None)
        else None
    )
    artifact = (
        ArtifactFrame(
            artifact_id="cli_artifact",
            text=text,
            claims=[text] if text else [],
            stated_confidence=float(confidence) if confidence is not None else None,
        )
        if text
        else None
    )
    agent = AgentFrame(agent_id="cli_agent", comparison_skew=skew) if skew is not None else None
    outcome = (
        OutcomeFrame(
            question_id="cli_target",
            result=outcome_res,
            verified_passed=outcome_res.lower() in {"passed", "success", "confirmed"},
        )
        if outcome_res
        else None
    )
    return AffectiveInput(
        event=event,
        goal=goal,
        agent=agent,
        artifact=artifact,
        outcome=outcome,
    )


def _families(args: argparse.Namespace) -> int:
    from artificial_emotions.families import list_families

    payload = list_families()
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
        return 0
    print(f"Emotion families ({payload['count']}, {payload['total_emotions']} total emotions):")
    for row in payload["families"]:
        print(f"  {row['family']:12s} ({row['count']}): {', '.join(row['emotions'])}")
    print(f"\nHonesty: {payload['honesty']}")
    return 0


def _assess(args: argparse.Namespace) -> int:
    from artificial_emotions.emotional_core import assess_situation
    from artificial_emotions.errors import CuriosityError
    from artificial_emotions.families import run_family

    inp = _build_input_from_args(args)
    fam = (getattr(args, "family", None) or "").strip().lower() or None
    try:
        if fam:
            out = run_family(fam, inp).model_dump(mode="json")
        else:
            out = assess_situation(inp).model_dump(mode="json")
    except CuriosityError as exc:
        print(f"error: {exc}")
        return 2

    if getattr(args, "json", False):
        print(json.dumps(out, indent=2))
        return 0

    if fam:
        print(f"[{out['family']}] confidence={out['confidence']:.2f}")
        for em in out.get("emotions") or []:
            print(
                f"  - {em['emotion']} ({em['weight']:.2f}): {em['action_role']} — {em['because']}"
            )
    else:
        print(f"Emotional Layer assessment ({len(out['active_emotions'])} active emotions):")
        for em in out["active_emotions"][:8]:
            print(
                f"  - [{em['family']}] {em['emotion']} ({em['weight']:.2f}): "
                f"{em['action_role']} — {em['because']}"
            )
    print(f"Honesty: {out['honesty']}")
    return 0


def _deepen(args: argparse.Namespace) -> int:
    from artificial_emotions.deepen import deepen_emotion, list_deepened_emotions
    from artificial_emotions.errors import CuriosityError

    emotion = (getattr(args, "emotion", "") or "").strip().lower()
    fam = (getattr(args, "family", None) or "").strip().lower() or None
    if not emotion or emotion == "list":
        try:
            payload = list_deepened_emotions(family=fam)
        except CuriosityError as exc:
            print(f"error: {exc}")
            return 2
        if getattr(args, "json", False):
            print(json.dumps(payload, indent=2))
            return 0
        print(f"Deepened emotions ({payload['count']}):")
        for row in payload["emotions"]:
            print(f"  {row['emotion']:16s} [{row['family']:11s}] {row['action_operator']}")
        return 0

    target = (getattr(args, "target", None) or getattr(args, "text", None) or "").strip()
    depth = int(getattr(args, "depth", 1) or 1)
    operationalization = (getattr(args, "operationalization", "") or "").strip()
    inp = _build_input_from_args(args)
    has_frames = any(
        getattr(inp, f) is not None for f in ("event", "goal", "agent", "artifact", "outcome")
    )
    try:
        res = deepen_emotion(
            emotion,
            target=target,
            operationalization=operationalization,
            depth=depth,
            affective_input=inp if has_frames else None,
        ).model_dump(mode="json")
    except CuriosityError as exc:
        print(f"error: {exc}")
        return 2

    if getattr(args, "json", False):
        print(json.dumps(res, indent=2))
        return 0

    print(f"[{res['family']}/{res['emotion']}] {res['core_question']}")
    if res.get("theoretical_anchor"):
        print(f"  anchor:     {res['theoretical_anchor']}")
    print(
        f"  operator:   {res['action_operator']} | depth={res['depth']} ({res['probe_count']} probes)"
    )
    print(
        f"  first_step: [{res['discriminating_step']['branch']}] {res['first_step']} "
        f"(cost={res['discriminating_step']['expected_cost_band']})"
    )
    for p in res["probes"]:
        print(f"  · {p['branch']}: {p['question']}")
        for child in p.get("children", []):
            indent = "    " if child.get("depth_level", 2) == 2 else "      "
            print(f"{indent}- [d{child.get('depth_level', 2)}] {child['question']}")
    if res.get("coping_ladder"):
        print("  coping_ladder:")
        for tier in res["coping_ladder"]:
            mark = "*" if tier.get("active") else " "
            print(f"   {mark} {tier['tier']} {tier['weight_band']}: {tier['protocol']}")
    if res.get("verifiable_outputs"):
        print(f"  outputs:    {'; '.join(res['verifiable_outputs'])}")
    print(
        f"  guard:      {res['failure_mode_guard']['code']} — {res['failure_mode_guard']['mitigation']}"
    )
    if res["failure_mode_guard"].get("red_flag_indicators"):
        print(f"  red_flags:  {'; '.join(res['failure_mode_guard']['red_flag_indicators'])}")
    print(f"Honesty: {res['honesty']}")
    return 0
