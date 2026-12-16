"""Tests for retrospective OpenAlex longitudinal collector and bundled v1 dataset."""

from __future__ import annotations

import json
from pathlib import Path

from artificial_emotions.calibration_collect import (
    collect_corpus_questions,
    collect_longitudinal_events,
)
from artificial_emotions.calibration_eval import evaluate_calibration_stream
from artificial_emotions.eval_report import build_calibration_report
from artificial_emotions.models import Domain, LiteratureHit, UnansweredQuestion

_ROOT = Path(__file__).resolve().parents[1]


class _FakeOpenAlexClient:
    def search_works(self, query: str, per_page: int = 25) -> list[LiteratureHit]:
        return [
            LiteratureHit(
                title="Early baseline survey on plasma biomarkers",
                year=2020,
                cited_by_count=20,
                abstract_snippet="This remains unknown and unresolved.",
                url="https://openalex.org/W2020",
                source="openalex",
            ),
            LiteratureHit(
                title=f"We prove and solve {query[:40]} in cohorts",
                year=2023,
                cited_by_count=8,
                abstract_snippet=f"We show and definitively establish results for {query[:40]}.",
                url="https://openalex.org/W2023",
                source="openalex",
            ),
            LiteratureHit(
                title=f"Replication of {query[:40]} outcome biomarker",
                year=2025,
                cited_by_count=3,
                abstract_snippet="Our results show replication across multiple sites.",
                url="https://openalex.org/W2025",
                source="openalex",
            ),
        ][:per_page]


def test_collect_longitudinal_events_offline_time_partition():
    questions = [
        UnansweredQuestion(
            id="test-oa-01",
            domain=Domain.MEDICINE,
            question="How well do plasma p-tau217 biomarkers predict preclinical progression?",
            operationalization="Measure AUROC of plasma p-tau217 vs amyloid PET across longitudinal cohorts.",
            why_it_matters="Enables scalable early neurodegenerative screening.",
            tags=["alzheimer", "biomarker"],
        )
    ]
    events = collect_longitudinal_events(
        questions,
        client=_FakeOpenAlexClient(),
        cutoff_year=2021,
        sleep_s=0.0,
    )
    assert len(events) == 3
    note, wave1, wave2 = events
    assert note.event_type == "note"
    assert note.ts.startswith("2021-")
    assert note.curiosity_score is not None and 0.0 <= note.curiosity_score <= 1.0
    assert note.metadata["dataset_origin"] == "retrospective_openalex"
    assert note.metadata["n_baseline_works"] == 1
    assert wave1.event_type == "outcome" and wave1.ts == "2023-12-31T00:00:00Z"
    assert wave2.event_type == "outcome" and wave2.ts == "2026-06-01T00:00:00Z"
    assert wave1.metadata["n_wave_works"] == 1
    assert wave2.metadata["n_wave_works"] == 1


def test_collect_corpus_questions_has_80_interleaved_across_8_domains():
    corpus = collect_corpus_questions()
    assert len(corpus) == 80
    assert len({q.id for q in corpus}) == 80
    domains = {q.domain.value if isinstance(q.domain, Domain) else str(q.domain) for q in corpus}
    assert len(domains) == 8


def test_bundled_longitudinal_openalex_fixture_passes_structural_and_honesty_gates():
    fixture = _ROOT / "evals" / "fixtures" / "longitudinal_openalex_v1.jsonl"
    assert fixture.is_file()

    rows = [
        json.loads(line)
        for line in fixture.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(rows) == 240

    metrics = evaluate_calibration_stream(fixture, dataset_origin="retrospective_openalex")
    assert metrics["split"]["n_train_questions"] == 48
    assert metrics["split"]["n_heldout_questions"] == 32
    assert metrics["split"]["n_heldout_outcomes"] == 64
    assert metrics["split"]["question_id_overlap"] == 0
    assert metrics["n_repeat_outcomes"] == 80
    assert metrics["n_distinct_domains"] == 8
    assert metrics["brier_score"] is not None
    assert metrics["ece"] is not None
    assert metrics["winkler_interval_score"] is not None
    assert metrics["empirical_band_coverage"] is not None

    # Fails closed ONLY because origin is retrospective_openalex (not prospective real_longitudinal).
    assert metrics["proof_gate_met"] is False
    assert metrics["unmet_requirements"] == [
        "dataset_origin must be 'real_longitudinal' (got 'retrospective_openalex')"
    ]

    report = build_calibration_report(fixture, include_metrics=True)
    assert report["calibration_metrics"]["dataset_origin"] == "retrospective_openalex"
    assert report["calibration_metrics"]["proof_gate_met"] is False
