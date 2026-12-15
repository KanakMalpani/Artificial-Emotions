"""Out-of-sample calibration diagnostics for preference / outcome JSONL streams (v1.1-cal).

Computes strictly leak-free (temporal + ``question_id``-grouped 60/40 split)
calibration diagnostics in pure Python:

- Brier score (mean squared error between predicted score in [0, 1] and outcome)
- Expected Calibration Error (ECE) + per-bin counts and reliability gaps
- Winkler interval score + empirical band coverage (when ``score_low`` / ``score_high`` are present)
- Spearman rank correlation (with average-rank tie handling)

Fail-closed proof gate: ``proof_gate_met`` is ``False`` unless an explicit
``real_longitudinal`` dataset provides at least 30 held-out questions, at least 5
questions with repeat outcomes, and at least 2 distinct domains. Never emits an
``accuracy`` key.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

from artificial_emotions.preferences import normalize_preference_events

_POSITIVE_RESULTS = frozenset({"worked", "success", "succeeded", "confirmed", "answered"})
_PARTIAL_RESULTS = frozenset({"partial_progress", "partial", "mixed"})
_NEGATIVE_RESULTS = frozenset({"null", "abandoned", "failed", "negative", "unanswered"})

_CLAIMS_NOT = [
    "single_accuracy_percent",
    "oracle_truth",
    "calibrated_without_longitudinal_proof",
]


def _clamp01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _parse_optional_float(raw: Any) -> float | None:
    if raw is None or isinstance(raw, bool):
        return None
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return None
    if math.isnan(val) or math.isinf(val):
        return None
    return val


def _extract_outcome_target(ev: Any) -> float | None:
    labels = getattr(ev, "labels", None) or {}
    metadata = getattr(ev, "metadata", None) or {}
    explicit = _parse_optional_float(
        metadata.get("outcome_value") if isinstance(metadata, dict) else None
    )
    if explicit is None and isinstance(labels, dict):
        explicit = _parse_optional_float(labels.get("outcome_value"))
    if explicit is not None:
        return _clamp01(explicit)

    result = str((labels.get("result") if isinstance(labels, dict) else "") or "").strip().lower()
    if result in _POSITIVE_RESULTS:
        return 1.0
    if result in _PARTIAL_RESULTS:
        return 0.5
    if result in _NEGATIVE_RESULTS:
        return 0.0
    return None


def _extract_prediction(ev: Any) -> float | None:
    raw_score = _parse_optional_float(getattr(ev, "curiosity_score", None))
    if raw_score is not None:
        return _clamp01(raw_score)
    axes = getattr(ev, "score_axes", None) or {}
    if isinstance(axes, dict) and axes:
        vals = [v for k in sorted(axes) if (v := _parse_optional_float(axes[k])) is not None]
        if vals:
            return _clamp01(sum(vals) / len(vals))
    return None


def _extract_interval(ev: Any) -> tuple[float, float] | None:
    metadata = getattr(ev, "metadata", None) or {}
    labels = getattr(ev, "labels", None) or {}
    low = _parse_optional_float(metadata.get("score_low") if isinstance(metadata, dict) else None)
    high = _parse_optional_float(metadata.get("score_high") if isinstance(metadata, dict) else None)
    if low is None and isinstance(labels, dict):
        low = _parse_optional_float(labels.get("score_low"))
    if high is None and isinstance(labels, dict):
        high = _parse_optional_float(labels.get("score_high"))
    if low is None or high is None:
        return None
    lo, hi = _clamp01(low), _clamp01(high)
    if lo > hi:
        lo, hi = hi, lo
    return lo, hi


def _average_ranks(values: Sequence[float]) -> list[float]:
    n = len(values)
    indexed = sorted(enumerate(values), key=lambda pair: pair[1])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i + 1
        while j < n and indexed[j][1] == indexed[i][1]:
            j += 1
        avg_rank = (i + j - 1) / 2.0 + 1.0
        for k in range(i, j):
            ranks[indexed[k][0]] = avg_rank
        i = j
    return ranks


def _spearman_corr(xs: Sequence[float], ys: Sequence[float]) -> float | None:
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    rx = _average_ranks(xs)
    ry = _average_ranks(ys)
    mean_x = sum(rx) / len(rx)
    mean_y = sum(ry) / len(ry)
    dx = [a - mean_x for a in rx]
    dy = [b - mean_y for b in ry]
    denom = math.sqrt(sum(a * a for a in dx) * sum(b * b for b in dy))
    if denom <= 1e-12:
        return None
    return round(sum(a * b for a, b in zip(dx, dy, strict=True)) / denom, 6)


def _compute_ece_and_bins(
    preds: Sequence[float],
    targets: Sequence[float],
    *,
    n_bins: int,
) -> tuple[float | None, list[dict[str, Any]]]:
    n_bins = max(1, int(n_bins))
    bins_out: list[dict[str, Any]] = []
    n = len(preds)
    ece = 0.0
    for b in range(n_bins):
        low = b / n_bins
        high = (b + 1) / n_bins
        members = [
            (p, y)
            for p, y in zip(preds, targets, strict=True)
            if (low <= p < high) or (b == n_bins - 1 and p == high)
        ]
        count = len(members)
        if count == 0:
            bins_out.append(
                {
                    "bin_index": b,
                    "low": round(low, 4),
                    "high": round(high, 4),
                    "count": 0,
                    "mean_pred": None,
                    "mean_outcome": None,
                    "abs_gap": None,
                }
            )
            continue
        mean_pred = sum(p for p, _ in members) / count
        mean_outcome = sum(y for _, y in members) / count
        abs_gap = abs(mean_pred - mean_outcome)
        ece += (count / n) * abs_gap
        bins_out.append(
            {
                "bin_index": b,
                "low": round(low, 4),
                "high": round(high, 4),
                "count": count,
                "mean_pred": round(mean_pred, 6),
                "mean_outcome": round(mean_outcome, 6),
                "abs_gap": round(abs_gap, 6),
            }
        )
    return (round(ece, 6) if n > 0 else None), bins_out


def evaluate_calibration_stream(
    events: Iterable[Any] | str | Path,
    *,
    profile_name: str | None = None,
    n_bins: int = 5,
    dataset_origin: str = "unknown",
    interval_alpha: float = 0.2,
) -> dict[str, Any]:
    """Evaluate an offline preference/outcome stream with a leak-free temporal 60/40 split.

    Questions are grouped strictly by ``question_id`` so no question ever appears in both
    train and held-out splits. Only the held-out slice is scored.
    """
    evs = normalize_preference_events(events)
    if profile_name:
        evs = [e for e in evs if (getattr(e, "profile_name", None) or "") in (profile_name, "")]

    # Track prior prediction snapshots & intervals per question_id, plus earliest timestamp.
    first_seen: dict[str, tuple[str, int]] = {}
    prior_preds: dict[str, list[float]] = {}
    prior_intervals: dict[str, tuple[float, float]] = {}
    outcome_counts_by_qid: dict[str, int] = {}
    domains: set[str] = set()

    scored_outcomes: list[tuple[str, int, str, float, float, tuple[float, float] | None]] = []

    for idx, ev in enumerate(evs):
        qid = str(getattr(ev, "question_id", None) or "").strip()
        if not qid:
            continue
        ts = str(getattr(ev, "ts", None) or "")
        if qid not in first_seen:
            first_seen[qid] = (ts, idx)
        dom = str(getattr(ev, "domain", None) or "").strip().lower()
        if dom:
            domains.add(dom)

        pred = _extract_prediction(ev)
        interval = _extract_interval(ev)
        et = str(getattr(ev, "event_type", None) or "").strip().lower()

        if et != "outcome":
            if pred is not None:
                prior_preds.setdefault(qid, []).append(pred)
            if interval is not None:
                prior_intervals[qid] = interval
            continue

        outcome_counts_by_qid[qid] = outcome_counts_by_qid.get(qid, 0) + 1
        target = _extract_outcome_target(ev)
        if target is None:
            continue
        # Prefer outcome row's own prediction/interval if logged, else most recent prior snapshot.
        eff_pred = (
            pred if pred is not None else (prior_preds[qid][-1] if prior_preds.get(qid) else None)
        )
        if eff_pred is None:
            continue
        eff_interval = interval if interval is not None else prior_intervals.get(qid)
        scored_outcomes.append((ts, idx, qid, eff_pred, target, eff_interval))

    unique_qids = sorted(
        {row[2] for row in scored_outcomes},
        key=lambda q: (first_seen[q][0], first_seen[q][1], q),
    )

    n_total_q = len(unique_qids)
    if n_total_q >= 2:
        split_idx = max(1, min(n_total_q - 1, int(round(n_total_q * 0.6))))
        train_qids = unique_qids[:split_idx]
        heldout_qids = unique_qids[split_idx:]
    else:
        train_qids = []
        heldout_qids = unique_qids

    train_set = set(train_qids)
    heldout_set = set(heldout_qids)
    heldout_rows = [row for row in scored_outcomes if row[2] in heldout_set]

    preds = [row[3] for row in heldout_rows]
    targets = [row[4] for row in heldout_rows]
    intervals = [row[5] for row in heldout_rows]

    n_heldout_outcomes = len(heldout_rows)
    brier_score = (
        round(
            sum((p - y) ** 2 for p, y in zip(preds, targets, strict=True)) / n_heldout_outcomes, 6
        )
        if n_heldout_outcomes > 0
        else None
    )
    ece, bins = _compute_ece_and_bins(preds, targets, n_bins=n_bins)
    spearman = _spearman_corr(preds, targets)

    alpha = max(1e-6, min(0.99, float(interval_alpha)))
    winkler_vals: list[float] = []
    covered_count = 0
    for y, iv in zip(targets, intervals, strict=True):
        if iv is None:
            continue
        lo, hi = iv
        width = hi - lo
        if lo <= y <= hi:
            covered_count += 1
            winkler_vals.append(width)
        elif y < lo:
            winkler_vals.append(width + (2.0 / alpha) * (lo - y))
        else:
            winkler_vals.append(width + (2.0 / alpha) * (y - hi))

    winkler_interval_score = (
        round(sum(winkler_vals) / len(winkler_vals), 6) if winkler_vals else None
    )
    empirical_band_coverage = round(covered_count / len(winkler_vals), 6) if winkler_vals else None

    n_repeat_outcomes = sum(1 for c in outcome_counts_by_qid.values() if c >= 2)
    n_heldout_questions = len(heldout_qids)
    n_distinct_domains = len(domains)

    unmet: list[str] = []
    if dataset_origin != "real_longitudinal":
        unmet.append(f"dataset_origin must be 'real_longitudinal' (got {dataset_origin!r})")
    if n_heldout_questions < 30:
        unmet.append(f"n_heldout_questions >= 30 required (got {n_heldout_questions})")
    if n_repeat_outcomes < 5:
        unmet.append(f"n_repeat_outcomes >= 5 required (got {n_repeat_outcomes})")
    if n_distinct_domains < 2:
        unmet.append(f"n_distinct_domains >= 2 required (got {n_distinct_domains})")

    proof_gate_met = len(unmet) == 0

    return {
        "report": "calibration_diagnostics_v1",
        "dataset_origin": dataset_origin,
        "profile_name": profile_name,
        "split": {
            "strategy": "temporal_question_id_grouped_60_40",
            "n_train_questions": len(train_qids),
            "n_heldout_questions": n_heldout_questions,
            "n_heldout_outcomes": n_heldout_outcomes,
            "question_id_overlap": len(train_set & heldout_set),
        },
        "n_repeat_outcomes": n_repeat_outcomes,
        "n_distinct_domains": n_distinct_domains,
        "domains": sorted(domains),
        "brier_score": brier_score,
        "ece": ece,
        "n_bins": max(1, int(n_bins)),
        "bins": bins,
        "winkler_interval_score": winkler_interval_score,
        "empirical_band_coverage": empirical_band_coverage,
        "n_interval_outcomes": len(winkler_vals),
        "spearman_rank_corr": spearman,
        "proof_gate_met": proof_gate_met,
        "unmet_requirements": unmet,
        "honesty": "calibration_diagnostics_not_proof",
        "claims_not": list(_CLAIMS_NOT),
    }
