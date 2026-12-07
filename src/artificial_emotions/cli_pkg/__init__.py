"""CLI entry point and command dispatch.

Public surface stays ``artificial_emotions.cli`` — this package is the
implementation behind it. Parser definitions live in ``parser/`` (stable
``build_parser`` facade), handlers in ``commands/``.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable

from artificial_emotions.cli_pkg.commands import (
    _assess,
    _compare_profiles,
    _critique_brief,
    _decompose,
    _deepen,
    _discover,
    _dream,
    _emotions,
    _eval,
    _explore,
    _export,
    _families,
    _imagine,
    _loop,
    _memory,
    _preferences,
    _profiles,
    _run_engine,
    _serve,
    _spark,
    _stance,
    _surprise_worksheet,
    _validate,
    _voi_worksheet,
)
from artificial_emotions.cli_pkg.parser import build_parser

__all__ = ["build_parser", "main"]

Handler = Callable[[argparse.Namespace], int]

# `run` is absent on purpose — it is the fallback when no subcommand matches.
_DISPATCH: dict[str, Handler] = {
    "serve": _serve,
    "spark": _spark,
    "profiles": _profiles,
    "preferences": _preferences,
    "compare-profiles": _compare_profiles,
    "critique-brief": _critique_brief,
    "decompose": _decompose,
    "discover": _discover,
    "voi-worksheet": _voi_worksheet,
    "surprise-worksheet": _surprise_worksheet,
    "eval": _eval,
    "export": _export,
    "explore": _explore,
    "loop": _loop,
    "stance": _stance,
    "imagine": _imagine,
    "validate": _validate,
    "emotions": _emotions,
    "epistemic": _emotions,
    "families": _families,
    "assess": _assess,
    "deepen": _deepen,
    "memory": _memory,
    "dream": _dream,
}


def _subcommand_names(parser: argparse.ArgumentParser) -> set[str]:
    """Read subcommand names off the parser instead of hardcoding them.

    Keeps the bare-flag fallback below in sync automatically — a new subcommand
    used to need editing in two places.
    """
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            return set(action.choices)
    return set()


# Affect subcommands live under the `emotions` group, which reads awkwardly now
# that the binary is also called `emotions` (`emotions emotions mix …`). Promote
# them to the top level; the grouped forms keep working.
_AFFECT_SHORTCUTS = frozenset({"cues", "catalog", "mix", "annotate", "elicit", "pack"})


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    parser = build_parser()

    if argv and argv[0] in _AFFECT_SHORTCUTS:
        argv = ["emotions", *argv]

    # Bare flags → default `run` so `emotions --domain ai` still works.
    known = _subcommand_names(parser) | {"-h", "--help"}
    if not argv or argv[0] not in known:
        argv = ["run", *argv]

    args = parser.parse_args(argv)
    handler = _DISPATCH.get(args.command, _run_engine)
    return handler(args)
