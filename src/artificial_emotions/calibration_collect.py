"""Retrospective longitudinal OpenAlex collector for calibration evaluation (v1.1-cal).

Builds a dated event stream per curated question using a single OpenAlex query
split strictly by publication year:
- Baseline (<= cutoff_year, default 2021): emits an as-of-cutoff ``note`` event
  with predicted ``curiosity_score``, ``score_axes``, and ``[score_low, score_high]``.
- Wave 1 (2022..2023) and Wave 2 (>= 2024): emits two dated ``outcome`` events
  measuring post-cutoff literature gap movement via ``verify_gap``.

Marked ``dataset_origin="retrospective_openalex"`` so ``proof_gate_met`` stays
honestly ``False`` until prospective real-world human/lab outcomes exist.
"""

from __future__ import annotations

import concurrent.futures
import sys
import time
from collections.abc import Iterable, Sequence
from pathlib import Path

from artificial_emotions.literature import LiteratureClient
from artificial_emotions.models import (
    Domain,
    GapStatus,
    LiteratureHit,
    UnansweredQuestion,
    ValueProfile,
)
from artificial_emotions.openalex import OpenAlexClient
from artificial_emotions.packs import load_domain_packs
from artificial_emotions.preference_events import PreferenceEvent, append_preference_event
from artificial_emotions.scoring import (
    aggregate_curiosity,
    confidence_from_signals,
    heuristic_score,
    score_uncertainty_band,
)
from artificial_emotions.seeds import SEED_QUESTIONS
from artificial_emotions.verify import _query_from_question, verify_gap

__all__ = [
    "EXTRA_LONGITUDINAL_QUESTIONS",
    "collect_corpus_questions",
    "collect_longitudinal_events",
    "write_longitudinal_jsonl",
]


def _extra_q(
    qid: str,
    domain: Domain,
    question: str,
    operationalization: str,
    why_it_matters: str,
    tags: list[str],
) -> UnansweredQuestion:
    return UnansweredQuestion(
        id=qid,
        domain=domain,
        question=question,
        operationalization=operationalization,
        why_it_matters=why_it_matters,
        tags=tags,
        source="longitudinal_corpus",
    )


EXTRA_LONGITUDINAL_QUESTIONS: list[UnansweredQuestion] = [
    _extra_q(
        "long-ai-01",
        Domain.AI,
        "Do sparse autoencoders uncover causal monosemantic features in frontier language models?",
        "Measure feature causal ablation specificity and reconstruction fidelity across transformer layers.",
        "Mechanistic feature extraction enables targeted auditing and steering of foundation models.",
        ["mechanistic interpretability", "sparse autoencoder", "language models"],
    ),
    _extra_q(
        "long-ai-02",
        Domain.AI,
        "How reliably can weak supervisors elicit latent capabilities from stronger misaligned models?",
        "Evaluate weak-to-strong generalization recovery rates across controlled supervision benchmarks.",
        "Scalable oversight determines whether humans can supervise superhuman systems safely.",
        ["weak-to-strong generalization", "scalable oversight", "alignment"],
    ),
    _extra_q(
        "long-ai-03",
        Domain.AI,
        "What bounds explain emergent grokking and delayed generalization in neural networks?",
        "Test mechanistic weight-decay and circuit-formation phase transitions across datasets.",
        "Understanding grokking reveals when out-of-distribution generalization abruptly shifts.",
        ["grokking", "generalization", "neural networks"],
    ),
    _extra_q(
        "long-ai-04",
        Domain.AI,
        "When does synthetic self-play data collapse iterative model training performance?",
        "Measure perplexity divergence and tail-mode loss across multi-generation synthetic corpora.",
        "Web-scale synthetic contamination threatens future training runs.",
        ["model collapse", "synthetic data", "language models"],
    ),
    _extra_q(
        "long-bio-01",
        Domain.BIOLOGY,
        "How accurately do deep-learning folding models predict intrinsically disordered protein ensembles?",
        "Compare predicted conformational ensembles against NMR relaxation and SAXS benchmarks.",
        "Disordered regions drive signaling and condensates in eukaryotic cells.",
        ["protein folding", "intrinsically disordered proteins", "alphafold"],
    ),
    _extra_q(
        "long-bio-02",
        Domain.BIOLOGY,
        "Which cellular reprogramming factors reverse epigenetic age clocks without oncogenesis?",
        "Track DNA methylation age reversal and teratoma incidence in partial reprogramming models.",
        "Safe partial reprogramming could separate rejuvenation from dedifferentiation risk.",
        ["partial reprogramming", "epigenetic clock", "cellular senescence"],
    ),
    _extra_q(
        "long-bio-03",
        Domain.BIOLOGY,
        "What biochemical rules govern phase-separated biomolecular condensate selectivity in vivo?",
        "Quantify partition coefficients across IDR sequence mutants under physiological stress.",
        "Condensate selectivity underpins transcription, splicing, and neurodegenerative aggregation.",
        ["biomolecular condensates", "liquid-liquid phase separation", "intrinsically disordered"],
    ),
    _extra_q(
        "long-cli-01",
        Domain.CLIMATE,
        "How close is the Atlantic Meridional Overturning Circulation to an abrupt bistable collapse?",
        "Test freshwater-forcing early-warning indicators against coupled climate model ensembles.",
        "AMOC slowdown would reorganize Northern Hemisphere precipitation and sea level.",
        ["amoc", "tipping point", "ocean circulation"],
    ),
    _extra_q(
        "long-cli-02",
        Domain.CLIMATE,
        "What is the global soil permafrost carbon feedback sensitivity per degree of warming?",
        "Constrain abrupt thaw methane and CO2 fluxes across Arctic warming observations.",
        "Permafrost emissions shrink remaining carbon budgets non-linearly.",
        ["permafrost carbon", "methane", "climate feedback"],
    ),
    _extra_q(
        "long-cli-03",
        Domain.CLIMATE,
        "How effective and reversible is marine cloud brightening under aerosol-cloud regimes?",
        "Compare regional cooling efficacy and precipitation shifts in eddy-resolving simulations.",
        "Quantifying regional side-effects prevents premature geoengineering governance failures.",
        ["marine cloud brightening", "aerosol cloud interaction", "solar radiation"],
    ),
    _extra_q(
        "long-phy-01",
        Domain.PHYSICS,
        "Which astrophysical or laboratory probes resolve the Hubble tension between early and late universe?",
        "Cross-check Cepheid, TRGB, lensing time-delay, and BAO H0 constraints for systematics.",
        "Resolving Hubble tension tests whether LCDM requires new early-universe physics.",
        ["hubble tension", "cosmological constant", "distance ladder"],
    ),
    _extra_q(
        "long-phy-02",
        Domain.PHYSICS,
        "Can topological Majorana zero modes sustain fault-tolerant braided quantum logic?",
        "Demonstrate non-Abelian parity readout and topological gap protection in nanowire devices.",
        "Topological qubits could dramatically cut physical-to-logical qubit overhead.",
        ["majorana zero modes", "topological qubit", "quantum error correction"],
    ),
    _extra_q(
        "long-phy-03",
        Domain.PHYSICS,
        "What error-mitigation thresholds allow quantum advantage before full surface-code fault tolerance?",
        "Benchmark noisy intermediate-scale simulation error rates against tensor-network baselines.",
        "Clarifies practical utility limits for near-term quantum processors.",
        ["quantum error mitigation", "quantum advantage", "noisy quantum"],
    ),
    _extra_q(
        "long-med-01",
        Domain.MEDICINE,
        "How well do blood-based phosphorylated tau biomarkers predict preclinical Alzheimer progression?",
        "Validate plasma p-tau217 sensitivity and specificity against amyloid PET and cognitive decline.",
        "Blood screening lowers barriers to early neurodegeneration trials and care.",
        ["alzheimer", "biomarker", "p-tau217"],
    ),
    _extra_q(
        "long-med-02",
        Domain.MEDICINE,
        "Which multi-target immunotherapy combinations overcome solid-tumor T-cell exhaustion?",
        "Measure durable remission and clonal T-cell persistence across checkpoint-refractory cohorts.",
        "Extending immunotherapy efficacy beyond responsive tumor types saves lives.",
        ["t cell exhaustion", "solid tumor", "checkpoint immunotherapy"],
    ),
    _extra_q(
        "long-med-03",
        Domain.MEDICINE,
        "What host-pathogen mechanisms cause post-acute viral fatigue and autonomic dysfunction?",
        "Test viral persistence, endothelial inflammation, and autoantibody hypotheses in longitudinal cohorts.",
        "Identifying causal mechanisms enables targeted trials for post-viral syndromes.",
        ["long covid", "post-viral fatigue", "viral persistence"],
    ),
    _extra_q(
        "long-mat-01",
        Domain.MATERIALS,
        "Can solid-state sulfide or oxide electrolytes prevent lithium dendrite propagation at high current?",
        "Measure critical current density and interphase stability across 1000 fast-charge cycles.",
        "Dendrite suppression unlocks safer, higher-energy solid-state batteries.",
        ["solid-state battery", "lithium dendrite", "solid electrolyte"],
    ),
    _extra_q(
        "long-mat-02",
        Domain.MATERIALS,
        "How accurately can universal graph neural-network interatomic potentials discover stable crystals?",
        "Verify DFT relaxation stability and synthesis success rate on out-of-distribution structures.",
        "Reliable foundation potentials accelerate discovery of catalysts and thermoelectrics.",
        [
            "machine learning interatomic potential",
            "crystal structure prediction",
            "materials discovery",
        ],
    ),
    _extra_q(
        "long-mat-03",
        Domain.MATERIALS,
        "Which non-precious-metal catalysts match iridium durability for acidic PEM water electrolysis?",
        "Measure overpotential stability over 1000 hours in proton exchange membrane cells.",
        "Eliminating scarce iridium removes a major bottleneck for green hydrogen scaling.",
        ["oxygen evolution reaction", "pem electrolyzer", "iridium-free catalyst"],
    ),
    _extra_q(
        "long-soc-01",
        Domain.SOCIAL,
        "Do algorithmic social media feeds causally increase political affective polarization?",
        "Measure out-group animosity and news exposure in randomized feed-chronology field experiments.",
        "Separating platform ranking effects from offline trends informs evidence-based regulation.",
        ["algorithmic feed", "affective polarization", "social media experiment"],
    ),
    _extra_q(
        "long-soc-02",
        Domain.SOCIAL,
        "Which cash-transfer and public-goods designs produce lasting multi-year poverty reduction?",
        "Compare lump-sum vs monthly cash transfers in 5-year randomized household follow-ups.",
        "Empirical durability determines cost-effectiveness of development assistance.",
        ["cash transfer", "long-term impact", "development economics"],
    ),
    _extra_q(
        "long-soc-03",
        Domain.SOCIAL,
        "Can prebunking and accuracy nudges durably reduce misinformation sharing across cultures?",
        "Test field retention of psychological inoculation interventions over 30-to-90-day windows.",
        "Tests whether scalable behavioral nudges hold outside short lab experiments.",
        ["misinformation", "psychological inoculation", "accuracy nudge"],
    ),
    _extra_q(
        "long-ene-01",
        Domain.ENERGY,
        "Which tokamak edge-localized-mode suppression regimes extrapolate cleanly to burning plasma?",
        "Compare resonant magnetic perturbation and QH-mode confinement scaling across devices.",
        "Preventing divertor heat-flux spikes is mandatory for durable fusion reactors.",
        ["tokamak", "edge localized mode", "fusion plasma"],
    ),
    _extra_q(
        "long-ene-02",
        Domain.ENERGY,
        "What multi-day long-duration energy storage chemistries beat pumped hydro on levelized cost?",
        "Evaluate iron-air, flow battery, and thermal storage cost trajectories in grid capacity models.",
        "Affordable 100-hour storage enables firm wind-and-solar grids without fossil backup.",
        ["long-duration energy storage", "grid decarbonization", "flow battery"],
    ),
    _extra_q(
        "long-ene-03",
        Domain.ENERGY,
        "Can enhanced geothermal closed-loop and stimulated reservoirs scale across non-volcanic basins?",
        "Measure sustained thermal drawdown and induced seismicity in deep directional wells.",
        "Firm clean baseload power complements variable renewables globally.",
        ["enhanced geothermal", "hydraulic stimulation", "baseload clean energy"],
    ),
]


class _StaticLiteratureClient:
    """In-memory slice adapter returning pre-fetched OpenAlex hits for one time window."""

    def __init__(self, hits: Sequence[LiteratureHit]) -> None:
        self._hits = list(hits)

    def search_works(self, query: str, per_page: int = 8) -> list[LiteratureHit]:
        return self._hits[:per_page]


def collect_corpus_questions() -> list[UnansweredQuestion]:
    """Return domain-interleaved unique questions from seeds, domain packs, and extra corpus."""
    by_domain: dict[str, list[UnansweredQuestion]] = {}
    seen_ids: set[str] = set()

    def _add(q: UnansweredQuestion) -> None:
        if q.id in seen_ids:
            return
        seen_ids.add(q.id)
        dom = q.domain.value if isinstance(q.domain, Domain) else str(q.domain)
        by_domain.setdefault(dom, []).append(q)

    for dom in sorted(SEED_QUESTIONS):
        for q in SEED_QUESTIONS[dom]:
            _add(q)
    for q in load_domain_packs():
        _add(q)
    for q in EXTRA_LONGITUDINAL_QUESTIONS:
        _add(q)

    # Interleave round-robin across domains so temporal 60/40 split keeps all domains in both halves.
    ordered: list[UnansweredQuestion] = []
    domains = sorted(by_domain)
    idx = 0
    while True:
        added = False
        for dom in domains:
            bucket = by_domain[dom]
            if idx < len(bucket):
                ordered.append(bucket[idx])
                added = True
        if not added:
            break
        idx += 1
    return ordered


def _outcome_label(gap_status: GapStatus, strong_match_count: int) -> str:
    if gap_status == GapStatus.LIKELY_ANSWERED:
        return "worked"
    if gap_status == GapStatus.PARTIALLY_ANSWERED or strong_match_count >= 1:
        return "partial_progress"
    return "null"


def _hit_refs(hits: Sequence[LiteratureHit], limit: int = 5) -> list[str]:
    refs: list[str] = []
    for h in hits[:limit]:
        ref = getattr(h, "url", None) or getattr(h, "source_id", None) or getattr(h, "doi", None)
        if ref:
            refs.append(str(ref))
    return refs


def _fetch_hits_for_question(
    idx: int,
    q: UnansweredQuestion,
    *,
    oa_client: LiteratureClient,
    per_page: int,
    sleep_s: float,
    progress: bool,
) -> tuple[int, str, list[LiteratureHit]]:
    if sleep_s > 0 and idx > 0:
        time.sleep(sleep_s)
    query = _query_from_question(q)
    try:
        hits = oa_client.search_works(query, per_page=per_page)
    except Exception as exc:  # noqa: BLE001 — preserve run resilience on single query fault
        if progress:
            print(f"  [{idx + 1}] {q.id}: warn {exc}", file=sys.stderr, flush=True)
        hits = []
    if progress:
        print(f"  [{idx + 1}] {q.id}: {len(hits)} hits", file=sys.stderr, flush=True)
    return idx, query, hits


def collect_longitudinal_events(
    questions: Sequence[UnansweredQuestion] | None = None,
    *,
    client: LiteratureClient | None = None,
    cutoff_year: int = 2021,
    per_page: int = 25,
    sleep_s: float = 0.05,
    workers: int = 8,
    progress: bool = False,
    profile_name: str = "humanity_default",
) -> list[PreferenceEvent]:
    """Collect baseline-score notes (<=cutoff_year) + 2 follow-up outcome waves per question."""
    corpus = list(questions) if questions is not None else collect_corpus_questions()
    oa_client: LiteratureClient = (
        client if client is not None else OpenAlexClient(timeout_s=10.0, max_retries=1)
    )
    profile = ValueProfile(name=profile_name)
    events: list[PreferenceEvent] = []

    max_workers = max(1, min(int(workers), len(corpus) or 1))
    fetched: dict[int, tuple[str, list[LiteratureHit]]] = {}
    if max_workers == 1 or client is not None:
        for i, q in enumerate(corpus):
            _, query, all_hits = _fetch_hits_for_question(
                i,
                q,
                oa_client=oa_client,
                per_page=per_page,
                sleep_s=sleep_s if client is None else 0.0,
                progress=progress,
            )
            fetched[i] = (query, all_hits)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as pool:
            futs = [
                pool.submit(
                    _fetch_hits_for_question,
                    i,
                    q,
                    oa_client=oa_client,
                    per_page=per_page,
                    sleep_s=sleep_s,
                    progress=progress,
                )
                for i, q in enumerate(corpus)
            ]
            for fut in concurrent.futures.as_completed(futs):
                i, query, all_hits = fut.result()
                fetched[i] = (query, all_hits)

    for i, q in enumerate(corpus):
        query, all_hits = fetched[i]

        baseline_hits = [h for h in all_hits if h.year is not None and h.year <= cutoff_year]
        wave1_hits = [
            h for h in all_hits if h.year is not None and cutoff_year < h.year <= cutoff_year + 2
        ]
        wave2_hits = [h for h in all_hits if h.year is not None and h.year >= cutoff_year + 3]

        base_gap = verify_gap(
            q,
            client=_StaticLiteratureClient(baseline_hits),
            use_literature=bool(baseline_hits),
            literature_backend="openalex",
        )
        cites = [h.cited_by_count or 0 for h in baseline_hits]
        avg_cites = sum(cites) / len(cites) if cites else 0.0
        axes = heuristic_score(
            q,
            base_gap.status,
            len(baseline_hits),
            avg_cites,
            profile,
            strong_match_count=base_gap.strong_match_count,
        )
        raw_score = aggregate_curiosity(axes, profile)
        conf = confidence_from_signals(
            None,
            base_gap.confidence,
            len(baseline_hits),
            heuristic=True,
            gap_status=base_gap.status,
        )
        lo, hi = score_uncertainty_band(raw_score, conf, heuristic=True)
        dom = q.domain.value if isinstance(q.domain, Domain) else str(q.domain)

        # Spread 2021 dates slightly by index so 60/40 temporal split is deterministic.
        day = (i % 28) + 1
        month = ((i // 28) % 12) + 1
        events.append(
            PreferenceEvent(
                ts=f"{cutoff_year}-{month:02d}-{day:02d}T00:00:00Z",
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
                    "dataset_origin": "retrospective_openalex",
                    "cutoff_year": cutoff_year,
                    "score_low": round(min(1.0, lo), 4),
                    "score_high": round(min(1.0, hi), 4),
                    "n_baseline_works": len(baseline_hits),
                    "baseline_gap_status": base_gap.status.value,
                    "query_used": query,
                },
            )
        )

        for wave_name, wave_ts, wave_hits in (
            ("2022_2023", f"{cutoff_year + 2}-12-31T00:00:00Z", wave1_hits),
            ("2024_2026", f"{cutoff_year + 5}-06-01T00:00:00Z", wave2_hits),
        ):
            wave_gap = verify_gap(
                q,
                client=_StaticLiteratureClient(wave_hits),
                use_literature=bool(wave_hits),
                literature_backend="openalex",
            )
            result = _outcome_label(wave_gap.status, wave_gap.strong_match_count)
            events.append(
                PreferenceEvent(
                    ts=wave_ts,
                    event_type="outcome",
                    profile_name=profile_name,
                    domain=dom,
                    question_id=q.id,
                    labels={"result": result},
                    metadata={
                        "dataset_origin": "retrospective_openalex",
                        "wave": wave_name,
                        "n_wave_works": len(wave_hits),
                        "strong_match_count": wave_gap.strong_match_count,
                        "wave_gap_status": wave_gap.status.value,
                        "openalex_work_refs": _hit_refs(wave_hits),
                    },
                )
            )

    return events


def write_longitudinal_jsonl(events: Iterable[PreferenceEvent], path: str | Path) -> Path:
    """Write a fresh JSONL file containing all ``events``."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    for ev in events:
        append_preference_event(out, ev)
    return out
