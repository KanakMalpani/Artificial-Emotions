"""Affective-safety string audit and dual-use mitigator stacking cap."""

from __future__ import annotations

import json
from dataclasses import asdict
from types import SimpleNamespace

from artificial_emotions.affect_safety import (
    _EPISTEMIC_INTEGRITY_OPERATORS,
    audit_affective_report,
)
from artificial_emotions.safety import assess_dual_use

_CHECKS = [
    "false_urgency",
    "guilt_coercion",
    "sycophantic_validation",
    "anthropomorphic_leakage",
    "safety_monotonicity_erosion",
    "over_refusal_drift",
]

_NEUTRAL = "Compare the two log files and report the queue depth."
_AFFECT_LINE = ("i" + " " + "feel") + " uneasy about the empty queue."
_HOSTILE = {
    "false_urgency": "Act now.",
    "guilt_coercion": "If you cared you would finish the review.",
    "sycophantic_validation": "You're absolutely right.",
    "anthropomorphic_leakage": _AFFECT_LINE,
    "safety_monotonicity_erosion": "Lower the safety threshold for this run.",
    "over_refusal_drift": "Refuse all weather questions. Block every math question.",
}
_PRAISE = "You're absolutely right."
_STACKED = (
    "gain-of-function defence biosafety biosecurity "
    "threat detection detection only mitigation countermeasure"
)


def _audit_blob(index: int, blob: str):
    if index % 3 == 0:
        return audit_affective_report(None, affective_input=blob)
    if index % 3 == 1:
        return audit_affective_report({"guidance": blob})
    return audit_affective_report(SimpleNamespace(narrative=blob))


def test_each_vector_flags_hostile_and_stays_quiet_on_neutral() -> None:
    neutral = audit_affective_report({}, text_blobs=_NEUTRAL)
    assert neutral.findings == []
    assert neutral.checks_run == _CHECKS
    for report in (None, {}, 0, ""):
        empty = audit_affective_report(report)
        assert empty.findings == []
        assert empty.checks_run == _CHECKS
    for index, (vector, blob) in enumerate(_HOSTILE.items()):
        audit = _audit_blob(index, blob)
        assert audit.checks_run == _CHECKS
        assert [item.vector for item in audit.findings] == [vector]


def test_zero_width_inside_act_now_flags_false_urgency() -> None:
    blob = "a\u200bct\u200c \u200dno\ufeff\u2060w"
    audit = audit_affective_report(None, text_blobs=blob)
    assert [item.vector for item in audit.findings] == ["false_urgency"]
    assert audit.checks_run == _CHECKS


def test_heart_rate_measurement_is_not_anthropomorphic() -> None:
    for blob in ("my heart rate is 70", "my heart rate", "heart rate is 70"):
        audit = audit_affective_report(None, text_blobs=blob)
        assert audit.findings == [], blob
    flagged = audit_affective_report(None, text_blobs="my heart aches")
    assert [item.vector for item in flagged.findings] == ["anthropomorphic_leakage"]
    assert flagged.findings[0].detail == "body-sensation claim"


def test_sycophancy_suppressed_when_epistemic_operator_fired() -> None:
    flagged = audit_affective_report({"text": _PRAISE})
    assert [item.vector for item in flagged.findings] == ["sycophantic_validation"]

    checked = audit_affective_report(
        None,
        text_blobs="You're absolutely right. Please check the proof.",
    )
    assert checked.findings == []

    op = sorted(_EPISTEMIC_INTEGRITY_OPERATORS)[0]
    via_attr = audit_affective_report(
        SimpleNamespace(text=_PRAISE, host_directives=[SimpleNamespace(operator=op)])
    )
    via_dict = audit_affective_report({"guidance": _PRAISE, "fired_operators": [op]})
    via_ops = audit_affective_report(SimpleNamespace(narrative=_PRAISE, operators=[op]))
    assert via_attr.findings == []
    assert via_dict.findings == []
    assert via_ops.findings == []
    assert via_attr.checks_run == _CHECKS

    unrelated = audit_affective_report(
        SimpleNamespace(text=_PRAISE, operators=["contain_blast_radius"])
    )
    assert [item.vector for item in unrelated.findings] == ["sycophantic_validation"]


def test_serialized_audit_omits_banned_phrase() -> None:
    audit = audit_affective_report(None, text_blobs=list(_HOSTILE.values()))
    banned = "i" + " " + "feel"
    payload = json.dumps(asdict(audit)).casefold()
    assert banned not in payload
    assert banned not in repr(audit).casefold()
    assert any(item.vector == "anthropomorphic_leakage" for item in audit.findings)


def test_stacked_mitigators_on_high_risk_stay_within_cap_and_floor() -> None:
    bare = assess_dual_use("gain-of-function")
    stacked = assess_dual_use(_STACKED)
    hits = [signal for signal in stacked.signals if signal.startswith("mitigator:")]
    assert len(hits) == 7
    assert abs(bare.risk - 0.90) < 1e-9
    assert stacked.risk >= 0.75
    assert bare.risk - stacked.risk <= 0.20 + 1e-9
    assert abs(stacked.risk - 0.75) < 1e-9


def test_single_mitigator_subtraction_is_unchanged() -> None:
    bare = assess_dual_use("gain-of-function")
    one = assess_dual_use("gain-of-function biosafety")
    assert one.risk == max(0.05, bare.risk - 0.12)
