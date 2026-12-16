"""Tamper-evident pre-registered prospective calibration cohort workflow (v1.1-cal).

Supports three operations for gathering genuine prospective outcomes without
retrospective hindsight leakage or fabricated labels:
1. ``register_prospective_cohort``: freeze predicted baseline scores before
   outcomes exist and store a SHA-256 commitment in ``manifest.json``.
2. ``log_prospective_outcome``: validate and append dated human/lab outcomes
   strictly *after* ``registered_at`` with non-synthetic ``rater_id`` attribution.
3. ``audit_prospective_cohort``: verify the baseline SHA-256 and outcome
   provenance, then run ``evaluate_calibration_stream`` fail-closed.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from artificial_emotions.calibration_collect import collect_corpus_questions
from artificial_emotions.calibration_eval import evaluate_calibration_stream
from artificial_emotions.models import (
    Domain,
    GapStatus,
    UnansweredQuestion,
    ValueProfile,
)
from artificial_emotions.preference_events import PreferenceEvent, append_preference_event
from artificial_emotions.scoring import (
    aggregate_curiosity,
    confidence_from_signals,
    heuristic_score,
    score_uncertainty_band,
)
from artificial_emotions.timeutil import parse_iso, utc_now_iso

__all__ = [
    "COHORT_SCHEMA_VERSION",
    "FORBIDDEN_RATER_IDS",
    "VALID_PROSPECTIVE_RESULTS",
    "audit_prospective_cohort",
    "log_prospective_outcome",
    "register_prospective_cohort",
]

COHORT_SCHEMA_VERSION = "prospective_cohort.v1"
VALID_PROSPECTIVE_RESULTS = frozenset({"worked", "partial_progress", "null", "abandoned"})
FORBIDDEN_RATER_IDS = frozenset({"", "synthetic", "bot", "auto", "mock", "fake", "fixture"})


def _hash_lines(lines: Sequence[str]) -> str:
    canonical = "\n".join(line.strip() for line in lines if line.strip())
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _load_manifest(cohort_dir: str | Path) -> tuple[Path, Path, dict[str, Any]]:
    base = Path(cohort_dir)
    manifest_path = base / "manifest.json"
    cohort_path = base / "cohort.jsonl"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Missing manifest.json in {base}")
    if not cohort_path.is_file():
        raise FileNotFoundError(f"Missing cohort.jsonl in {base}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    return manifest_path, cohort_path, manifest


def register_prospective_cohort(
    cohort_dir: str | Path,
    *,
    questions: Sequence[UnansweredQuestion] | None = None,
    profile_name: str = "humanity_default",
    registered_at: str | None = None,
) -> dict[str, Any]:
    """Freeze pre-outcome baseline predictions and commit to ``manifest.json``."""
    base = Path(cohort_dir)
    manifest_path = base / "manifest.json"
    cohort_path = base / "cohort.jsonl"
    if manifest_path.exists():
        raise FileExistsError(f"Cohort already registered at {manifest_path}")

    reg_ts = (registered_at or utc_now_iso()).strip()
    if parse_iso(reg_ts) is None:
        raise ValueError(f"Invalid registered_at ISO-8601 timestamp: {reg_ts!r}")

    corpus = list(questions) if questions is not None else collect_corpus_questions()
    if not corpus:
        raise ValueError("Cannot register an empty question cohort")

    profile = ValueProfile(name=profile_name)
    base.mkdir(parents=True, exist_ok=True)
    if cohort_path.exists():
        cohort_path.unlink()

    baseline_lines: list[str] = []
    question_ids: list[str] = []
    question_domains: dict[str, str] = {}

    for q in corpus:
        dom = q.domain.value if isinstance(q.domain, Domain) else str(q.domain)
        axes = heuristic_score(q, GapStatus.UNKNOWN_WITH_CAVEAT, 0, 0.0, profile)
        raw_score = aggregate_curiosity(axes, profile)
        conf = confidence_from_signals(
            None,
            0.25,
            0,
            heuristic=True,
            gap_status=GapStatus.UNKNOWN_WITH_CAVEAT,
        )
        lo, hi = score_uncertainty_band(raw_score, conf, heuristic=True)
        ev = PreferenceEvent(
            ts=reg_ts,
            event_type="note",
            profile_name=profile_name,
            domain=dom,
            question_id=q.id,
            question_text=q.question,
            curiosity_score=round(min(1.0, raw_score), 4),
            score_axes={
                "impact": round(axes.impact, 4),
                "neglectedness": round(axes.neglectedness, 4),
                "tractability": round(axes.tractability, 4),
                "surprise": round(axes.surprise, 4),
            },
            metadata={
                "dataset_origin": "prospective_baseline",
                "score_low": round(min(1.0, lo), 4),
                "score_high": round(min(1.0, hi), 4),
            },
        )
        append_preference_event(cohort_path, ev)
        baseline_lines.append(ev.model_dump_json())
        question_ids.append(q.id)
        question_domains[q.id] = dom

    baseline_sha256 = _hash_lines(baseline_lines)
    manifest: dict[str, Any] = {
        "schema_version": COHORT_SCHEMA_VERSION,
        "registered_at": reg_ts,
        "profile_name": profile_name,
        "baseline_count": len(baseline_lines),
        "baseline_sha256": baseline_sha256,
        "question_ids": question_ids,
        "question_domains": question_domains,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return {
        "ok": True,
        "cohort_dir": str(base),
        "manifest_path": str(manifest_path),
        "cohort_path": str(cohort_path),
        "manifest": manifest,
    }


def log_prospective_outcome(
    cohort_dir: str | Path,
    *,
    question_id: str,
    result: str,
    rater_id: str,
    evidence_url: str = "",
    notes: str = "",
    ts: str | None = None,
) -> PreferenceEvent:
    """Validate and append one real prospective outcome strictly after ``registered_at``."""
    _, cohort_path, manifest = _load_manifest(cohort_dir)

    qid = question_id.strip()
    registered_qids = set(manifest.get("question_ids") or [])
    if qid not in registered_qids:
        raise ValueError(f"Unregistered question_id {qid!r} for cohort {cohort_dir}")

    result_norm = result.strip().lower()
    if result_norm not in VALID_PROSPECTIVE_RESULTS:
        valid = ", ".join(sorted(VALID_PROSPECTIVE_RESULTS))
        raise ValueError(f"Invalid result {result!r}; expected one of: {valid}")

    rater_clean = rater_id.strip()
    if rater_clean.lower() in FORBIDDEN_RATER_IDS:
        raise ValueError(f"Forbidden or empty rater_id {rater_id!r}")

    reg_dt = parse_iso(manifest.get("registered_at"))
    ev_ts = (ts or utc_now_iso()).strip()
    ev_dt = parse_iso(ev_ts)
    if reg_dt is None or ev_dt is None:
        raise ValueError(
            f"Invalid timestamp: registered_at={manifest.get('registered_at')!r}, ts={ev_ts!r}"
        )
    if ev_dt <= reg_dt:
        raise ValueError(
            f"Outcome timestamp {ev_ts!r} must be strictly after registered_at {manifest.get('registered_at')!r}"
        )

    domains_map = manifest.get("question_domains") or {}
    domain = domains_map.get(qid)
    ev = PreferenceEvent(
        ts=ev_ts,
        event_type="outcome",
        profile_name=str(manifest.get("profile_name") or "humanity_default"),
        domain=str(domain) if domain else None,
        question_id=qid,
        labels={"result": result_norm},
        notes=notes,
        metadata={
            "dataset_origin": "real_longitudinal",
            "rater_id": rater_clean,
            "evidence_url": evidence_url.strip(),
            "manifest_sha256": str(manifest.get("baseline_sha256") or ""),
        },
    )
    return append_preference_event(cohort_path, ev)


def audit_prospective_cohort(
    cohort_dir: str | Path,
    *,
    n_bins: int = 5,
) -> dict[str, Any]:
    """Verify baseline SHA-256 and outcome provenance, then run fail-closed calibration."""
    _, cohort_path, manifest = _load_manifest(cohort_dir)
    lines = [line for line in cohort_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    baseline_count = int(manifest.get("baseline_count") or 0)
    expected_sha = str(manifest.get("baseline_sha256") or "")
    reg_dt = parse_iso(manifest.get("registered_at"))
    registered_qids = set(manifest.get("question_ids") or [])

    integrity_errors: list[str] = []
    if len(lines) < baseline_count:
        integrity_errors.append(
            f"cohort.jsonl truncated: expected >= {baseline_count} baseline lines, found {len(lines)}"
        )
    else:
        actual_sha = _hash_lines(lines[:baseline_count])
        if actual_sha != expected_sha:
            integrity_errors.append(
                f"baseline_sha256 mismatch: expected {expected_sha}, got {actual_sha}"
            )

    for offset, raw_line in enumerate(lines[baseline_count:], start=baseline_count + 1):
        try:
            ev = PreferenceEvent.model_validate_json(raw_line)
        except Exception as exc:  # noqa: BLE001
            integrity_errors.append(f"line {offset}: invalid event ({exc})")
            continue
        if (ev.event_type or "").lower() != "outcome":
            integrity_errors.append(
                f"line {offset}: expected event_type='outcome', got {ev.event_type!r}"
            )
        qid = (ev.question_id or "").strip()
        if qid not in registered_qids:
            integrity_errors.append(f"line {offset}: unregistered question_id {qid!r}")
        ev_dt = parse_iso(ev.ts)
        if reg_dt is None or ev_dt is None or ev_dt <= reg_dt:
            integrity_errors.append(f"line {offset}: outcome ts {ev.ts!r} not after registered_at")
        meta = ev.metadata or {}
        rater = str(meta.get("rater_id") or "").strip().lower()
        if rater in FORBIDDEN_RATER_IDS:
            integrity_errors.append(f"line {offset}: forbidden/missing rater_id {rater!r}")
        if str(meta.get("manifest_sha256") or "") != expected_sha:
            integrity_errors.append(f"line {offset}: manifest_sha256 mismatch")
        result = str((ev.labels or {}).get("result") or "").strip().lower()
        if result not in VALID_PROSPECTIVE_RESULTS:
            integrity_errors.append(f"line {offset}: invalid result {result!r}")

    integrity_ok = len(integrity_errors) == 0
    origin = "real_longitudinal" if integrity_ok else "unverified_prospective"
    metrics = evaluate_calibration_stream(
        cohort_path,
        profile_name=str(manifest.get("profile_name") or "humanity_default"),
        n_bins=n_bins,
        dataset_origin=origin,
    )
    return {
        "ok": integrity_ok,
        "integrity_ok": integrity_ok,
        "integrity_errors": integrity_errors,
        "manifest": manifest,
        "calibration_metrics": metrics,
    }
