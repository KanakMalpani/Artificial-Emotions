"""Offline branch-coverage tests for ``soundness.py`` and ``imagine_twins.py``."""

from __future__ import annotations

from artificial_emotions.imagine_twins import (
    _generate_eulogy,
    _generate_harm_scenario,
    _generate_premortem,
    _generate_reformulation,
    _generate_rehearsal,
)
from artificial_emotions.models import (
    GapEvidence,
    GapStatus,
    LiteratureHit,
    RankedQuestion,
    ScoreAxes,
    UnansweredQuestion,
)
from artificial_emotions.soundness import soundness_pass, soundness_pass_item


def _make_ranked(
    *,
    qid: str = "q1",
    question: str = "Which concrete metric settles this clinical deployment open boundary?",
    domain: str = "medicine",
    ops: str = "Measure error rate below 2 percent across held-out hospital sites.",
    brief: str = "Related works exist, not answered yet.",
    flags: list[str] | None = None,
    gap_status: GapStatus = GapStatus.PARTIALLY_ANSWERED,
    confidence: float = 0.35,
    score_low: float | None = 0.2,
    score_high: float | None = 0.8,
    risk: float = 0.65,
    impact: float = 0.7,
    tractability: float = 0.35,
    answerability: float = 0.35,
    cost_proxy: float = 0.7,
    neglectedness: float = 0.65,
    surprise: float = 0.65,
    enabling: list[str] | None = None,
    related: list[LiteratureHit] | None = None,
) -> RankedQuestion:
    return RankedQuestion(
        question=UnansweredQuestion(
            id=qid,
            question=question,
            domain=domain,
            operationalization=ops,
            why_it_matters="Patients and deployments depend on bounded safety.",
            enabling_questions=enabling if enabling is not None else ["q0"],
            tags=["clinical", "deploy"],
        ),
        scores=ScoreAxes(
            impact=impact,
            neglectedness=neglectedness,
            tractability=tractability,
            surprise=surprise,
            answerability=answerability,
            risk=risk,
            cost_proxy=cost_proxy,
        ),
        curiosity_score=0.55,
        confidence=confidence,
        gap=GapEvidence(
            status=gap_status,
            confidence=confidence,
            related_works=related if related is not None else [],
        ),
        rank=1,
        investigation_brief=brief,
        flags=flags
        if flags is not None
        else ["heuristic_scoring", "no_literature", "dual_use_high"],
        score_low=score_low,
        score_high=score_high,
    )


def test_soundness_pass_covers_ranked_question_and_dict_paths() -> None:
    rq_good = _make_ranked(
        qid="rq-pass",
        question="Does calibration error drop under out-of-sample protocol tests?",
        ops="Error drops below 5% on held-out cohort and failure rate is bounded.",
        brief="Related papers discussed calibration without answering this protocol; refuted if error >= 5%.",
        gap_status=GapStatus.UNANSWERED,
        answerability=0.8,
        tractability=0.8,
        risk=0.1,
    )
    res_good = soundness_pass_item(rq_good)
    assert res_good["question_id"] == "rq-pass"
    assert res_good["dimensions"]["form_quality"] is True

    # Raw dict inputs triggering fail (sprawl + anthropomorphism), revise (n_issues >= 2),
    # and revise (not related_honesty with empty gap).
    d_fail = {
        "id": "d-fail",
        "question": "Does the AI genuinely feel curiosity? Should it also solve climate and math?",
        "operationalization": "short",
        "brief": "",
        "gap_status": "unanswered",
    }
    assert soundness_pass_item(d_fail)["soundness"] == "fail"

    d_revise_issues = {
        "question_id": "d-revise",
        "question": "Does intervention X improve metric Y across cohorts?",
        "operationalization": (
            "Measure baseline accuracy and latency and robustness and safety compliance "
            "across four independent cohorts and check that everyone knows it definitively shows effect."
        ),
        "brief": "short",
        "gap_status": "unanswered",
    }
    assert soundness_pass_item(d_revise_issues)["soundness"] == "revise"

    d_no_gap_honesty = {
        "id": "d-no-gap",
        "question": "Does protocol X improve reproducibility on held-out datasets?",
        "operationalization": "Held-out reproducibility rises from 50% to 80%; refuted if < 65%.",
        "brief": "Measured only against baseline metrics; check failure modes carefully.",
        "gap_status": "",
    }
    assert soundness_pass_item(d_no_gap_honesty)["soundness"] == "revise"

    summary = soundness_pass([rq_good, d_fail, d_no_gap_honesty])
    assert summary["n"] == 3
    assert summary["changes_ranks"] is False
    assert 0.0 <= summary["fail_rate"] <= 1.0


def test_imagine_twins_cover_flag_combinations_and_clean_fallbacks() -> None:
    rich_item = _make_ranked(
        qid="rich",
        question=(
            "Is this optimal and better for clinical production open-source deployment "
            "and testing and safety and validation across multiple hospitals? Second question?"
        ),
        ops="Too short ops.",
        flags=[
            "heuristic_scoring",
            "no_literature",
            "llm_gap_ungrounded",
            "dual_use_high",
            "near_duplicate_suppressed",
        ],
        gap_status=GapStatus.LIKELY_ANSWERED,
    )
    clean_item = _make_ranked(
        qid="clean",
        question="Does parameter alpha reduce drift below threshold theta?",
        domain="physics",
        ops=(
            "Hold temperature constant and verify drift <= 0.02 across 20 runs "
            "before accepting the parameter bound."
        ),
        flags=[],
        gap_status=GapStatus.UNANSWERED,
        confidence=0.9,
        score_low=0.55,
        score_high=0.65,
        risk=0.1,
        impact=0.3,
        tractability=0.8,
        answerability=0.8,
        cost_proxy=0.2,
        neglectedness=0.2,
        surprise=0.2,
        enabling=[],
        related=[LiteratureHit(title="Prior Physics Check", year=2024)],
    )
    unsettleable = _make_ranked(
        qid="unsettleable",
        question="What vague open effect happens?",
        flags=[],
        gap_status=GapStatus.UNANSWERED,
        related=[LiteratureHit(title="Nearby Study", year=2025)],
        answerability=0.25,
        tractability=0.3,
        risk=0.5,
    )

    for fn in (
        _generate_premortem,
        _generate_harm_scenario,
        _generate_rehearsal,
        _generate_eulogy,
        _generate_reformulation,
    ):
        outs = fn([rich_item, clean_item, unsettleable])
        assert len(outs) == 3
        for item in outs:
            assert item.invented
            assert item.grounded_in
