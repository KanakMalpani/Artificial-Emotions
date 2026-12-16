"""Collect a retrospective longitudinal OpenAlex outcome stream (v1.1-cal)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(_ROOT / "src"))

from artificial_emotions.calibration_collect import (  # noqa: E402
    collect_corpus_questions,
    collect_longitudinal_events,
    write_longitudinal_jsonl,
)
from artificial_emotions.calibration_eval import evaluate_calibration_stream  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Collect retrospective longitudinal OpenAlex outcome JSONL for calibration eval"
    )
    parser.add_argument(
        "--out",
        default="evals/fixtures/longitudinal_openalex_v1.jsonl",
        help="Output JSONL path",
    )
    parser.add_argument("--cutoff-year", type=int, default=2021)
    parser.add_argument("--per-page", type=int, default=25)
    parser.add_argument("--sleep-s", type=float, default=0.05)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args(argv)

    questions = collect_corpus_questions()
    events = collect_longitudinal_events(
        questions,
        cutoff_year=args.cutoff_year,
        per_page=args.per_page,
        sleep_s=args.sleep_s,
        workers=args.workers,
        progress=True,
    )
    out_path = write_longitudinal_jsonl(events, args.out)
    metrics = evaluate_calibration_stream(
        out_path,
        dataset_origin="retrospective_openalex",
    )
    print(
        json.dumps(
            {
                "ok": True,
                "out": str(out_path),
                "n_questions": len(questions),
                "n_events": len(events),
                "metrics": metrics,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
