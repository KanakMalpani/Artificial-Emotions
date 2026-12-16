"""Tests for tamper-evident prospective calibration cohort register/log/audit workflow."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from artificial_emotions.models import Domain, UnansweredQuestion
from artificial_emotions.prospective_cohort import (
    audit_prospective_cohort,
    log_prospective_outcome,
    register_prospective_cohort,
)

_ROOT = Path(__file__).resolve().parents[1]


def _make_questions(n: int = 80) -> list[UnansweredQuestion]:
    domains = (Domain.AI, Domain.BIOLOGY, Domain.CLIMATE, Domain.ENERGY)
    out: list[UnansweredQuestion] = []
    for i in range(n):
        dom = domains[i % len(domains)]
        out.append(
            UnansweredQuestion(
                id=f"pq-{i:03d}",
                domain=dom,
                question=f"How reliably does prospective experiment {i} measure measurable effect?",
                operationalization="Compare prospective trial accuracy against pre-registered controls.",
                why_it_matters="Provides non-retrospective empirical calibration ground truth.",
                tags=["prospective", dom.value],
            )
        )
    return out


def test_prospective_register_log_audit_and_proof_gate(tmp_path: Path):
    cohort = tmp_path / "cohort_ok"
    reg = register_prospective_cohort(
        cohort,
        questions=_make_questions(80),
        registered_at="2026-01-01T00:00:00Z",
    )
    assert reg["ok"] is True
    assert reg["manifest"]["baseline_count"] == 80
    assert (cohort / "manifest.json").is_file()
    assert (cohort / "cohort.jsonl").is_file()

    # Refuses duplicate registration over existing manifest.json
    with pytest.raises(FileExistsError):
        register_prospective_cohort(cohort, registered_at="2026-01-02T00:00:00Z")

    # Small number of outcomes passes integrity but keeps proof_gate_met=False
    for i in range(4):
        log_prospective_outcome(
            cohort,
            question_id=f"pq-{i:03d}",
            result="worked" if i % 2 == 0 else "null",
            rater_id="lab_researcher_1",
            evidence_url=f"https://example.org/exp/{i}",
            ts=f"2026-02-{i + 1:02d}T12:00:00Z",
        )
    early_audit = audit_prospective_cohort(cohort)
    assert early_audit["integrity_ok"] is True
    assert early_audit["calibration_metrics"]["dataset_origin"] == "real_longitudinal"
    assert early_audit["calibration_metrics"]["proof_gate_met"] is False

    # Log remaining questions + repeat outcomes across domains -> integrity & proof gate pass
    for i in range(4, 80):
        log_prospective_outcome(
            cohort,
            question_id=f"pq-{i:03d}",
            result="worked" if i % 2 == 0 else "null",
            rater_id="lab_researcher_2",
            ts=f"2026-03-{(i % 28) + 1:02d}T12:00:00Z",
        )
    for i in range(6):
        log_prospective_outcome(
            cohort,
            question_id=f"pq-{i:03d}",
            result="worked" if i % 2 == 0 else "partial_progress",
            rater_id="lab_researcher_1",
            ts=f"2026-04-{i + 1:02d}T12:00:00Z",
        )

    full_audit = audit_prospective_cohort(cohort)
    assert full_audit["integrity_ok"] is True
    assert full_audit["integrity_errors"] == []
    m = full_audit["calibration_metrics"]
    assert m["split"]["question_id_overlap"] == 0
    assert m["split"]["n_heldout_questions"] == 32
    assert m["n_repeat_outcomes"] == 6
    assert m["n_distinct_domains"] == 4
    assert m["proof_gate_met"] is True


def test_prospective_tamper_detection_and_validation_rejections(tmp_path: Path):
    cohort = tmp_path / "cohort_tamper"
    register_prospective_cohort(
        cohort,
        questions=_make_questions(4),
        registered_at="2026-01-01T00:00:00Z",
    )

    with pytest.raises(ValueError, match="Unregistered question_id"):
        log_prospective_outcome(
            cohort,
            question_id="unknown-999",
            result="worked",
            rater_id="alice",
            ts="2026-02-01T00:00:00Z",
        )

    with pytest.raises(ValueError, match="Forbidden or empty rater_id"):
        log_prospective_outcome(
            cohort,
            question_id="pq-000",
            result="worked",
            rater_id="synthetic",
            ts="2026-02-01T00:00:00Z",
        )

    with pytest.raises(ValueError, match="Invalid result"):
        log_prospective_outcome(
            cohort,
            question_id="pq-000",
            result="guessed_yes",
            rater_id="alice",
            ts="2026-02-01T00:00:00Z",
        )

    with pytest.raises(ValueError, match="strictly after registered_at"):
        log_prospective_outcome(
            cohort,
            question_id="pq-000",
            result="worked",
            rater_id="alice",
            ts="2026-01-01T00:00:00Z",
        )

    # Valid outcome, then tamper with line 1 of cohort.jsonl
    log_prospective_outcome(
        cohort,
        question_id="pq-000",
        result="worked",
        rater_id="alice",
        ts="2026-02-01T00:00:00Z",
    )
    jsonl_path = cohort / "cohort.jsonl"
    lines = jsonl_path.read_text(encoding="utf-8").splitlines()
    row0 = json.loads(lines[0])
    row0["curiosity_score"] = 0.9999
    lines[0] = json.dumps(row0)
    jsonl_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    tampered = audit_prospective_cohort(cohort)
    assert tampered["integrity_ok"] is False
    assert any("baseline_sha256 mismatch" in e for e in tampered["integrity_errors"])
    assert tampered["calibration_metrics"]["dataset_origin"] == "unverified_prospective"
    assert tampered["calibration_metrics"]["proof_gate_met"] is False


def test_prospective_cohort_cli_workflow(tmp_path: Path):
    cohort = tmp_path / "cli_cohort"
    script = str(_ROOT / "scripts" / "prospective_cohort.py")
    r_reg = subprocess.run(
        [
            sys.executable,
            script,
            "register",
            "--cohort-dir",
            str(cohort),
            "--registered-at",
            "2026-01-01T00:00:00Z",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    reg_data = json.loads(r_reg.stdout)
    assert reg_data["manifest"]["baseline_count"] == 80

    subprocess.run(
        [
            sys.executable,
            script,
            "log",
            "--cohort-dir",
            str(cohort),
            "--question-id",
            "ai-01",
            "--result",
            "worked",
            "--rater-id",
            "lab_cli",
            "--ts",
            "2026-02-15T10:00:00Z",
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    r_aud = subprocess.run(
        [sys.executable, script, "audit", "--cohort-dir", str(cohort)],
        capture_output=True,
        text=True,
        check=True,
    )
    aud_data = json.loads(r_aud.stdout)
    assert aud_data["integrity_ok"] is True
    assert aud_data["calibration_metrics"]["proof_gate_met"] is False
