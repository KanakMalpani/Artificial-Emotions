"""Offline CLI text/JSON formatting tests across families, lenses, preferences, and eval."""

from __future__ import annotations

import json
from pathlib import Path

from artificial_emotions.cli import main


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def test_cli_families_assess_and_deepen_text_and_json(capsys) -> None:
    assert main(["families"]) == 0
    assert "Emotion families" in capsys.readouterr().out

    assert main(["families", "--json"]) == 0
    fam_data = json.loads(capsys.readouterr().out)
    assert fam_data["total_emotions"] == 60

    assert (
        main(
            [
                "assess",
                "--family",
                "basic",
                "--text",
                "High tail risk operation.",
                "--risk",
                "0.7",
                "--confidence",
                "0.9",
            ]
        )
        == 0
    )
    assert "[basic]" in capsys.readouterr().out

    assert (
        main(
            [
                "assess",
                "--text",
                "Clinical deployment gate.",
                "--goal",
                "Ship safe protocol",
                "--deadline",
                "2",
                "--decay",
                "0.5",
                "--outcome",
                "passed",
                "--comparison-skew",
                "0.2",
            ]
        )
        == 0
    )
    assert "Emotional Layer assessment" in capsys.readouterr().out

    assert main(["assess", "--family", "nonexistent_family"]) == 2
    assert "error:" in capsys.readouterr().out

    assert main(["deepen", "list", "--family", "basic"]) == 0
    assert "Deepened emotions" in capsys.readouterr().out

    assert (
        main(
            [
                "deepen",
                "caution",
                "Verify deploy gate",
                "--depth",
                "3",
                "--ops",
                "tail_risk <= 0.10",
                "--risk",
                "0.6",
            ]
        )
        == 0
    )
    deep_out = capsys.readouterr().out
    assert "[volitional/caution]" in deep_out
    assert "coping_ladder:" in deep_out

    assert main(["deepen", "not_an_emotion"]) == 2
    assert "error:" in capsys.readouterr().out


def test_cli_lenses_discover_stance_and_imagine_offline(capsys) -> None:
    corpus = _root() / "examples" / "discovery_corpus_demo.json"
    timesplit = _root() / "examples" / "discovery_corpus_timesplit_demo.json"

    assert main(["discover", "Fish oil", "--corpus", str(corpus)]) == 0
    assert "Swanson ABC" in capsys.readouterr().out

    assert main(["discover", "Fish oil", "--corpus", str(corpus), "--json"]) == 0
    disc = json.loads(capsys.readouterr().out)
    assert disc["ok"] is True

    assert main(["stance", "list"]) == 0
    assert "Stances" in capsys.readouterr().out

    assert main(["stance", "doubt", "--domain", "ai", "--n", "3"]) == 0
    assert "[doubt]" in capsys.readouterr().out

    assert main(["imagine", "list"]) == 0
    assert "Imagination" in capsys.readouterr().out

    assert main(["imagine", "premortem", "--domain", "ai", "--n", "3"]) == 0
    assert "[imagine:premortem]" in capsys.readouterr().out

    assert main(["imagine", "transfer"]) == 2
    assert "transfer requires --seed" in capsys.readouterr().out

    assert (
        main(["imagine", "transfer", "--seed", "Fish oil", "--corpus", str(timesplit), "--n", "3"])
        == 0
    )
    assert "[imagine:transfer]" in capsys.readouterr().out


def test_cli_preferences_and_eval_modes_offline(tmp_path: Path, capsys) -> None:
    prefs = tmp_path / "prefs.jsonl"
    rows = [
        {
            "event_type": "prefer",
            "profile_name": "humanity_default",
            "question_id": "q1",
            "preferred_over_ids": ["q2"],
            "score_axes": {
                "impact": 0.9,
                "neglectedness": 0.8,
                "tractability": 0.7,
                "surprise": 0.6,
            },
        },
        {
            "event_type": "reject",
            "profile_name": "humanity_default",
            "question_id": "q2",
            "score_axes": {
                "impact": 0.2,
                "neglectedness": 0.3,
                "tractability": 0.4,
                "surprise": 0.2,
            },
        },
        {
            "event_type": "outcome",
            "profile_name": "humanity_default",
            "question_id": "q1",
            "score_axes": {
                "impact": 0.9,
                "neglectedness": 0.8,
                "tractability": 0.7,
                "surprise": 0.6,
            },
            "labels": {"result": "positive"},
        },
    ]
    prefs.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    assert (
        main(["preferences", "hints", "--path", str(prefs), "--profile", "humanity_default"]) == 0
    )
    assert "Preference weight hints" in capsys.readouterr().out

    assert (
        main(
            [
                "preferences",
                "hints",
                "--path",
                str(prefs),
                "--profile",
                "humanity_default",
                "--apply",
            ]
        )
        == 0
    )
    assert "applied_profile=" in capsys.readouterr().out

    assert (
        main(["preferences", "summarize", "--path", str(prefs), "--profile", "humanity_default"])
        == 0
    )
    assert "Preference summary" in capsys.readouterr().out

    assert (
        main(["preferences", "suggest-pair", "--candidates", "q1,q2,q3", "--path", str(prefs)]) == 0
    )
    assert "Suggest next pair" in capsys.readouterr().out

    assert main(["preferences"]) == 2
    _ = capsys.readouterr()

    sample_resp = _root() / "examples" / "elicit_ab_sample_responses.json"
    assert (
        main(["eval", "elicit", "--responses", str(sample_resp), "--domain", "ai", "--n", "2"]) == 0
    )
    assert "Elicit A/B" in capsys.readouterr().out

    assert main(["eval", "gap-status"]) == 0
    assert "Gap-status hand-label" in capsys.readouterr().out

    assert main(["eval", "report"]) == 0
    assert "Composite eval report" in capsys.readouterr().out

    assert main(["eval", "cooccur"]) == 0
    assert "Cooccur study" in capsys.readouterr().out

    assert main(["eval", "calibration", "--path", str(prefs)]) == 0
    assert "Preference calibration telemetry" in capsys.readouterr().out

    assert main(["eval", "spotcheck"]) == 0
    assert "Expert-eval spot-check" in capsys.readouterr().out
