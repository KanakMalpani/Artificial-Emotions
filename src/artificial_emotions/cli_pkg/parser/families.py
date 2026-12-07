"""Argparse definitions for the 6-family Emotional Layer and per-emotion deepening."""

from __future__ import annotations

import argparse

__all__ = ["add_families_parsers"]


def _add_context_flags(p: argparse.ArgumentParser) -> None:
    p.add_argument("--family", default=None, help="Optional family filter")
    p.add_argument("--text", default="", help="Artifact/claim/plan text to evaluate")
    p.add_argument("--goal", default="", help="Goal description")
    p.add_argument("--risk", type=float, default=None, help="Risk sample in [0, 1]")
    p.add_argument("--deadline", type=int, default=None, help="Deadline steps remaining")
    p.add_argument("--decay", type=float, default=0.0, help="Value decay rate past deadline")
    p.add_argument("--confidence", type=float, default=None, help="Stated confidence in [0, 1]")
    p.add_argument("--outcome", default="", help="Outcome label (e.g. passed | failed)")
    p.add_argument("--comparison-skew", type=float, default=None, help="Social comparison skew")
    p.add_argument("--json", action="store_true", help="Emit JSON")


def add_families_parsers(sub: argparse._SubParsersAction) -> None:
    """Register ``families``, ``assess``, and ``deepen`` top-level subcommands."""
    fam_p = sub.add_parser(
        "families",
        help="List all 6 emotion-family engines and their 60 catalog emotions",
    )
    fam_p.add_argument("--json", action="store_true", help="Emit JSON")

    assess_p = sub.add_parser(
        "assess",
        help="Assess a situation across all 6 emotion-family engines (computational affect)",
    )
    _add_context_flags(assess_p)

    deepen_p = sub.add_parser(
        "deepen",
        help="Deepen any of the 60 individual emotions into multi-depth probes, falsifiers & coping tiers",
    )
    deepen_p.add_argument("emotion", help="Emotion ID (or 'list' to list all 60)")
    deepen_p.add_argument("target", nargs="?", default="", help="Optional target description")
    deepen_p.add_argument(
        "--depth",
        type=int,
        default=1,
        choices=[1, 2, 3],
        help="Probe tree depth (1=5 probes, 2=11 probes, 3=15 probes)",
    )
    deepen_p.add_argument(
        "--ops",
        "--operationalization",
        dest="operationalization",
        default="",
        help="Operational success criteria (numeric thresholds auto-flip into falsifiers)",
    )
    _add_context_flags(deepen_p)
