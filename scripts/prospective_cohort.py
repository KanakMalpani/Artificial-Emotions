"""CLI wrapper for pre-registered prospective longitudinal calibration cohorts."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(_ROOT / "src"))

from artificial_emotions.prospective_cohort import (  # noqa: E402
    audit_prospective_cohort,
    log_prospective_outcome,
    register_prospective_cohort,
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Manage a tamper-evident prospective calibration cohort (register | log | audit)"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_reg = sub.add_parser("register", help="Freeze baseline predictions and write manifest.json")
    p_reg.add_argument("--cohort-dir", required=True)
    p_reg.add_argument("--profile", default="humanity_default")
    p_reg.add_argument("--registered-at", default=None)

    p_log = sub.add_parser("log", help="Log a dated prospective outcome")
    p_log.add_argument("--cohort-dir", required=True)
    p_log.add_argument("--question-id", required=True)
    p_log.add_argument(
        "--result",
        required=True,
        choices=["worked", "partial_progress", "null", "abandoned"],
    )
    p_log.add_argument("--rater-id", required=True)
    p_log.add_argument("--evidence-url", default="")
    p_log.add_argument("--notes", default="")
    p_log.add_argument("--ts", default=None)

    p_aud = sub.add_parser("audit", help="Audit integrity and compute out-of-sample metrics")
    p_aud.add_argument("--cohort-dir", required=True)
    p_aud.add_argument("--n-bins", type=int, default=5)

    args = parser.parse_args(argv)
    if args.cmd == "register":
        out = register_prospective_cohort(
            args.cohort_dir,
            profile_name=args.profile,
            registered_at=args.registered_at,
        )
        print(json.dumps(out, indent=2))
        return 0
    if args.cmd == "log":
        ev = log_prospective_outcome(
            args.cohort_dir,
            question_id=args.question_id,
            result=args.result,
            rater_id=args.rater_id,
            evidence_url=args.evidence_url,
            notes=args.notes,
            ts=args.ts,
        )
        print(ev.model_dump_json(indent=2))
        return 0

    report = audit_prospective_cohort(args.cohort_dir, n_bins=args.n_bins)
    print(json.dumps(report, indent=2))
    return 0 if report.get("integrity_ok") else 2


if __name__ == "__main__":
    raise SystemExit(main())
