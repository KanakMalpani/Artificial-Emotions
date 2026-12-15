"""Tests for v1.1-cal out-of-sample calibration harness and fail-closed proof gate."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from artificial_emotions.calibration_eval import evaluate_calibration_stream
from artificial_emotions.eval_report import build_calibration_report

_ROOT = Path(__file__).resolve().parents[1]


def _make_real_stream(*, n_questions: int = 80, repeat_every: int = 10) -> list[dict]:
    domains = ("ai", "biology", "climate")
    rows: list[dict] = []
    for i in range(n_questions):
        qid = f"q-{i:03d}"
        dom = domains[i % len(domains)]
        worked = i % 2 == 0
        pred = 0.85 if worked else 0.15
        result = "worked" if worked else "null"
        lo, hi = (0.7, 1.0) if worked else (0.0, 0.3)
        rows.append(
            {
                "ts": f"2026-02-{(i % 28) + 1:02d}T10:00:00Z",
                "event_type": "outcome",
                "profile_name": "humanity_default",
                "domain": dom,
                "question_id": qid,
                "curiosity_score": pred,
                "labels": {"result": result},
                "metadata": {"score_low": lo, "score_high": hi},
            }
        )
        if i % repeat_every == 0:
            rows.append(
                {
                    "ts": f"2026-02-{(i % 28) + 1:02d}T18:00:00Z",
                    "event_type": "outcome",
                    "profile_name": "humanity_default",
                    "domain": dom,
                    "question_id": qid,
                    "curiosity_score": pred,
                    "labels": {"result": result},
                    "metadata": {"score_low": lo, "score_high": hi},
                }
            )
    return rows


def test_calibration_math_split_and_no_accuracy_key():
    fixture = _ROOT / "evals" / "fixtures" / "longitudinal_calibration_sample_v1.jsonl"
    out = evaluate_calibration_stream(fixture, dataset_origin="synthetic_fixture", n_bins=5)

    assert "accuracy" not in json.dumps(out).lower() or "single_accuracy_percent" in json.dumps(out)
    assert "accuracy" not in out
    assert out["honesty"] == "calibration_diagnostics_not_proof"
    assert out["split"]["strategy"] == "temporal_question_id_grouped_60_40"
    assert out["split"]["question_id_overlap"] == 0
    assert out["split"]["n_train_questions"] == 7
    assert out["split"]["n_heldout_questions"] == 5
    assert out["n_repeat_outcomes"] == 2
    assert out["n_distinct_domains"] == 3

    assert out["brier_score"] is not None and 0.0 <= out["brier_score"] < 0.1
    assert out["ece"] is not None and 0.0 <= out["ece"] < 0.25
    assert len(out["bins"]) == 5
    assert out["winkler_interval_score"] is not None
    assert out["empirical_band_coverage"] == 1.0
    assert out["spearman_rank_corr"] is not None and out["spearman_rank_corr"] > 0.8

    # Fail-closed proof gate must stay False for synthetic fixture and < 30 heldout questions.
    assert out["proof_gate_met"] is False
    assert any("synthetic_fixture" in r for r in out["unmet_requirements"])


def test_winkler_penalizes_miss_and_spearman_handles_ties():
    events = [
        # Earliest 3 go to train split
        {
            "ts": "2026-01-01T00:00:00Z",
            "event_type": "outcome",
            "domain": "ai",
            "question_id": "t1",
            "curiosity_score": 0.2,
            "labels": {"result": "null"},
        },
        {
            "ts": "2026-01-02T00:00:00Z",
            "event_type": "outcome",
            "domain": "ai",
            "question_id": "t2",
            "curiosity_score": 0.5,
            "labels": {"result": "partial_progress"},
        },
        {
            "ts": "2026-01-03T00:00:00Z",
            "event_type": "outcome",
            "domain": "ai",
            "question_id": "t3",
            "curiosity_score": 0.8,
            "labels": {"result": "worked"},
        },
        # Last 2 go to heldout: tied predictions vs worked/null with out-of-band interval
        {
            "ts": "2026-01-04T00:00:00Z",
            "event_type": "outcome",
            "domain": "ai",
            "question_id": "h1",
            "curiosity_score": 0.5,
            "labels": {"result": "worked"},
            "metadata": {"score_low": 0.2, "score_high": 0.4},
        },
        {
            "ts": "2026-01-05T00:00:00Z",
            "event_type": "outcome",
            "domain": "bio",
            "question_id": "h2",
            "curiosity_score": 0.5,
            "labels": {"result": "null"},
            "metadata": {"score_low": 0.0, "score_high": 0.2},
        },
    ]
    out = evaluate_calibration_stream(events, dataset_origin="unknown")
    assert out["split"]["n_heldout_questions"] == 2
    assert out["empirical_band_coverage"] == 0.5
    # h1 misses upper bound 0.4 with target 1.0 -> width 0.2 + (2/0.2)*(0.6) = 6.2; h2 hits -> 0.2 -> avg 3.2
    assert abs(out["winkler_interval_score"] - 3.2) < 1e-4
    # Constant tied predictions -> zero rank variance -> spearman is None
    assert out["spearman_rank_corr"] is None


def test_proof_gate_fails_unless_all_four_requirements_met():
    stream = _make_real_stream(n_questions=80, repeat_every=10)

    bad_origin = evaluate_calibration_stream(stream, dataset_origin="synthetic_fixture")
    assert bad_origin["proof_gate_met"] is False

    real_ok = evaluate_calibration_stream(stream, dataset_origin="real_longitudinal")
    assert real_ok["split"]["n_heldout_questions"] == 32
    assert real_ok["n_repeat_outcomes"] >= 5
    assert real_ok["n_distinct_domains"] == 3
    assert real_ok["proof_gate_met"] is True
    assert real_ok["unmet_requirements"] == []


def test_build_calibration_report_and_cli_metrics_flag():
    fixture = _ROOT / "evals" / "fixtures" / "longitudinal_calibration_sample_v1.jsonl"
    report = build_calibration_report(fixture, include_metrics=True)
    assert "calibration_metrics" in report
    assert report["calibration_metrics"]["proof_gate_met"] is False
    assert "not calibrated" in report["honesty"].lower()

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "artificial_emotions.cli",
            "eval",
            "calibration",
            "--path",
            str(fixture),
            "--metrics",
            "--json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    parsed = json.loads(proc.stdout)
    assert parsed["calibration_metrics"]["split"]["question_id_overlap"] == 0
    assert parsed["calibration_metrics"]["proof_gate_met"] is False
