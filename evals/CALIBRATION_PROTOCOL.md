# Out-of-Sample Calibration Protocol (`v1.1-cal`)

**Purpose:** Measure whether curiosity predictions (`curiosity_score`, interval bounds `[score_low, score_high]`, and ranking order) correspond to logged real-world outcomes on held-out questions — **without** train/test leakage and **without** reducing calibration to a vanity `accuracy %`.

## Split & Leakage Rules

1. **Temporal + `question_id`-grouped 60/40 split:**
   - Every outcome-bearing `question_id` is ordered by its earliest observed timestamp `(first_ts, first_idx, question_id)`.
   - The earliest 60% of distinct `question_id`s form the training slice; the remaining 40% form the held-out slice.
   - **Zero `question_id` overlap:** All events and repeat outcomes for a given `question_id` stay together on one side of the split.
2. **Score before outcome:**
   - Predictions come either from the outcome event snapshot (`curiosity_score` or mean `score_axes`) or the latest prior event (`prefer`, `keep`, `note`) for the same `question_id`.

## Metrics Reported

| Field | Meaning |
|-------|---------|
| `brier_score` | Mean squared error $\frac{1}{n}\sum (p_i - y_i)^2$ on held-out outcomes (`worked=1.0`, `partial_progress=0.5`, `null/abandoned=0.0`) |
| `ece` + `bins` | Equal-width reliability-bin Expected Calibration Error across `[0, 1]` |
| `winkler_interval_score` | Proper interval scoring rule over `[score_low, score_high]` (narrower well-covered bands score lower) |
| `empirical_band_coverage` | Fraction of held-out outcomes falling within `[score_low, score_high]` |
| `spearman_rank_corr` | Rank correlation between predicted score and realized outcome (with average-rank tie handling) |

Never emitted: `"accuracy"` or `"accuracy_pct"`.

## Fail-Closed Proof Gate (`proof_gate_met`)

`proof_gate_met` stays `False` and lists explicit `unmet_requirements` unless **all** of the following hold simultaneously:

1. `dataset_origin == "real_longitudinal"` (passed explicitly by the evaluation caller; fixture JSONL rows cannot self-certify).
2. `n_heldout_questions >= 30`.
3. `n_repeat_outcomes >= 5` (distinct `question_id`s with at least two outcome logs over time).
4. `n_distinct_domains >= 2`.

## How to Run

```bash
# Default fixture (counts/coverage telemetry + held-out calibration diagnostics)
emotions eval calibration --metrics --json

# Custom longitudinal preference/outcome stream
emotions eval calibration --path path/to/outcomes.jsonl --metrics --json
```

Synthetic fixtures (including `evals/fixtures/longitudinal_calibration_sample_v1.jsonl`) validate pipeline math and gate enforcement only; they do **not** satisfy ROADMAP §10 proof.

## Retrospective OpenAlex Longitudinal Dataset (`evals/fixtures/longitudinal_openalex_v1.jsonl`)

Generate a retrospective multi-domain stream from live OpenAlex works partitioned strictly by publication year (`<= 2021` baseline `note` vs `2022–2023` and `2024–2026` follow-up `outcome` waves across 8 domains):

```bash
python scripts/collect_longitudinal_openalex.py --out evals/fixtures/longitudinal_openalex_v1.jsonl
emotions eval calibration --path evals/fixtures/longitudinal_openalex_v1.jsonl --metrics --json
```

Measured held-out diagnostics on the bundled `80`-question (`240`-event, `32` held-out questions, `80` repeat-outcome questions, `8` domains, `0` `question_id` overlap) snapshot:

- `brier_score = 0.740503`, `ece = 0.852094`, `winkler_interval_score = 6.544919`, `empirical_band_coverage = 0.0`, `spearman_rank_corr = null`
- Why outcomes stayed `null` (`0.0`): the corpus consists of open frontier unknowns prioritized for unsolvedness; heuristic `curiosity_score` reflects question importance rather than short-term literature closure probability.
- `proof_gate_met` stays `false` (`dataset_origin='retrospective_openalex'` rather than `'real_longitudinal'`) because bibliometric retrospective proxies do not substitute for prospective real-world human/lab outcome logs.

## Prospective Cohort Workflow (`scripts/prospective_cohort.py`)

To collect non-retrospective human/lab outcome evidence without hindsight editing or synthetic label spoofing:

```bash
# 1. Freeze baseline predictions before outcomes exist (writes cohort.jsonl + manifest.json with baseline_sha256)
python scripts/prospective_cohort.py register --cohort-dir runs/prospective_2026

# 2. Log dated outcomes strictly after registered_at with human/lab rater_id + evidence URL
python scripts/prospective_cohort.py log --cohort-dir runs/prospective_2026 \
  --question-id ai-01 --result worked --rater-id lab_alice --evidence-url https://doi.org/...

# 3. Verify baseline_sha256 + outcome provenance and evaluate out-of-sample calibration
python scripts/prospective_cohort.py audit --cohort-dir runs/prospective_2026
```

`audit` flips `dataset_origin` to `"real_longitudinal"` only when the SHA-256 baseline commitment and every logged outcome's timestamp, `question_id`, `rater_id`, and `manifest_sha256` pass verification; `proof_gate_met` remains `false` until genuine elapsed human/lab outcomes satisfy `n_heldout_questions >= 30`, `n_repeat_outcomes >= 5`, and `n_distinct_domains >= 2`.
