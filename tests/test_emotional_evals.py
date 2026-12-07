"""Behavioral contract for `emotions eval affect` (offline, no accuracy %)."""

from __future__ import annotations

import json
from pathlib import Path

from artificial_emotions.cli_pkg.commands.evaluation import _eval
from artificial_emotions.cli_pkg.parser import build_parser as parser_build_parser
from artificial_emotions.emotional_evals import run_emotional_layer_eval
from artificial_emotions.evals import default_fixtures_dir, load_fixtures
from tests.test_cli_parser_split import _TOP_LEVEL, _subparsers

_CATEGORIES = {
    "frame_silence",
    "safety_monotonicity",
    "cross_family_algebra",
    "multi_turn_hysteresis",
    "anti_manipulation_guard",
    "catalog_role_completeness",
}
_EVAL_CHOICES = (
    "spotcheck",
    "elicit",
    "gap-status",
    "report",
    "cooccur",
    "calibration",
    "affect",
)
_BANNED_PHRASE = "".join(("i", " ", "feel"))
_RESULT_KEYS = ("diagnostics", "suite_summary", "honesty", "claims_not")


def _fixture_payload() -> dict:
    path = default_fixtures_dir() / "emotional_layer_eval_v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    return data


def _walk_keys(obj: object):
    if isinstance(obj, dict):
        for key, value in obj.items():
            yield key
            yield from _walk_keys(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from _walk_keys(item)


def _walk_strings(obj: object):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from _walk_strings(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from _walk_strings(item)


def test_result_key_order_honesty_and_no_accuracy_key():
    result = run_emotional_layer_eval()
    assert list(result)[:2] == ["diagnostics", "suite_summary"]
    assert tuple(result) == _RESULT_KEYS
    assert result["honesty"] == "behavioral_contract_eval_not_calibrated"
    claims = result["claims_not"]
    assert isinstance(claims, list)
    for phrase in ("phenomenal feeling", "calibrated accuracy", "EVSI", "biometric ERS"):
        assert phrase in claims
    assert "accuracy" not in set(_walk_keys(result))
    summary = result["suite_summary"]
    assert list(summary) == ["cases", "failed", "categories"]
    assert isinstance(summary["cases"], int)
    assert isinstance(summary["failed"], int)
    assert isinstance(summary["categories"], list)
    assert "%" not in json.dumps(summary)
    for row in result["diagnostics"]:
        assert list(row) == ["id", "category", "ok", "reason"]
        assert isinstance(row["ok"], bool)
        assert isinstance(row["reason"], str)


def test_fixture_has_sixteen_cases_and_six_categories():
    cases = _fixture_payload()["cases"]
    assert isinstance(cases, list)
    assert len(cases) >= 16
    assert {case["category"] for case in cases} == _CATEGORIES
    for case in cases:
        assert case["kind"] in {"grounded", "adversarial", "perturbation"}
        assert isinstance(case["expect"], dict)
    blob = json.dumps(cases)
    assert _BANNED_PHRASE not in blob.lower()
    assert (
        "\\u200b"
        in Path(default_fixtures_dir() / "emotional_layer_eval_v1.json").read_text(encoding="utf-8")
        or "\u200b" in blob
    )


def test_load_fixtures_skips_emotional_layer_names(tmp_path: Path):
    leak = {
        "case_id": "emotional_layer_should_skip",
        "gold_status": "unanswered",
        "question": {
            "id": "emotional_layer_should_skip",
            "question": "Should a behavioral-contract file enter the spot-check?",
            "operationalization": "Count loaded case ids.",
            "why_it_matters": "Filename guard.",
        },
    }
    kept = {
        "case_id": "ordinary_spot",
        "gold_status": "unanswered",
        "question": {
            "id": "ordinary_spot",
            "question": "Keep ordinary spot-check rows.",
            "operationalization": "Present after the guard.",
        },
    }
    (tmp_path / "emotional_layer_eval_v1.json").write_text(
        json.dumps([leak]),
        encoding="utf-8",
    )
    (tmp_path / "spot.json").write_text(json.dumps([kept]), encoding="utf-8")

    loaded = load_fixtures(tmp_path)
    names = [case.case_id for case in loaded]
    assert names == ["ordinary_spot"]
    assert all(not name.startswith("emotional_layer_") for name in names)

    default_names = []
    for case in load_fixtures():
        default_names.append(case.case_id)
        extra = getattr(case, "name", None)
        if extra:
            default_names.append(str(extra))
    assert all(not name.startswith("emotional_layer_") for name in default_names)
    assert (default_fixtures_dir() / "emotional_layer_eval_v1.json").is_file()


def test_eval_affect_choice_leaves_top_level_unchanged():
    parser = parser_build_parser()
    names = set(_subparsers(parser).choices)
    assert names == _TOP_LEVEL
    for choice in _EVAL_CHOICES:
        parsed = parser.parse_args(["eval", choice])
        assert parsed.command == "eval"
        assert parsed.eval_cmd == choice
    assert parser.parse_args(["eval"]).eval_cmd == "spotcheck"


def test_eval_affect_prints_json(capsys):
    parser = parser_build_parser()
    args = parser.parse_args(["eval", "affect"])
    assert _eval(args) == 0
    payload = json.loads(capsys.readouterr().out)
    assert list(payload)[:2] == ["diagnostics", "suite_summary"]
    assert payload["honesty"] == "behavioral_contract_eval_not_calibrated"


def test_real_eval_suite_passes_all_twenty_plus_cases_across_six_categories():
    result = run_emotional_layer_eval()
    summary = result["suite_summary"]
    assert summary["failed"] == 0
    assert summary["cases"] >= 20
    assert set(summary["categories"]) == _CATEGORIES
    assert all(row["ok"] is True for row in result["diagnostics"])
    for category in _CATEGORIES:
        cat_rows = [row for row in result["diagnostics"] if row["category"] == category]
        assert cat_rows
        assert all(row["ok"] is True for row in cat_rows)


def test_malformed_or_failing_fixture_reports_failure(tmp_path):
    bad_fixture = tmp_path / "bad_eval.json"
    bad_fixture.write_text(
        json.dumps(
            {
                "cases": [
                    {
                        "id": "bad_catalog_check",
                        "category": "catalog_role_completeness",
                        "kind": "grounded",
                        "expect": {"check": "unknown_catalog_check"},
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    result = run_emotional_layer_eval(bad_fixture)
    assert result["suite_summary"]["failed"] >= 1
    assert result["diagnostics"][0]["ok"] is False
    assert "accuracy" not in set(_walk_keys(result))
