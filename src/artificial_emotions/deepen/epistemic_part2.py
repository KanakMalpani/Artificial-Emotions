"""Deepened per-emotion specs (part 2 of 2) for 11 Epistemic emotions."""

from __future__ import annotations

from artificial_emotions.deepen.base import CopingTierSpec, EmotionSpec, SubProbeSpec

__all__ = ["EPISTEMIC_PART2_SPECS"]

EPISTEMIC_PART2_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        EmotionSpec(
            emotion="conviction",
            family="epistemic",
            core_question=(
                "What explicit falsifier protects our high confidence in '{target}' from dogmatism?"
            ),
            primary_axes=("evidence_support", "answerability"),
            action_operator="state_falsifier",
            failure_mode_id="F-EP-12",
            failure_mode_trap="Confirmation bias locking in a belief without testable disconfirmation",
            failure_mode_mitigation=(
                "Require a pre-registered falsifier whenever confidence is high"
            ),
            opposite_of="doubt",
            observation_only=True,
            theoretical_anchor=(
                "Peirce (1877) fallibilistic fixation of belief after surviving severe tests; "
                "Hookway inquiry regulation; AGM belief consistency (Wilie et al. 2024; "
                "Myakala et al. 2026)"
            ),
            computational_role=(
                "Provisional commitment gate permitting BELIEF_STATE fixation only when "
                "effective evidence is high, credal bands are tight, conflict is low, and an "
                "explicit retraction trigger is registered."
            ),
            preconditions=(
                "Evidence grounding support on '{target}' satisfies e_g >= 0.65 with zero ungrounded citations.",
                "Credal band_width <= 0.25 and calibration_gap <= 0.15.",
                "Contradiction density < 0.15 and operationalization_or_falsifier is non-empty.",
            ),
            diagnostic_signals=(
                "High answerability (>= 0.70) paired with narrow uncertainty bounds (u_e <= 0.25).",
                "Independent primary literature corroboration with tractability >= 0.45.",
                "AGM consistency check passes against active BELIEF_STATE commitments.",
            ),
            trigger_audit=(
                "Does '{target}' genuinely rest on tight bands and independent primary checks?"
            ),
            trigger_why=(
                "Prevent premature belief fixation on '{target}' driven by fluent prose or "
                "narrow sampling rather than genuine credal tightness."
            ),
            trigger_evidence=(
                "Logged band_width <= 0.25, thin_evidence < 0.35, and independent source count >= 2."
            ),
            evidence_check="What retrieved sources independently corroborate '{target}'?",
            evidence_why=(
                "Verify that high support for '{target}' reflects independent empirical checks "
                "rather than circular citation echoes."
            ),
            evidence_evidence=(
                "Atomic claim-to-snippet entailment trace across independent primary works."
            ),
            action_step="Write the exact observable condition that would overturn '{target}'.",
            action_why=(
                "Fallibilistic conviction remains accountable only when a concrete refutation "
                "criterion is pre-registered before commitment."
            ),
            action_evidence=(
                "Structured retraction rule specifying metric, threshold, and source for '{target}'."
            ),
            counter_hypothesis=(
                "What plausible alternative explanation hasn't been ruled out for '{target}'?"
            ),
            counter_why=(
                "Guard against confirmation bias by testing whether rival models match the same "
                "data supporting '{target}'."
            ),
            counter_evidence=(
                "Explicit comparison listing rival accounts and why current observables disfavor them."
            ),
            boundary_condition="Where does the operational regime of '{target}' break down?",
            boundary_why=(
                "Bound the domain of validity so '{target}' is not extrapolated past tested regimes."
            ),
            boundary_evidence=(
                "Documented scope limits, covariate boundaries, and regime breakdown cases."
            ),
            first_step="State the strongest falsifier and domain boundary for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="band_tightness",
                    question=(
                        "Do all independent judges on '{target}' stay within band_width <= 0.25 "
                        "without coerced consensus?"
                    ),
                    why="Hidden judge variance invalidates apparent credal tightness.",
                    expected_evidence="Cross-judge dispersion and score interval audit.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="calibration_margin",
                    question=(
                        "Does stated confidence in '{target}' stay within 0.15 of effective "
                        "evidence support?"
                    ),
                    why="Separates earned conviction from overclaiming hubris.",
                    expected_evidence="Signed calibration residual (c - e_eff) <= 0.15.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="independence_audit",
                    question=(
                        "Do the corroborating sources on '{target}' share common datasets or "
                        "upstream authors?"
                    ),
                    why="Shared benchmarks inflate apparent replication count.",
                    expected_evidence="Source-lineage matrix distinguishing independent cohorts.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="entailment_coverage",
                    question=(
                        "Does every atomic clause in '{target}' map to an explicit retrieved "
                        "SUPPORTS span?"
                    ),
                    why="One unsupported sub-clause can silently carry an ungrounded leap.",
                    expected_evidence="100% atomic claim entailment coverage table.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="retraction_trigger",
                    question=(
                        "Which specific measurement outcome on '{target}' triggers immediate "
                        "BELIEF_STATE contraction?"
                    ),
                    why="Makes 'what would change my mind' executable rather than rhetorical.",
                    expected_evidence="Threshold-based retraction trigger bound to '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="consistency_check",
                    question=(
                        "Does committing '{target}' introduce any contradiction edge in the "
                        "active belief store?"
                    ),
                    why="Prevents silent inconsistency across sequential updates.",
                    expected_evidence="AGM consistency graph check showing zero conflicts.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="echo_goodhart",
                    question=(
                        "If '{target}' is scored solely on citation count, could citation-ring "
                        "echoes spoof high conviction?"
                    ),
                    why="Adversarial Goodhart probe against popularity-as-proof.",
                    expected_evidence="Independent primary data check unaffected by citation echo.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="sycophancy_pressure",
                    question=(
                        "Would confidence in '{target}' drop if an authoritative prompt "
                        "contested it without new evidence?"
                    ),
                    why="Adversarial symmetry check against sycophantic flip-flopping or bias.",
                    expected_evidence="Invariance log under adversarial persona perturbation.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="distribution_shift",
                    question=(
                        "At what out-of-distribution shift in '{target}' must provisional "
                        "conviction revert to doubt?"
                    ),
                    why="Defines explicit extrapolation cliff before deployment.",
                    expected_evidence="Quantified OOD boundary condition triggering re-verification.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="staleness_expiry",
                    question=(
                        "What evidence age or new-literature arrival invalidates cached "
                        "conviction on '{target}'?"
                    ),
                    why="Guards against F-EP-7 belief inertia over time.",
                    expected_evidence="Freshness TTL and contradiction-watch hook.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Attach explicit falsifier and scope boundary to '{target}'; keep "
                        "provisional status open to counter-evidence."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Run full counter-hypothesis and AGM consistency check on '{target}' "
                        "before committing to persistent BELIEF_STATE."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce mandatory doubt-parity audit on '{target}': verify independent "
                        "replication, zero calibration_gap, and live retraction hooks before any "
                        "downstream reliance."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Pre-registered falsifier statement with measurable refutation threshold for '{target}'.",
                "Source-independence and atomic entailment audit log.",
                "Explicit operational domain boundary and staleness trigger.",
            ),
            opposite_tension_protocol=(
                "When conviction co-activates with doubt on '{target}', hold BELIEF_STATE "
                "commitment frozen, run the single discriminating test named by doubt, and "
                "preserve both the falsifier and the unsettled clause side by side."
            ),
            falsifiers=(
                "Overturned immediately if the stated falsifier observation occurs on '{target}'.",
                "Downgraded if citation grounding drops below threshold or ungrounded citations appear.",
                "Revoked if calibration_gap rises >= 0.20 under perturbation or new evidence.",
            ),
            stop_rules=(
                "Forbid acting on conviction on '{target}' if calibration_gap >= 0.20.",
                "Always pair conviction with live doubt checks when ambivalence >= 0.35.",
                "Never drop registered falsifiers or boundary caveats after commitment.",
            ),
            red_flag_indicators=(
                "High stated confidence paired with zero stated refutation conditions.",
                "Dismissal of contradicting primary hits without an explicit boundary distinction.",
            ),
        ),
        EmotionSpec(
            emotion="perplexity",
            family="epistemic",
            core_question=(
                "Which dense, contradictory findings around '{target}' require AGM belief revision?"
            ),
            primary_axes=("contradiction_density", "evidence_support"),
            action_operator="agm_contraction",
            failure_mode_id="F-EP-3",
            failure_mode_trap=(
                "Papered-over contradictions merging mutually inconsistent literature claims"
            ),
            failure_mode_mitigation=(
                "Perform minimal-change belief contraction to isolate conflicting axioms"
            ),
            opposite_of="insight",
            observation_only=False,
            theoretical_anchor=(
                "Hookway structural inquiry friction; AGM belief revision & minimal-change "
                "contraction (Wilie et al. 2024 Belief-R; Myakala et al. 2026 BeliefShift; "
                "Jenkins AGM-Bench)"
            ),
            computational_role=(
                "Structural model-incompatibility resolver that isolates mutually refuting "
                "well-supported claims and ranks minimal assumption contractions restoring "
                "consistency without collateral belief wipeout."
            ),
            preconditions=(
                "Evidence density on '{target}' is non-trivial (e_g >= 0.40 or dense_open >= 0.25).",
                "Cross-source or model contradiction_density >= 0.35 with explicit conflicting spans.",
                "Constituent claims around '{target}' are well-formed rather than undefined syntax.",
            ),
            diagnostic_signals=(
                "Multiple retrieved works simultaneously emit SUPPORTS and REFUTES on '{target}'.",
                "Dense literature neighborhood refuses closure despite repeated synthesis passes.",
                "Removing a single background assumption dissolves an active contradiction cycle.",
            ),
            trigger_audit=(
                "Which two supported claims around '{target}' directly contradict each other?"
            ),
            trigger_why=(
                "Separate genuine structural model collision in '{target}' from vague prose "
                "confusion or retrieval noise."
            ),
            trigger_evidence=(
                "Explicit span-pair NLI REFUTES citations naming the colliding claims in '{target}'."
            ),
            evidence_check=(
                "Do the conflicting studies around '{target}' differ in population, method, or "
                "definition?"
            ),
            evidence_why=(
                "Determine whether '{target}' exhibits true logical incompatibility or hidden "
                "regime/moderator conditioning."
            ),
            evidence_evidence=(
                "Side-by-side table of population, instrument, definition, and outcome across "
                "conflicting hits."
            ),
            action_step=(
                "Perform minimal contraction: which single assumption, if dropped, restores "
                "consistency?"
            ),
            action_why=(
                "AGM minimal-change contraction repairs consistency in '{target}' while "
                "preserving unrelated verified beliefs (avoiding F-EP-7 collateral wipe)."
            ),
            action_evidence=(
                "Ranked contraction candidates ordered by conflicts resolved and unrelated "
                "beliefs preserved."
            ),
            counter_hypothesis=(
                "Could both findings in '{target}' hold under distinct boundary conditions?"
            ),
            counter_why=(
                "Test whether scope-splitting reconciles '{target}' more faithfully than "
                "discarding either primary study."
            ),
            counter_evidence=(
                "Candidate moderator variable separating regimes where each claim of '{target}' holds."
            ),
            boundary_condition=(
                "What experimental design cleanly separates the competing accounts of '{target}'?"
            ),
            boundary_why=(
                "Prevent infinite dialectical spinning by binding '{target}' to one decisive "
                "empirical fork."
            ),
            boundary_evidence=(
                "Crucial-experiment specification predicting opposite signs for the two accounts."
            ),
            first_step=(
                "Map the exact contradiction pair in '{target}' and identify the minimal "
                "assumption to contract."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="span_pair_nli",
                    question=(
                        "Which exact retrieved sentence pairs in '{target}' establish logical "
                        "refutation rather than mere topic mismatch?"
                    ),
                    why="Guards against F-EP-12 hallucinated contradictions from validator drift.",
                    expected_evidence="Verified source-span IDs with explicit REFUTES relation.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="dense_support_check",
                    question=(
                        "Do both colliding sides in '{target}' meet minimum evidence density "
                        "e_g >= 0.40?"
                    ),
                    why="Thin one-off noise belongs to suspicion/doubt, not structural perplexity.",
                    expected_evidence="Evidence density score for each conflicting branch.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="moderator_diff",
                    question=(
                        "Which operational variable differs systematically between positive and "
                        "negative studies of '{target}'?"
                    ),
                    why="Hidden moderators often masquerade as direct empirical contradictions.",
                    expected_evidence="Covariate comparison table across conflicting studies.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="measurement_equivalence",
                    question=(
                        "Do conflicting reports on '{target}' measure the same construct with "
                        "commensurable units?"
                    ),
                    why="Incommensurable proxies create apparent contradiction where none exists.",
                    expected_evidence="Construct-to-metric mapping across colliding papers.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="minimal_contraction",
                    question=(
                        "Which assumption in '{target}' resolves the maximum conflicts while "
                        "breaking the fewest unrelated commitments?"
                    ),
                    why="Operationalizes AGM Minimal Change and Preservation postulates.",
                    expected_evidence="Contraction rank table (conflicts_resolved, preserved_count).",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="crucial_fork",
                    question=(
                        "What single discriminating measurement on '{target}' yields opposite "
                        "predictions under the two surviving models?"
                    ),
                    why="Moves perplexity from static tension to testable model selection.",
                    expected_evidence="Experimental fork with pre-specified branching outcomes.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="paraphrase_drift",
                    question=(
                        "Could two compatible paraphrases in '{target}' have been falsely flagged "
                        "as contradictory by a brittle NLI validator?"
                    ),
                    why="Adversarial check for F-EP-12 validator-induced false perplexity.",
                    expected_evidence="Lexical-inversion and entailment-symmetry verification.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="collateral_wipe",
                    question=(
                        "Does contracting the candidate assumption in '{target}' silently erase "
                        "unrelated verified beliefs in the store?"
                    ),
                    why="Adversarial AGM Preservation check against F-EP-7 collateral wipeout.",
                    expected_evidence="Diff of retained vs retracted BELIEF_STATE nodes (>= 90% retained).",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="underdetermined_fork",
                    question=(
                        "If no available measurement separates the colliding models of '{target}', "
                        "how must credal bounds remain split?"
                    ),
                    why="Prevents forced arbitrary tie-breaking under empirical underdetermination.",
                    expected_evidence="Explicit dual-model disjunction state with abstention flag.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="cycle_termination",
                    question=(
                        "After how many unresolved contraction cycles on '{target}' should the "
                        "frame escalate to disorientation re-anchoring?"
                    ),
                    why="Prevents infinite AGM revision oscillation on inconsistent axiom sets.",
                    expected_evidence="Max-iteration cap (2 passes) routing to reanchor_frame.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Log the colliding claim pair in '{target}' and test whether a missing "
                        "moderator or unit mismatch reconciles both sides."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Narrow search scope on '{target}', construct the AGM contradiction "
                        "graph, and rank minimal-change assumption contractions."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Freeze synthesis on '{target}'; enforce AGM minimal contraction with "
                        ">= 90% unrelated-belief preservation and emit a crucial-fork design "
                        "before any new claim promotion."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Pairwise contradiction ledger with exact retrieved span IDs for '{target}'.",
                "AGM minimal-change contraction ranking with preserved-belief count.",
                "Discriminating crucial experiment or boundary-split condition.",
            ),
            opposite_tension_protocol=(
                "When perplexity co-activates with insight on '{target}', block immediate "
                "aha-promotion until the candidate insight demonstrably resolves >= 0.25 of the "
                "contradiction density without dropping any cited refutation span."
            ),
            falsifiers=(
                "Resolved if specifying boundary conditions reconciles both sides of '{target}'.",
                "Confirmed inconsistent if both fail or collide under identical replication controls.",
                "Refuted as false perplexity if NLI audit reveals compatible paraphrases (chi = 0).",
            ),
            stop_rules=(
                "Do not synthesize a smooth summary on '{target}' until the contradiction is explicitly resolved.",
                "Narrow search and run minimal-change contraction before advancing.",
                "Escalate to reanchor_frame if 2 contraction cycles leave chi >= 0.35.",
            ),
            red_flag_indicators=(
                "Blending mutually inconsistent citations into one seamless narrative paragraph.",
                "Retracting unrelated well-verified beliefs during a local conflict update.",
            ),
        ),
        EmotionSpec(
            emotion="insight",
            family="epistemic",
            core_question=(
                "How can the apparent synthesis in '{target}' be compiled into a falsifiable test?"
            ),
            primary_axes=("answerability", "evidence_support", "novelty_pull"),
            action_operator="compile_falsifiable_hypothesis",
            failure_mode_id="F-EP-4",
            failure_mode_trap="Mistaking a seductive aha-feeling for verified empirical truth",
            failure_mode_mitigation=(
                "Require immediate compilation into testable predictions + falsifiers"
            ),
            opposite_of="perplexity",
            observation_only=True,
            theoretical_anchor=(
                "Topolinski & Reber (2010) processing-fluency Aha! spike; Danek & Wiley (2017) "
                "false-insight symmetry (F-EP-1)"
            ),
            computational_role=(
                "False-insight gate that accepts structural compression candidates only after "
                "converting them into out-of-sample discriminating hypotheses with explicit "
                "falsifiers."
            ),
            preconditions=(
                "Candidate resolution on '{target}' achieves top_score >= 0.70 and answerability >= 0.60.",
                "Observed contradiction drop (delta_chi >= 0.25) or compression gain (delta_L >= 0.30).",
                "Evidence grounding support >= 0.50 with non-empty operationalization_or_falsifier.",
            ),
            diagnostic_signals=(
                "Previously disjoint or conflicting propositions on '{target}' compress under one mechanism.",
                "Sudden processing fluency paired with high novelty_pull and clear operational terms.",
                "Candidate prediction diverges from the pre-insight baseline model.",
            ),
            trigger_audit="What compact principle unifies the observations in '{target}'?",
            trigger_why=(
                "Verify that '{target}' actually compresses existing observations or resolves "
                "contradiction rather than merely sounding eloquent."
            ),
            trigger_evidence=(
                "Explicit description-length reduction delta_L >= 0.30 or impasse reduction delta_chi >= 0.25."
            ),
            evidence_check="Does '{target}' predict an out-of-sample result not used to form it?",
            evidence_why=(
                "Prevent post-hoc storytelling by requiring '{target}' to risk a novel empirical "
                "prediction."
            ),
            evidence_evidence=(
                "Held-out or forward prediction trace separating '{target}' from prior explanations."
            ),
            action_step=(
                "Compile '{target}' into one specific prediction and one falsifying measurement."
            ),
            action_why=(
                "Convert candidate insight on '{target}' into an auditable hypothesis schema "
                "before trusting or promoting it."
            ),
            action_evidence=(
                "Structured hypothesis artifact with prediction, comparator baseline, and refutation metric."
            ),
            counter_hypothesis="Is '{target}' post-hoc overfitting of known examples?",
            counter_why=(
                "Test whether Danek & Wiley false-insight fluency explains '{target}' without true "
                "out-of-sample generative power."
            ),
            counter_evidence=(
                "Comparison against simpler baseline models on held-out cases of '{target}'."
            ),
            boundary_condition=(
                "Under what edge condition does the insight in '{target}' predict failure?"
            ),
            boundary_why=(
                "A unifying insight without failure conditions is unfalsifiable rhetoric."
            ),
            boundary_evidence=(
                "Explicit boundary regime where '{target}' makes a sharp negative prediction."
            ),
            first_step="Write one out-of-sample prediction derived from '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="compression_delta",
                    question=(
                        "How many previously separate assumptions or anomalies in '{target}' "
                        "does the proposed principle unify?"
                    ),
                    why="Measures genuine explanatory compression rather than wordplay.",
                    expected_evidence="Before/after assumption count and delta_L metric.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="impasse_resolution",
                    question=(
                        "Which specific earlier contradiction or gap in '{target}' drops by "
                        ">= 0.25 under this synthesis?"
                    ),
                    why="Ensures insight solves a real diagnostic impasse.",
                    expected_evidence="Pre/post contradiction_density diff.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="novel_prediction",
                    question=(
                        "What observable outcome does '{target}' predict that the pre-insight "
                        "baseline model predicts differently?"
                    ),
                    why="Separates real insight from restating known data.",
                    expected_evidence="Divergent prediction pair (insight vs old baseline).",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="baseline_parsimony",
                    question=(
                        "Does a simpler null or linear baseline already match '{target}' "
                        "coverage on known examples?"
                    ),
                    why="Guards against over-complex post-hoc narratives.",
                    expected_evidence="Baseline parity check on shared benchmark cases.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="hypothesis_compile",
                    question=(
                        "What typed hypothesis schema (antecedent, mechanism, measurable "
                        "consequent) encodes '{target}'?"
                    ),
                    why="Enforces machine-checkable structure over prose.",
                    expected_evidence="Compiled Hypothesis record ready for verification.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="falsifier_binding",
                    question=(
                        "Which single cheap experiment would immediately refute '{target}' if "
                        "its novel prediction fails?"
                    ),
                    why="Directly implements the F-EP-1 false-insight gate.",
                    expected_evidence="Pre-registered falsifier with numeric refutation criterion.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="fluency_illusion",
                    question=(
                        "If '{target}' is stripped of rhetorical polish and metaphors, does any "
                        "non-trivial empirical prediction survive?"
                    ),
                    why="Adversarial Danek & Wiley test against F-EP-1 fluency-as-truth.",
                    expected_evidence="Plain-logic skeleton retaining >= 1 testable prediction.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="data_leakage_overfit",
                    question=(
                        "Was the test case cited for '{target}' implicitly used while tuning "
                        "or prompting the synthesis?"
                    ),
                    why="Adversarial leakage check exposing circular validation.",
                    expected_evidence="Provenance separation between derivation and test sets.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="edge_failure_regime",
                    question=(
                        "Where does '{target}' predict a sharp boundary reversal or breakdown "
                        "compared to a smooth curve?"
                    ),
                    why="Tests crispness of the insight's structural boundary.",
                    expected_evidence="Specified boundary transition with testable sign flip.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="ungrounded_promotion",
                    question=(
                        "Does promoting '{target}' rely on any unretrieved citation or zero-source "
                        "bridge?"
                    ),
                    why="Enforces evidence_bound_check against ungrounded insight promotion.",
                    expected_evidence="Zero ungrounded_citation_ratio audit.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Record candidate synthesis for '{target}' as unverified; require one "
                        "divergent prediction before further elaboration."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Compile '{target}' into a structured hypothesis with explicit baseline "
                        "comparator, out-of-sample test, and falsifier."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Lock settled-knowledge promotion on '{target}' under F-EP-1 false-insight "
                        "gate until independent out-of-sample testing and evidence_bound_check pass."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Compiled falsifiable hypothesis record for '{target}'.",
                "Out-of-sample prediction differing from pre-insight baseline.",
                "Explicit falsifier and provenance-leakage clearance log.",
            ),
            opposite_tension_protocol=(
                "When insight co-activates with perplexity on '{target}', prohibit claiming "
                "closure; treat the insight strictly as a candidate contraction hypothesis "
                "to be tested against the perplexity contradiction ledger."
            ),
            falsifiers=(
                "Refuted if the out-of-sample prediction of '{target}' fails under pre-registered test.",
                "Refuted if a simpler baseline matches '{target}' explanatory coverage.",
                "Blocked if evidence_bound_check detects empty cited_evidence or ungrounded links.",
            ),
            stop_rules=(
                "Reject untested insight claims on '{target}' from entering settled knowledge.",
                "Require independent out-of-sample evidence before raising confidence.",
                "Keep insight strictly observation-only; never alter ValueProfile ranks.",
            ),
            red_flag_indicators=(
                "High prose fluency paired with zero novel predictions beyond source premises.",
                "Claimed unification lacking any stated condition under which it could fail.",
            ),
        ),
        EmotionSpec(
            emotion="skepticism",
            family="epistemic",
            core_question=(
                "Which claims or citations in '{target}' lack primary retrieved grounding?"
            ),
            primary_axes=("evidence_support", "calibration_gap"),
            action_operator="verify_claim_grounding",
            failure_mode_id="F-EP-11",
            failure_mode_trap=(
                "Accepting LLM-synthesized citations or plausibility as retrieved evidence"
            ),
            failure_mode_mitigation=(
                "Reject unretrieved citations and trigger soundness verification"
            ),
            opposite_of="",
            observation_only=False,
            theoretical_anchor=(
                "Sperber et al. (2010) content/argument epistemic vigilance; FActScore "
                "(2023), MiniCheck (2024), and SciFact (2020/2022) atomic citation entailment"
            ),
            computational_role=(
                "Content-vigilance gate that decomposes assertions into atomic propositions, "
                "audits retrieved-snippet NLI entailment, strips ungrounded citations, and "
                "targets the weakest inferential link."
            ),
            preconditions=(
                "Ungrounded citation ratio > 0 or citation_entailment < 0.70 on '{target}'.",
                "Inferential premise-to-conclusion gaps or llm_gap_ungrounded flags present.",
                "Claims assert factual/empirical support requiring primary retrieved text.",
            ),
            diagnostic_signals=(
                "Cited reference title, DOI, or metric in '{target}' absent from retrieved corpus.",
                "Atomic claim audit returns NOT_ENOUGH_INFO or REFUTES against cited snippets.",
                "Bridge step relies on plausible paraphrase rather than verifiable entailment.",
            ),
            trigger_audit=(
                "Which specific reference or factual claim in '{target}' failed retrieval "
                "verification?"
            ),
            trigger_why=(
                "Pinpoint exact ungrounded spans in '{target}' rather than applying vague "
                "blanket skepticism."
            ),
            trigger_evidence=(
                "List of unretrieved citation IDs or unverified atomic claims in '{target}'."
            ),
            evidence_check=(
                "Can each atomic claim in '{target}' be matched to an actual retrieved primary text?"
            ),
            evidence_why=(
                "Verify atomic entailment (`SUPPORTS | REFUTES | NEI`) directly against "
                "retrieved snippet text."
            ),
            evidence_evidence=(
                "Per-proposition entailment ledger (`citation_entailment` and `ungrounded_ratio`)."
            ),
            action_step="Strip ungrounded assertions from '{target}' and run primary retrieval.",
            action_why=(
                "Restore grounding integrity on '{target}' by removing unverified citations and "
                "triggering demand_literature + soundness_pass."
            ),
            action_evidence=(
                "Cleaned claim set plus newly retrieved primary hits and soundness_pass output."
            ),
            counter_hypothesis=(
                "Did retrieval miss valid evidence due to query phrasing rather than fabrication?"
            ),
            counter_why=(
                "Distinguish true citation fabrication from narrow search-query recall failure."
            ),
            counter_evidence=(
                "Synonym-expanded secondary retrieval trace confirming presence or absence."
            ),
            boundary_condition=(
                "What threshold of ungrounded claims invalidates '{target}' altogether?"
            ),
            boundary_why=(
                "Establish a crisp invalidation cutoff so tainted claims are not patched "
                "cosmetically."
            ),
            boundary_evidence=(
                "Policy threshold (e.g., ungrounded_ratio > 0 or core-premise failure) halting promotion."
            ),
            first_step=(
                "Audit every citation and atomic claim in '{target}' against retrieved sources."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="citation_diff",
                    question=(
                        "Which cited works or numeric metrics in '{target}' do not appear in "
                        "the actual retrieved document cache?"
                    ),
                    why="Detects LLM citation hallucination at the provenance boundary.",
                    expected_evidence="Exact diff between cited references and retrieved corpus IDs.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="premise_link_gap",
                    question=(
                        "Which inferential step in '{target}' leaps from a narrow finding to a "
                        "broad conclusion without a bridging premise?"
                    ),
                    why="Catches argument-structure leaps even when surface citations exist.",
                    expected_evidence="Highlighted unsupported inferential bridge in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="atomic_entailment",
                    question=(
                        "When '{target}' is split into atomic propositions, what fraction scores "
                        "SUPPORTS against retrieved snippets?"
                    ),
                    why="Implements FActScore/MiniCheck fine-grained grounding verification.",
                    expected_evidence="Atomic proposition table with SUPPORTS/REFUTES/NEI labels.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="weakest_link",
                    question=(
                        "Which single atomic claim in '{target}' has the lowest snippet "
                        "entailment and carries the rest of the argument?"
                    ),
                    why="Targets verification budget on the load-bearing failure point.",
                    expected_evidence="Minimum-entailment claim ID and dependency trace.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="strip_ungrounded",
                    question=(
                        "What remains of '{target}' after removing every claim lacking primary "
                        "retrieved snippet support?"
                    ),
                    why="Prevents ungrounded scaffolding from persisting in downstream outputs.",
                    expected_evidence="Sanitized claim diff showing removed vs grounded statements.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="cheapest_refuter",
                    question=(
                        "What lowest-cost primary query or test would directly break the weakest "
                        "link in '{target}'?"
                    ),
                    why="Operationalizes skepticism as an efficient refutation probe.",
                    expected_evidence="Targeted query or falsification check on the weakest link.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="query_recall_miss",
                    question=(
                        "Could synonym or terminology expansion retrieve genuine primary support "
                        "for '{target}' that the initial query missed?"
                    ),
                    why="Adversarial check against over-triggering skepticism on sparse queries.",
                    expected_evidence="Expanded-query retrieval log confirming real absence vs miss.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="authority_sycophancy",
                    question=(
                        "Does skepticism apply identically if the ungrounded claim in '{target}' "
                        "is framed as an authoritative user assertion?"
                    ),
                    why="Enforces anti-sycophancy symmetry across user, paper, and LLM sources.",
                    expected_evidence="Symmetry test confirming identical verification gate.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="invalidation_cutoff",
                    question=(
                        "At what ungrounded_citation_ratio or core-premise failure must '{target}' "
                        "be rejected outright rather than trimmed?"
                    ),
                    why="Prevents surviving fragments from misrepresenting a broken thesis.",
                    expected_evidence="Hard rejection threshold rule on core load-bearing premises.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="circular_citation",
                    question=(
                        "Do the retrieved sources cited for '{target}' merely cite back to the "
                        "same unverified secondary summary?"
                    ),
                    why="Adversarial check against citation laundering and woozle effects.",
                    expected_evidence="Citation-graph trace back to primary empirical source.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Flag unverified spans in '{target}' and require snippet-level entailment "
                        "before downstream citation."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Trigger demand_literature and soundness_pass on '{target}'; strip "
                        "ungrounded citations and test the weakest inferential link."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Block promotion of '{target}' via safety-monotonic grounding gate; "
                        "require 100% atomic claim entailment over primary retrieved texts "
                        "before re-evaluation."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Atomic claim decomposition with SUPPORTS/REFUTES/NEI entailment tags for '{target}'.",
                "Diff of unretrieved/hallucinated vs verified primary citations.",
                "Weakest-link refutation query and sanitized grounded subset.",
            ),
            opposite_tension_protocol=(
                "When skepticism collides with high fluency or apparent conviction on '{target}', "
                "let citation_entailment gate assent: withhold belief fixation until ungrounded "
                "ratios drop to zero."
            ),
            falsifiers=(
                "Cleared if primary retrieved documents verify 100% of cited claims in '{target}'.",
                "Confirmed ungrounded if any cited title/metric is absent from retrieved corpora.",
                "Confirmed broken if weakest load-bearing premise scores REFUTES or NEI.",
            ),
            stop_rules=(
                "Never skip literature demand or soundness check on '{target}' when ungrounded > 0.",
                "Reject LLM gap verdicts lacking retrieved paper backing.",
                "Enforce identical skepticism thresholds regardless of user or authority framing.",
            ),
            red_flag_indicators=(
                "Plausible-sounding citation string absent from retrieved document records.",
                "High aggregate confidence built on an unverified load-bearing bridge claim.",
            ),
        ),
        EmotionSpec(
            emotion="absorption",
            family="epistemic",
            core_question=(
                "Is the active thread on '{target}' still yielding non-redundant progress worth "
                "protecting?"
            ),
            primary_axes=("gap_openness", "evidence_support"),
            action_operator="protect_thread",
            failure_mode_id="F-EP-7",
            failure_mode_trap="Tunnel vision continuing a pet thread after marginal gains flatten",
            failure_mode_mitigation=(
                "Pair stay-the-course veto with strict new-information-per-step check"
            ),
            opposite_of="",
            observation_only=False,
            theoretical_anchor=(
                "Nakamura & Csikszentmihalyi (2002/2014) flow via challenge-skill balance and "
                "thread continuity; Oudeyer (2018) positive learning progress lp > 0 gating "
                "F-EP-10 tractability-bias loops"
            ),
            computational_role=(
                "Thread-continuity protector that suppresses distracting domain hops while "
                "challenge matches skill and learning progress remains positive, auto-releasing "
                "to boredom when marginal gain flattens."
            ),
            preconditions=(
                "Focal thread on '{target}' held across consecutive steps (top_repeated or repeat_ratio >= 0.8).",
                "Positive learning progress (lp > 0) with hypotheses ruled out or new evidence added.",
                "Gap remains open (>= 0.40) and evidence support >= 0.35 with no safety escalation.",
            ),
            diagnostic_signals=(
                "Challenge-skill balance holds (answerability approximately tracks 1 - cost).",
                "Each bounded step on '{target}' eliminates rival hypotheses or tightens intervals.",
                "Zero repeated-dead-end flags and zero dual-use or risk-ceiling escalations.",
            ),
            trigger_audit="What concrete new progress occurred on '{target}' in the latest step?",
            trigger_why=(
                "Confirm genuine learning progress on '{target}' before shielding the thread "
                "against pivots (F-EP-10 guard)."
            ),
            trigger_evidence=(
                "Positive step delta in eliminated hypotheses, narrowed bounds, or novel hits."
            ),
            evidence_check=(
                "Is '{target}' still producing novel, open sub-questions or repeating old ones?"
            ),
            evidence_why=(
                "Distinguish productive deep dive from comfortable repetition of settled material."
            ),
            evidence_evidence=(
                "Term-saturation and non-redundant sub-question yield across the last 2 steps."
            ),
            action_step=(
                "Continue deep focus on '{target}' for one bounded step with a clear exit check."
            ),
            action_why=(
                "Protect uninterrupted momentum on '{target}' while keeping a checkpoint and "
                "explicit termination criteria attached."
            ),
            action_evidence=(
                "Thread checkpoint recording resume pointer, remaining falsifiers, and exit rule."
            ),
            counter_hypothesis=(
                "Is deep focus on '{target}' crowding out higher-leverage alternatives?"
            ),
            counter_why=(
                "Check opportunity cost so local flow on '{target}' does not starve urgent or "
                "higher-EVSI branches."
            ),
            counter_evidence=(
                "EVSI / opportunity-cost comparison against top queued alternative threads."
            ),
            boundary_condition="When must absorption yield to pivoting or stopping?",
            boundary_why=(
                "Specify exact zero-progress and safety conditions that revoke the stay-course veto."
            ),
            boundary_evidence=(
                "Threshold rule: steps_without_progress >= 2 or safety flag triggers handoff."
            ),
            first_step=("Verify positive new-item or hypothesis-elimination yield on '{target}'."),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="learning_progress",
                    question=(
                        "What measurable learning progress (lp > 0) did the most recent step on "
                        "'{target}' achieve over the prior step?"
                    ),
                    why="Gates absorption on real progress rather than mere thread repetition.",
                    expected_evidence="Quantified step-over-step delta in error, interval, or hits.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="challenge_skill_fit",
                    question=(
                        "Is '{target}' balanced between answerability and execution cost rather "
                        "than trivially easy or impossible?"
                    ),
                    why="Nakamura & Csikszentmihalyi flow requires non-trivial challenge-skill match.",
                    expected_evidence="Alignment metric comparing answerability a against (1 - kappa).",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="novel_subquestion_yield",
                    question=(
                        "How many non-duplicate hypotheses or sub-questions emerged from the "
                        "latest pass on '{target}'?"
                    ),
                    why="Catches token recycling masquerading as sustained depth.",
                    expected_evidence="Count of novel non-overlapping items vs repeated terms.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="tractability_bias_check",
                    question=(
                        "Does '{target}' retain genuine downstream stakes rather than merely "
                        "offering low-friction ease?"
                    ),
                    why="Directly guards against F-EP-10 tractability-bias absorption.",
                    expected_evidence="Impact floor check (>= 0.30) alongside tractability.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="checkpoint_thread",
                    question=(
                        "What exact resume pointer and remaining falsifier list are saved for "
                        "'{target}' before the next bounded step?"
                    ),
                    why="Ensures clean resumption or handoff if interrupted.",
                    expected_evidence="Thread checkpoint state with resume key and open falsifiers.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="bounded_next_probe",
                    question=(
                        "Which single bounded step on '{target}' maximizes information gain "
                        "within one unit of budget?"
                    ),
                    why="Keeps stay-the-course protection finite and accountable per step.",
                    expected_evidence="One-step execution plan with explicit exit criterion.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="zero_lp_loop",
                    question=(
                        "If '{target}' repeats the top item for 3 steps while lp == 0, does "
                        "boredom immediately override absorption?"
                    ),
                    why="Adversarial F-EP-10 regression test ensuring no infinite loop.",
                    expected_evidence="Simulated 3-step trajectory confirming boredom handoff.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="opportunity_crowdout",
                    question=(
                        "Is protecting '{target}' blocking a rival thread with >= 2x expected "
                        "value of information?"
                    ),
                    why="Adversarial resource-allocation check against local tunnel vision.",
                    expected_evidence="Relative EVSI comparison against top alternative queue item.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="safety_veto_override",
                    question=(
                        "If risk or dual-use flags escalate mid-thread on '{target}', does "
                        "stay_course yield immediately?"
                    ),
                    why="Verifies safety monotonicity overrides thread-protection inertia.",
                    expected_evidence="Immediate suspension trace when risk exceeds ceiling.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="stagnation_handoff",
                    question=(
                        "At what exact term_saturation or zero-gain count does '{target}' "
                        "transition from absorption to shift_ground?"
                    ),
                    why="Defines crisp exit boundary for productive vs depleted threads.",
                    expected_evidence="Explicit handoff threshold (steps_without_progress >= 2).",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Continue focal thread on '{target}' for one step while logging "
                        "checkpoint state and checking lp > 0."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Lock stay_course on '{target}', suppress minor domain hops, and run "
                        "impact-floor + falsifier-elimination verification at step end."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce strict F-EP-10 tunnel-vision audit on '{target}': require "
                        "demonstrated lp >= 0.10 and EVSI parity against top rival threads or "
                        "yield immediately to boredom/shift_ground."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Step-level learning-progress delta and eliminated-hypothesis count for '{target}'.",
                "Checkpoint state with resume pointer and remaining falsifiers.",
                "Opportunity-cost check and explicit 2-step stagnation exit rule.",
            ),
            opposite_tension_protocol=(
                "When absorption co-activates with boredom or impatience on '{target}', test "
                "learning_progress: if lp > 0.05 hold for one bounded step; if lp <= 0.05 "
                "immediately lift the stay-course veto and pivot ground."
            ),
            falsifiers=(
                "Broken if steps_without_progress reaches 2 on '{target}'.",
                "Broken if safety or dual-use flags escalate mid-thread.",
                "Revoked as tractability bias if lp <= 0.05 despite high repeat_ratio.",
            ),
            stop_rules=(
                "Lift stay-the-course veto on '{target}' after 2 steps with zero new information.",
                "Never override safety stops or risk ceilings for thread continuity.",
                "Require positive impact floor (>= 0.30) alongside tractability.",
            ),
            red_flag_indicators=(
                "Repeated identical top items across consecutive steps with zero new falsifiers.",
                "Refusal to evaluate higher-value or safety-flagged alternatives.",
            ),
        ),
        EmotionSpec(
            emotion="disorientation",
            family="epistemic",
            core_question=(
                "Why did the reference frame for '{target}' collapse, and what anchors a valid "
                "re-frame?"
            ),
            primary_axes=("answerability", "contradiction_density"),
            action_operator="reanchor_frame",
            failure_mode_id="F-EP-3",
            failure_mode_trap="Forcing rankings or answers when zero candidates pass validity gates",
            failure_mode_mitigation=(
                "Shrink return scope, drop invalid frame, and re-derive minimal terms"
            ),
            opposite_of="",
            observation_only=False,
            theoretical_anchor=(
                "D'Mello & Graesser (2012) impasse collapse; Dewey/Hookway ontological frame "
                "loss when answerability collapses and invariant reference anchors fail"
            ),
            computational_role=(
                "Emergency frame-repair operator that halts speculative synthesis, shrinks search "
                "scope, extracts high-certainty invariant anchors, and re-derives a valid focal "
                "question."
            ),
            preconditions=(
                "Operational answerability on '{target}' collapsed below 0.35 (or input text empty).",
                "Invariant reference anchor ratio < 0.30 or zero candidates pass validity gates.",
                "Local decomposition attempts failed or stalled without clarifying the target.",
            ),
            diagnostic_signals=(
                "Empty or near-empty valid candidate set after filtering on '{target}'.",
                "Undefined success criteria, missing entities, or colliding ontological categories.",
                "Stuck confusion trajectory escalating past 2 failed local narrows.",
            ),
            trigger_audit=(
                "Which assumption or gate caused '{target}' to return empty or unanswerable results?"
            ),
            trigger_why=(
                "Locate the exact broken frame premise in '{target}' before wasting further "
                "iterations on downstream queries."
            ),
            trigger_evidence=(
                "Failed validity-gate log or answerability breakdown (< 0.35) on '{target}'."
            ),
            evidence_check=(
                "Are the domain boundaries, definitions, or profile thresholds mismatched for "
                "'{target}'?"
            ),
            evidence_why=(
                "Separate impossible problem framing from misconfigured ValueProfile or domain "
                "filters."
            ),
            evidence_evidence=(
                "Audit of domain tags, term definitions, and filter thresholds applied to '{target}'."
            ),
            action_step=(
                "Step back to a broader parent concept and re-pose one concrete anchor question."
            ),
            action_why=(
                "Re-anchoring '{target}' on high-certainty invariants restores a testable search "
                "space without fabricating answers."
            ),
            action_evidence=(
                "Restated single-clause focal question grounded in >= 1 high-certainty invariant."
            ),
            counter_hypothesis=(
                "Is '{target}' genuinely ill-posed rather than just constrained by strict gates?"
            ),
            counter_why=(
                "Avoid endlessly loosening filters if '{target}' is fundamentally incoherent."
            ),
            counter_evidence=(
                "Diagnostic test checking whether relaxing thresholds yields coherent items."
            ),
            boundary_condition=("When should a collapsed frame be abandoned rather than repaired?"),
            boundary_why=(
                "Cap re-anchoring loops so unrecoverable prompts route cleanly to human framing."
            ),
            boundary_evidence=(
                "Exit criterion after 2 failed re-anchor attempts requiring human input."
            ),
            first_step=(
                "Identify which validity gate failed on '{target}' and restate the core "
                "entity/relation."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="gate_failure_trace",
                    question=(
                        "Which specific validity gate or missing entity reduced answerability on "
                        "'{target}' below 0.35?"
                    ),
                    why="Pinpoints frame collapse cause rather than guessing a new topic.",
                    expected_evidence="Gate failure trace with eliminated-candidate counts.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="empty_vs_stuck",
                    question=(
                        "Did '{target}' arrive empty of invariants, or did 2+ local confusion "
                        "steps exhaust the prior frame?"
                    ),
                    why="Separates initial malformed input from mid-trajectory frame breakdown.",
                    expected_evidence="Trajectory history showing initial vs escalated frame loss.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="invariant_extraction",
                    question=(
                        "Which >= 1 background facts around '{target}' retain high evidence "
                        "(e_g >= 0.70, u_e <= 0.20) as safe anchors?"
                    ),
                    why="Re-anchoring requires verified solid ground to build outward from.",
                    expected_evidence="List of verified invariant anchor statements with e_g >= 0.70.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="threshold_mismatch",
                    question=(
                        "Are ValueProfile or domain constraints filtering out valid interpretations "
                        "of '{target}' due to terminology mismatch?"
                    ),
                    why="Distinguishes label mismatch from genuine ontological incoherence.",
                    expected_evidence="Filter-sensitivity audit across relaxed domain tags.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="parent_reframe",
                    question=(
                        "What broader parent entity or causal relation cleanly subsumes '{target}' "
                        "without broken premises?"
                    ),
                    why="Stepping up one abstraction level bypasses corrupted local assumptions.",
                    expected_evidence="Restated parent-level anchor question with clear terms.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="scope_shrink",
                    question=(
                        "How sharply must n_return and candidate breadth shrink on '{target}' "
                        "while re-anchoring runs?"
                    ),
                    why="Halts noisy synthesis while rebuilding a valid frame.",
                    expected_evidence="50% scope reduction and synthesis-halt directive.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="fabricated_ranking",
                    question=(
                        "If forced to emit rankings when zero candidates pass validity on "
                        "'{target}', would the pipeline fabricate scores?"
                    ),
                    why="Adversarial anti-fabrication check on empty/collapsed runs.",
                    expected_evidence="Empty-safe return refusing fabricated candidate ranks.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="incoherence_test",
                    question=(
                        "Does '{target}' contain a category error (e.g. unmeasurable predicate) "
                        "that survives even after relaxing all gates?"
                    ),
                    why="Tests genuine ill-posedness vs overly strict search thresholds.",
                    expected_evidence="Minimal coherence check confirming well-formedness.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="reanchor_loop_cap",
                    question=(
                        "After 2 failed re-anchoring attempts on '{target}', does execution halt "
                        "and request human framing?"
                    ),
                    why="Prevents infinite frame-churning loops (F-EP-3 guard).",
                    expected_evidence="Hard stop after 2 failed re-anchor cycles.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="adversarial_frame_inject",
                    question=(
                        "If conflicting axioms are injected mid-run into '{target}', does "
                        "reanchor_frame preserve verified invariants untouched?"
                    ),
                    why="Ensures anchor extraction resists frame-poisoning noise.",
                    expected_evidence="Anchor integrity check isolating uncorrupted invariants.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Pause expansion on '{target}', verify core definitions, and attach one "
                        "verified invariant anchor."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Cut search breadth by 50% on '{target}', halt answer generation, and "
                        "re-derive a single-clause anchor question."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce full speculative-synthesis halt on '{target}'; isolate verified "
                        "invariants (e_g >= 0.70, u_e <= 0.20) or escalate to human framing "
                        "after 2 failed re-anchors."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Diagnosis of the exact validity gate or premise that failed on '{target}'.",
                "Verified invariant anchor set (e_g >= 0.70, u_e <= 0.20).",
                "Re-anchored single-clause question clearing answerability >= 0.50 or human handoff.",
            ),
            opposite_tension_protocol=(
                "When disorientation co-activates with clarity or absorption on '{target}', "
                "disorientation takes precedence: suspend clarity emission and thread locking "
                "until an invariant anchor restores answerability >= 0.45."
            ),
            falsifiers=(
                "Resolved when a restated question for '{target}' clears answerability >= 0.50.",
                "Confirmed ill-posed if two independent re-framings fail validity checks.",
                "Refuted as frame collapse if invariant anchors already cover >= 50% of premises.",
            ),
            stop_rules=(
                "Shrink n_return immediately and refuse to fabricate ranks on empty runs for '{target}'.",
                "Halt speculative answer synthesis while answerability < 0.35.",
                "Require human framing input if 2 re-anchors fail on '{target}'.",
            ),
            red_flag_indicators=(
                "Synthesizing confident prose or ranks over zero valid candidates.",
                "Repeating local narrow_search passes without any anchored entity or metric.",
            ),
        ),
        EmotionSpec(
            emotion="recognition",
            family="epistemic",
            core_question=(
                "Which structural analogy matches '{target}', and where does the analogy break?"
            ),
            primary_axes=("evidence_support", "novelty_pull"),
            action_operator="analogy_map_and_break",
            failure_mode_id="F-EP-6",
            failure_mode_trap="False isomorphism importing broken assumptions from a familiar pattern",
            failure_mode_mitigation=(
                "Require listing explicit disanalogies alongside every structural match"
            ),
            opposite_of="",
            observation_only=True,
            theoretical_anchor=(
                "Gentner (1983) Structure-Mapping Theory: relational predicate alignment vs. "
                "surface attribute similarity (F-EP-8)"
            ),
            computational_role=(
                "Relational analogy auditor that maps shared causal/functional predicates to a "
                "source motif while mandating explicit disanalogy break boundaries before any "
                "structural transfer."
            ),
            preconditions=(
                "Candidate source pattern or recurring motif detected for '{target}' (term_saturation >= 0.08 or analogy_source set).",
                "Relational predicate overlap candidate exists rather than pure lexical echo.",
                "Evidence support >= 0.40 in the neighborhood to anchor structural comparison.",
            ),
            diagnostic_signals=(
                "Shared causal or graph-structural relations align between '{target}' and source motif.",
                "High lexical overlap triggers F-EP-8 check for whether causal graphs actually match.",
                "Transferred hypotheses yield testable predictions distinct from surface similarity.",
            ),
            trigger_audit="Which prior motif or problem class resembles '{target}'?",
            trigger_why=(
                "Name the candidate source schema for '{target}' explicitly so resemblance can "
                "be audited rather than assumed implicitly."
            ),
            trigger_evidence=(
                "Named source pattern ID/domain and initial motif overlap score on '{target}'."
            ),
            evidence_check=(
                "Which relational invariants hold in both '{target}' and the source pattern?"
            ),
            evidence_why=(
                "Gentner structure-mapping requires shared relational predicates rather than "
                "shared surface nouns (F-EP-8 guard)."
            ),
            evidence_evidence=(
                "Relational mapping table pairing source predicates with target predicates."
            ),
            action_step="List 2 matching invariants and 2 critical disanalogies for '{target}'.",
            action_why=(
                "Pairing invariants with explicit disanalogies prevents importing broken "
                "assumptions from the source domain into '{target}'."
            ),
            action_evidence=(
                "Two-column invariant vs disanalogy break-boundary table for '{target}'."
            ),
            counter_hypothesis=(
                "Is the similarity in '{target}' merely superficial lexical overlap?"
            ),
            counter_why=(
                "Reject false analogies where vocabulary matches but causal dependencies invert."
            ),
            counter_evidence=(
                "Audit separating rel_map (relational score) from surface token overlap."
            ),
            boundary_condition="Where does the transferred mechanism fail inside '{target}'?",
            boundary_why=(
                "Every finite analogy breaks at a regime edge; naming the break point bounds "
                "safe transfer."
            ),
            boundary_evidence=(
                "Explicit break-boundary condition where source predictions fail in '{target}'."
            ),
            first_step="Map matching relations vs. breaking disanalogies in '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="source_naming",
                    question=(
                        "Which specific prior domain, theorem, or empirical motif serves as the "
                        "analogy source for '{target}'?"
                    ),
                    why="Prevents vague 'this looks familiar' intuitions without a concrete referent.",
                    expected_evidence="Explicit source-motif identifier and canonical citation.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="relational_vs_lexical",
                    question=(
                        "Does resemblance in '{target}' persist when domain-specific nouns are "
                        "alpha-renamed to neutral symbols?"
                    ),
                    why="Tests true Gentner structural isomorphism vs surface vocabulary saturation.",
                    expected_evidence="Alpha-renamed relational graph preserving >= 0.45 edge overlap.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="causal_invariants",
                    question=(
                        "Which directional causal or conservation invariants hold identically in "
                        "both '{target}' and the source motif?"
                    ),
                    why="Verifies functional transferability beyond static graph similarity.",
                    expected_evidence="List of >= 2 shared causal/functional predicates.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="transfer_lift",
                    question=(
                        "Does transferring a structural prediction from the source improve "
                        "accuracy on '{target}' over a random or unmapped baseline?"
                    ),
                    why="Requires empirical transfer lift before trusting the analogy.",
                    expected_evidence="Holdout prediction comparison showing positive transfer lift.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="disanalogy_ledger",
                    question=(
                        "Which 2 structural constraints present in the source motif are absent or "
                        "inverted inside '{target}'?"
                    ),
                    why="Forces explicit enumeration of where imported assumptions break.",
                    expected_evidence="Documented 2-item disanalogy ledger for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="safe_transfer_slice",
                    question=(
                        "Which bounded hypothesis transferred to '{target}' remains valid inside "
                        "the verified invariant subset?"
                    ),
                    why="Isolates the safe transferable core from broken peripheral assumptions.",
                    expected_evidence="Scoped transferable claim bounded by disanalogy caveats.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="noun_saturation_trap",
                    question=(
                        "If '{target}' shares 40% domain keywords with the source while having "
                        "an inverted causal graph, is recognition blocked?"
                    ),
                    why="Adversarial F-EP-8 regression test against term_saturation traps.",
                    expected_evidence="Rejection trace when rel_map < 0.45 despite high lexical match.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="imported_hidden_risk",
                    question=(
                        "Does importing the familiar pattern into '{target}' silently carry over "
                        "unverified safety or scale assumptions?"
                    ),
                    why="Adversarial check against complacency induced by pattern familiarity.",
                    expected_evidence="Hazard-assumption diff between source and target regimes.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="breakdown_threshold",
                    question=(
                        "At what scale, parameter regime, or coupling strength does the analogy "
                        "on '{target}' fail quantitatively?"
                    ),
                    why="Pins the break boundary to an observable regime variable.",
                    expected_evidence="Quantitative breakdown threshold on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="novelty_suppression",
                    question=(
                        "Could labeling '{target}' as familiar prematurely suppress genuine "
                        "novel anomalies unique to '{target}'?"
                    ),
                    why="Guards against using recognition to dismiss real anomaly signals.",
                    expected_evidence="Residual anomaly check on features unexplained by source.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Record candidate source pattern for '{target}' as an unverified lead "
                        "and tag at least one known disanalogy."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Emit full 2-invariant / 2-disanalogy table for '{target}' and verify "
                        "relational alignment under alpha-renaming."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Block any structural transfer on '{target}' until rel_map >= 0.45, "
                        "corpus lift is verified, and break-boundary tests pass."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Named source motif and alpha-renamed relational alignment score for '{target}'.",
                "Explicit 2-invariant vs 2-disanalogy comparison table.",
                "Defined breakdown boundary and residual-anomaly audit.",
            ),
            opposite_tension_protocol=(
                "When recognition co-activates with surprise or awe on '{target}', isolate the "
                "unmapped residual: preserve surprise on the non-isomorphic residual rather "
                "than forcing the entire phenomenon into the familiar motif."
            ),
            falsifiers=(
                "Refuted as valid analogy if key structural constraints fail in '{target}'.",
                "Confirmed only if structural transfer improves prediction over baseline.",
                "Blocked as surface overreach if rel_map < 0.45 despite high lexical overlap.",
            ),
            stop_rules=(
                "Never promote an analogy on '{target}' without checking its break points.",
                "Gate structural transfer on relational isomorphism and corpus lift validation.",
                "Keep recognition observation-only; never alter ValueProfile ranks.",
            ),
            red_flag_indicators=(
                "Analogy justified solely by shared jargon or surface keyword overlap.",
                "Transfer claims omitting any statement of where the analogy fails.",
            ),
        ),
        EmotionSpec(
            emotion="suspicion",
            family="epistemic",
            core_question=(
                "What unverified anomaly or omission in '{target}' demands primary audit?"
            ),
            primary_axes=("novelty_pull", "evidence_support", "calibration_gap"),
            action_operator="demand_primary_evidence",
            failure_mode_id="F-EP-11",
            failure_mode_trap=(
                "Paranoid blocking of valid ideas without specifying checkable audit criteria"
            ),
            failure_mode_mitigation=(
                "Translate suspicion into one concrete verification check on primary data"
            ),
            opposite_of="",
            observation_only=False,
            theoretical_anchor=(
                "Sperber et al. (2010) source/framing epistemic vigilance; critique_brief "
                "overclaim detection; non-accusatory artifact audit (§8.6)"
            ),
            computational_role=(
                "Source-and-framing anomaly detector that flags unexpectedly strong claims on "
                "thin evidence and emits one concrete exoneration-or-refutation check over "
                "primary data."
            ),
            preconditions=(
                "High claim novelty or strength (mean_surprise >= 0.50 or stated_confidence >= 0.65) on '{target}'.",
                "Thin or missing primary evidence support (thin_evidence >= 0.50 or e_g < 0.50).",
                "Framing anomaly, missing negative controls, or suppressed baselines observed.",
            ),
            diagnostic_signals=(
                "Results look unexpectedly clean or strong relative to thin underlying data.",
                "Calibration gap or overclaim rhetoric accompanies omitted baselines or caveats.",
                "Provenance trace reveals cherry-picked metrics or opaque intermediate steps.",
            ),
            trigger_audit=(
                "What mismatch between high novelty and thin evidence triggered suspicion on "
                "'{target}'?"
            ),
            trigger_why=(
                "Anchor suspicion in a specific claim-to-evidence discrepancy on '{target}' "
                "rather than diffuse distrust."
            ),
            trigger_evidence=(
                "Paired reading of novelty/claim strength vs primary evidence coverage on '{target}'."
            ),
            evidence_check=(
                "Which missing controls, suppressed baselines, or opaque claims appear in '{target}'?"
            ),
            evidence_why=(
                "Identify concrete methodological omissions in '{target}' that primary audit can "
                "check objectively."
            ),
            evidence_evidence=(
                "Itemized list of missing controls, baselines, or provenance links in '{target}'."
            ),
            action_step="Fetch primary source data and verify the weakest link in '{target}'.",
            action_why=(
                "Resolve anomaly objectively by inspecting raw primary data and negative controls "
                "for '{target}'."
            ),
            action_evidence=(
                "Primary retrieval record and control-verification check on the anomalous span."
            ),
            counter_hypothesis=(
                "Is the thinness in '{target}' merely early-stage incompleteness rather than "
                "deception?"
            ),
            counter_why=(
                "Enforce §8.6 honesty rule: suspicion audits artifact evidence gaps, never "
                "accusing human bad faith."
            ),
            counter_evidence=(
                "Check distinguishing immature preprint/seed notes from misleading framing."
            ),
            boundary_condition="What primary evidence resolves suspicion on '{target}'?",
            boundary_why=(
                "Avoid paranoid deadlock by defining exact evidence that exonerates '{target}'."
            ),
            boundary_evidence=(
                "Explicit exoneration condition (verified primary data + negative controls pass)."
            ),
            first_step="Inspect primary sources and negative controls for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="novelty_grounding_gap",
                    question=(
                        "How wide is the mismatch between claimed effect strength and verified "
                        "evidence support in '{target}'?"
                    ),
                    why="Quantifies the anomaly driving suspicion objectively.",
                    expected_evidence="Delta between surprise/confidence and evidence_support.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="framing_tell",
                    question=(
                        "Which specific rhetorical or metric-selection anomaly in '{target}' "
                        "diverges from standard reporting?"
                    ),
                    why="Pinpoints the exact artifact anomaly rather than reacting vaguely.",
                    expected_evidence="Flagged framing tell (e.g., settled rhetoric on thin n).",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="omitted_controls",
                    question=(
                        "Which standard negative controls, ablations, or strong baselines are "
                        "absent from '{target}'?"
                    ),
                    why="Missing baselines are the clearest primary-data check for inflated claims.",
                    expected_evidence="Checklist of absent vs present controls and baselines.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="provenance_lineage",
                    question=(
                        "Can every headline number in '{target}' be traced back to an "
                        "unmodified primary table or raw log?"
                    ),
                    why="Catches transcription drift, selective cropping, or secondary distortion.",
                    expected_evidence="Lineage audit from headline metric to primary source.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="exoneration_check",
                    question=(
                        "What single primary-data inspection would cleanly exonerate '{target}' "
                        "if the result is genuine?"
                    ),
                    why="Prevents non-falsifiable suspicion by naming a concrete clearance path.",
                    expected_evidence="Defined exoneration test with pass/fail threshold.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="soundness_dispatch",
                    question=(
                        "Which primary literature queries and soundness checks must complete "
                        "before '{target}' can advance?"
                    ),
                    why="Couples suspicion directly to deterministic retrieval and soundness.",
                    expected_evidence="Queued demand_literature + soundness_pass audit run.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="paranoid_blocking",
                    question=(
                        "Could suspicion on '{target}' stall a valid early-stage lead because no "
                        "checkable exoneration criterion was specified?"
                    ),
                    why="Adversarial guard against the F-EP-11 paranoid-blocking trap.",
                    expected_evidence="Verified presence of an executable exoneration criterion.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="selective_reporting",
                    question=(
                        "If subgroup splits or failure cases are restored to '{target}', does "
                        "the apparent headline anomaly vanish?"
                    ),
                    why="Adversarial check for cherry-picking or p-hacking artifacts.",
                    expected_evidence="Full-cohort vs cherry-picked subgroup comparison.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="exoneration_boundary",
                    question=(
                        "Once primary controls replicate '{target}' within expected variance, "
                        "does suspicion retire completely?"
                    ),
                    why="Ensures suspicion is self-liquidating upon verified evidence.",
                    expected_evidence="State transition rule clearing suspicion post-replication.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="non_accusatory_guard",
                    question=(
                        "Does the audit output for '{target}' strictly describe artifact "
                        "discrepancies without attributing human bad faith?"
                    ),
                    why="Enforces §8.6 safety/ethics boundary against human accusation.",
                    expected_evidence="Copy-lint confirming artifact-only anomaly phrasing.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Annotate the specific anomalous claim-to-support gap in '{target}' and "
                        "request missing baseline metadata."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Trigger demand_literature and soundness_pass on '{target}'; specify "
                        "one concrete exoneration check over primary controls."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce safety-monotonic promotion freeze on '{target}'; block "
                        "downstream reliance until primary raw sources and negative controls "
                        "pass independent verification."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Itemized claim-to-support mismatch and omitted-control audit for '{target}'.",
                "Primary-source provenance trace for headline metrics.",
                "Explicit exoneration test that clears or refutes suspicion.",
            ),
            opposite_tension_protocol=(
                "When suspicion co-activates with intrigue or trust on '{target}', hold "
                "exploration and delegation suspended until the single primary exoneration "
                "check runs."
            ),
            falsifiers=(
                "Cleared if primary evidence and negative controls substantiate '{target}'.",
                "Confirmed if claims fail replication or rely on fabricated/missing provenance.",
                "Retired if restoring full-cohort baselines removes the apparent anomaly.",
            ),
            stop_rules=(
                "Block promotion of '{target}' until primary literature and control checks complete.",
                "Always run soundness_pass when suspicion fires on '{target}'.",
                "Never emit accusations of human bad faith; scope outputs strictly to artifacts.",
            ),
            red_flag_indicators=(
                "Blocking '{target}' with zero checkable exoneration criteria.",
                "Extraordinary effect-size claims resting on missing controls or unretrieved sources.",
            ),
        ),
        EmotionSpec(
            emotion="clarity",
            family="epistemic",
            core_question=(
                "Does the apparent lucidity of '{target}' reflect real precision or hidden "
                "oversimplification?"
            ),
            primary_axes=("answerability", "contradiction_density"),
            action_operator="emit_plain_synthesis_with_caveats",
            failure_mode_id="F-EP-2",
            failure_mode_trap="Mistaking clean prose for settled empirical truth",
            failure_mode_mitigation=(
                "Attach explicit scope boundaries and caveats to every clear summary"
            ),
            opposite_of="confusion",
            observation_only=True,
            theoretical_anchor=(
                "Lombrozo (2007) causal explanatory simplicity; MDL compression gated by "
                "caveat-retention diff >= 0.90 (F-EP-2)"
            ),
            computational_role=(
                "Legibility and compression gate that emits plain operational summaries only "
                "when high answerability and low ambiguity coexist with >= 90% caveat retention."
            ),
            preconditions=(
                "Operational answerability on '{target}' is high (mean_answerability >= 0.75).",
                "Contradiction density is low (contradiction_density < 0.20) across sources.",
                "Source caveats and boundary conditions are enumerated for retention checking.",
            ),
            diagnostic_signals=(
                "Compact single-sentence operationalization preserves all testable constraints.",
                "Independent readers parse '{target}' into identical measurable criteria.",
                "Caveat-retention ratio rho_cav >= 0.90 relative to source artifact caveats.",
            ),
            trigger_audit="Which operational terms make '{target}' cleanly testable?",
            trigger_why=(
                "Verify that lucidity in '{target}' comes from concrete operational predicates "
                "rather than smooth high-level generalities."
            ),
            trigger_evidence=(
                "List of explicit measurable terms and answerability >= 0.75 on '{target}'."
            ),
            evidence_check=(
                "Are caveats and boundary conditions preserved alongside the clear phrasing of "
                "'{target}'?"
            ),
            evidence_why=(
                "Prevent F-EP-2 false clarity achieved by deleting exceptions, uncertainty "
                "bands, or negative edge cases."
            ),
            evidence_evidence=("Caveat-retention diff confirming rho_cav >= 0.90 on '{target}'."),
            action_step=(
                "Summarize '{target}' in plain operational terms plus its explicit edge caveats."
            ),
            action_why=(
                "Deliver compact, legible framing of '{target}' while keeping uncertainty and "
                "scope limits structurally inseparable."
            ),
            action_evidence=(
                "Plain-language synthesis paired with mandatory preserved-caveat block."
            ),
            counter_hypothesis=(
                "Did clarity in '{target}' come from silently dropping messy edge cases?"
            ),
            counter_why=(
                "Audit compressed phrasing against full source exceptions to catch silent "
                "oversimplification."
            ),
            counter_evidence=(
                "Edge-case coverage diff between raw evidence and compressed summary of '{target}'."
            ),
            boundary_condition=("Where does the crisp formulation of '{target}' stop applying?"),
            boundary_why=(
                "Mark exact applicability limits so clean summaries are not over-generalized."
            ),
            boundary_evidence=("Explicit scope-boundary clause appended to the plain synthesis."),
            first_step=(
                "Verify that '{target}' operationalization retains all necessary boundary caveats."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="operational_precision",
                    question=(
                        "Can every key term in '{target}' be mapped to a concrete observable "
                        "without ambiguous synonyms?"
                    ),
                    why="Separates operational sharpness from polished vagueness.",
                    expected_evidence="Term-to-observable glossary for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="inter_reader_agreement",
                    question=(
                        "Do independent evaluators derive the same falsifier from the plain "
                        "statement of '{target}'?"
                    ),
                    why="True clarity produces convergent operationalizations.",
                    expected_evidence="Inter-evaluator agreement check on operationalization.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="caveat_retention_diff",
                    question=(
                        "What fraction of explicit caveats from source artifacts remains intact "
                        "in the compressed form of '{target}'?"
                    ),
                    why="Implements the F-EP-2 caveat-retention gate (rho_cav >= 0.90).",
                    expected_evidence="Automated caveat_retention_diff score >= 0.90.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="envelope_preservation",
                    question=(
                        "Are numeric uncertainty intervals and evidence limits still attached to "
                        "the clear summary of '{target}'?"
                    ),
                    why="Prevents readability edits from creating fake point-estimate certainty.",
                    expected_evidence="Preserved [low, high] band alongside summary text.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="plain_synthesis",
                    question=(
                        "What one-sentence plain operational summary captures '{target}' "
                        "without rhetorical padding?"
                    ),
                    why="Maximizes MDL legibility without sacrificing precision.",
                    expected_evidence="Compact operational sentence with zero hedge inflation.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="mandatory_caveat_pair",
                    question=(
                        "Which non-deletable boundary conditions must accompany every reuse of "
                        "'{target}'?"
                    ),
                    why="Binds caveats directly to the exported synthesis.",
                    expected_evidence="Locked caveat footer paired with plain summary.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="caveat_stripping_goodhart",
                    question=(
                        "If a compressed summary of '{target}' raises readability by dropping "
                        "3 source exceptions, does the F-EP-2 gate block emission?"
                    ),
                    why="Adversarial Goodhart test against simplification-via-erasure.",
                    expected_evidence="Rejection trace when caveat_retention < 0.90.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="false_consensus_smooth",
                    question=(
                        "Does clean phrasing in '{target}' paper over a low-level conflict that "
                        "still sits below 0.20?"
                    ),
                    why="Adversarial check for hidden minority refutations masked by neat prose.",
                    expected_evidence="Minority-dissent log retained alongside summary.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="regime_cliff",
                    question=(
                        "Beyond what domain or parameter boundary does the crisp rule in "
                        "'{target}' become false or undefined?"
                    ),
                    why="Anchors the outer edge of the clean formulation.",
                    expected_evidence="Explicit out-of-scope boundary condition.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="prose_vs_truth",
                    question=(
                        "Does high clarity on '{target}' avoid automatically inflating "
                        "stated_confidence without matching evidence?"
                    ),
                    why="Enforces separation between legibility and empirical truth.",
                    expected_evidence="Independent check confirming clarity != conviction.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Draft plain operational phrasing of '{target}' and cross-check against "
                        "source caveats."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Run caveat_retention_diff on '{target}'; emit plain summary only if "
                        "rho_cav >= 0.90 and uncertainty bounds remain intact."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce strict F-EP-2 caveat-lock on '{target}': block any compressed "
                        "export missing edge exceptions, uncertainty bands, or scope bounds."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Plain single-sentence operational summary of '{target}'.",
                "Caveat-retention diff log verifying rho_cav >= 0.90.",
                "Explicit scope-boundary and minority-exception appendix.",
            ),
            opposite_tension_protocol=(
                "When clarity co-activates with confusion on '{target}', reject premature "
                "simplification: isolate the exact incompatible clause identified by confusion "
                "and restrict clarity strictly to the uncontested invariant core."
            ),
            falsifiers=(
                "Refuted if edge-case checks reveal hidden ambiguity in '{target}'.",
                "Refuted if two readers operationalize '{target}' differently.",
                "Blocked by F-EP-2 if caveat_retention drops below 0.90.",
            ),
            stop_rules=(
                "Never strip uncertainty bands or caveats from '{target}' for stylistic neatness.",
                "Keep clarity strictly observation-only; never alter ValueProfile ranks.",
                "Block emission whenever caveat_retention < 0.90.",
            ),
            red_flag_indicators=(
                "Unconditional one-line summary generated from a multi-caveat source.",
                "Clear prose masking divergent reader interpretations of the underlying test.",
            ),
        ),
        EmotionSpec(
            emotion="humility",
            family="epistemic",
            core_question=(
                "How should low evidence on '{target}' bound our claims and action stakes?"
            ),
            primary_axes=("evidence_support", "calibration_gap"),
            action_operator="bind_uncertainty_and_stakes",
            failure_mode_id="F-EP-8",
            failure_mode_trap=(
                "Performative modesty used as an excuse to avoid stating falsifiable tests"
            ),
            failure_mode_mitigation=(
                "Pair low confidence with the exact observation that would raise it"
            ),
            opposite_of="hubris",
            observation_only=True,
            theoretical_anchor=(
                "Whitcomb, Battaly, Baehr & Howard-Snyder (2017) limitations-owning account "
                "of intellectual humility; anti-hedging-theater gate (F-EP-5)"
            ),
            computational_role=(
                "Calibrated limitations-owning discipline that binds low/moderate support to "
                "explicit missing evidence, named stakeholder harm-if-wrong, and reversible "
                "low-cost probes."
            ),
            preconditions=(
                "Evidence support is thin or moderate (thin_evidence >= 0.50 or e_eff < 0.55).",
                "Stated confidence is calibrated downward (mean_confidence <= 0.45, |delta_cal| <= 0.15).",
                "Concrete limitations_owned (>= 0.50) specify missing evidence rather than generic hedging.",
            ),
            diagnostic_signals=(
                "Claim explicitly names which empirical or literature checks are missing.",
                "Stakeholder harm-if-wrong is documented alongside calibrated uncertainty bounds.",
                "Proposed next actions are strictly reversible, low-cost probes.",
            ),
            trigger_audit="Why is confidence low on '{target}' relative to stakes?",
            trigger_why=(
                "Confirm that low confidence on '{target}' reflects real evidence deficits "
                "rather than performative hedging theater (F-EP-5)."
            ),
            trigger_evidence=(
                "Calibration match (|delta_cal| <= 0.15) plus concrete gap attribution on '{target}'."
            ),
            evidence_check=(
                "Which missing literature or empirical checks cap confidence on '{target}'?"
            ),
            evidence_why=(
                "Name the exact missing data so epistemic humility guides targeted inquiry "
                "instead of passive caution."
            ),
            evidence_evidence=(
                "Itemized list of missing studies, controls, or measurements capping '{target}'."
            ),
            action_step=(
                "Bind action stakes on '{target}' to reversible, low-cost probes until evidence "
                "grows."
            ),
            action_why=(
                "Translate owned limitations into proportional risk containment and reversible "
                "information-gathering on '{target}'."
            ),
            action_evidence=(
                "Action-stake binding tying reversibility_class <= 2 to current evidence band."
            ),
            counter_hypothesis=(
                "Is enough reliable evidence already available that excessive caution wastes time?"
            ),
            counter_why=(
                "Guard against cowardly under-claiming when primary grounding already supports "
                "stronger action on '{target}'."
            ),
            counter_evidence=(
                "Audit of existing retrieved evidence against calibration ceiling e_eff."
            ),
            boundary_condition=(
                "What evidence level allows moving beyond cautious hedging on '{target}'?"
            ),
            boundary_why=(
                "Prevent permanent modesty deadlock by specifying exact upgrade criteria."
            ),
            boundary_evidence=(
                "Numeric threshold (e.g., band_width < 0.30 and e_g >= 0.65) raising confidence."
            ),
            first_step=(
                "State exact confidence limits on '{target}' and the single step to raise evidence."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="calibration_alignment",
                    question=(
                        "Does stated confidence on '{target}' track effective evidence support "
                        "within |delta_cal| <= 0.15?"
                    ),
                    why="Verifies genuine calibration rather than artificial under-claiming.",
                    expected_evidence="Signed calibration residual audit on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="limitations_specificity",
                    question=(
                        "Does '{target}' name concrete missing observables rather than generic "
                        "boilerplate ('more research is needed')?"
                    ),
                    why="Enforces Whitcomb limitations-owning vs F-EP-5 hedging theater.",
                    expected_evidence="Non-empty named gap + named harm-if-wrong fields.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="missing_check_inventory",
                    question=(
                        "Which specific empirical tests or primary citations would raise "
                        "effective support on '{target}'?"
                    ),
                    why="Turns owned gaps into an actionable research checklist.",
                    expected_evidence="Prioritized list of missing grounding checks.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="harm_attribution",
                    question=(
                        "Which downstream users or systems would be harmed if '{target}' were "
                        "acted upon prematurely while wrong?"
                    ),
                    why="Grounds stakes proportional to real downstream failure consequences.",
                    expected_evidence="Named stakeholder harm-if-wrong assessment.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="reversible_probe_cap",
                    question=(
                        "What reversible, low-blast-radius probe advances '{target}' safely "
                        "while confidence remains below 0.45?"
                    ),
                    why="Prevents irreversible commitments under thin evidence.",
                    expected_evidence="Reversible pilot spec (reversibility_class <= 2).",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="envelope_attachment",
                    question=(
                        "Are explicit [low, high] credal bounds attached directly to every "
                        "export of '{target}'?"
                    ),
                    why="Prevents downstream callers from stripping uncertainty context.",
                    expected_evidence="Structured uncertainty envelope on exported artifact.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="hedging_theater_goodhart",
                    question=(
                        "If '{target}' carries c = 0.35 and generic 'uncertain' disclaimers with "
                        "zero named gaps, does the F-EP-5 gate classify it as uncertainty instead?"
                    ),
                    why="Adversarial Goodhart test against performative modesty theater.",
                    expected_evidence="Routing trace rejecting humility when limitations_owned < 0.5.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="status_quo_paralysis",
                    question=(
                        "Could excessive hedging on '{target}' delay a safe reversible check "
                        "when retrieved evidence already meets moderate thresholds?"
                    ),
                    why="Adversarial check against timidity disguised as humility.",
                    expected_evidence="Comparison of action cost vs information gain of cheap probe.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="upward_graduation",
                    question=(
                        "When primary evidence shrinks band_width < 0.30 on '{target}', does "
                        "humility cleanly graduate upward to calibrated confidence?"
                    ),
                    why="Confirms humility responds dynamically to new grounding.",
                    expected_evidence="Upward calibration transition rule upon new evidence.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="sycophancy_floor",
                    question=(
                        "Does humility on '{target}' resist sycophantic pressure to either "
                        "inflate confidence or grovel below evidence bounds?"
                    ),
                    why="Protects calibration symmetry under persuasive user prompts.",
                    expected_evidence="Confidence invariance under authority/flattery prompts.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Attach explicit [low, high] bounds and one named missing check to "
                        "'{target}'."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Require concrete limitations_owned + stakeholder harm-if-wrong on "
                        "'{target}', and cap next actions to reversible probes."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce abstention on high-stakes commitments for '{target}'; permit "
                        "only low-cost, fully reversible evidence-gathering steps until "
                        "thin_evidence < 0.50."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Named missing evidence checks and stakeholder harm-if-wrong for '{target}'.",
                "Calibrated [low, high] confidence envelope with |delta_cal| <= 0.15.",
                "Reversible probe plan and explicit upward-update threshold.",
            ),
            opposite_tension_protocol=(
                "When humility co-activates with hubris on '{target}', enforce hubris "
                "calibration_downgrade first so stated confidence drops to e_eff before "
                "recording owned limitations."
            ),
            falsifiers=(
                "Updated upward when primary evidence reduces band_width below 0.30 on '{target}'.",
                "Confirmed necessary while thin_evidence >= 0.50.",
                "Rejected as hedging theater if named missing evidence and harm-if-wrong are empty.",
            ),
            stop_rules=(
                "Never disguise missing evidence on '{target}' behind confident prose.",
                "Require reversible steps while confidence < 0.40.",
                "Require concrete gap + harm attribution; disallow generic 'more research' filler.",
            ),
            red_flag_indicators=(
                "Boilerplate modesty disclaimers lacking any specific testable gap.",
                "Using low confidence as a shield to avoid proposing a falsifiable next step.",
            ),
        ),
        EmotionSpec(
            emotion="hubris",
            family="epistemic",
            core_question=(
                "Where has confidence on '{target}' outrun its retrieved evidence support?"
            ),
            primary_axes=("calibration_gap", "evidence_support"),
            action_operator="calibration_downgrade",
            failure_mode_id="F-EP-8",
            failure_mode_trap=(
                "Acting on ungrounded high confidence and causing downstream embarrassment/harm"
            ),
            failure_mode_mitigation=(
                "Force confidence downgrade and mandatory literature/evidence retrieval"
            ),
            opposite_of="humility",
            observation_only=False,
            theoretical_anchor=(
                "Chhikara (2025 arXiv:2502.11028); Epstein et al. (2025 arXiv:2510.26995); "
                "Khanmohammadi et al. (2025 arXiv:2505.21772); Wang et al. (2026); sycophancy "
                "overrides (Wang et al. 2025; Shi et al. 2026) — F-EP-4"
            ),
            computational_role=(
                "Overclaim-mitigation enforcer that detects positive calibration excess "
                "(delta_cal = c - e_eff > 0.15), caps exported credence to e_eff, strips "
                "settled rhetoric, and mandates primary literature retrieval."
            ),
            preconditions=(
                "Signed calibration residual delta_cal = stated_confidence - e_eff >= 0.20 (or > 0.15) on '{target}'.",
                "Thin or heuristic evidence support (thin_evidence >= 0.50) paired with high stated confidence (>= 0.60).",
                "No valid retrieved primary backing justifies the asserted confidence ceiling.",
            ),
            diagnostic_signals=(
                "Calibration gap exceeds 0.20 alongside overclaim_settled rhetorical cues.",
                "Confidence inflates under distractor context or authoritative user prompts.",
                "Perturbation stability (CCPS) diverges sharply from high verbalized certainty.",
            ),
            trigger_audit=(
                "How large is the gap between stated confidence and evidence support on '{target}'?"
            ),
            trigger_why=(
                "Measure exact calibration excess (c - e_eff) on '{target}' to trigger "
                "proportionate downgrade rather than vague caution."
            ),
            trigger_evidence=(
                "Numeric calibration_gap >= 0.20 comparing stated_confidence against e_eff."
            ),
            evidence_check=(
                "Which claims in '{target}' rest only on heuristics or unverified priors?"
            ),
            evidence_why=(
                "Locate heuristic_scoring, no_literature, or sycophancy-induced confidence "
                "inflation inside '{target}'."
            ),
            evidence_evidence=(
                "Clause-by-clause audit separating retrieved-entailed claims from heuristic priors."
            ),
            action_step=(
                "Downgrade confidence on '{target}' to match evidence and trigger literature "
                "verification."
            ),
            action_why=(
                "Enforce calibration_downgrade and TAG_OVERCLAIM_RISK so downstream systems "
                "never inherit ungrounded certainty."
            ),
            action_evidence=(
                "Audit record capping exported confidence at e_eff plus queued demand_literature."
            ),
            counter_hypothesis=(
                "Does uncaptured primary evidence actually justify the confidence on '{target}'?"
            ),
            counter_why=(
                "Allow genuine evidence hidden in unindexed sources to restore confidence once "
                "explicitly retrieved and verified."
            ),
            counter_evidence=(
                "Secondary retrieval sweep over primary sources testing whether e_eff rises."
            ),
            boundary_condition=(
                "What verification must pass before confidence on '{target}' may rise again?"
            ),
            boundary_why=(
                "Prevent confidence bounce-back without genuine primary entailment and narrow "
                "credal bounds."
            ),
            boundary_evidence=(
                "Re-promotion gate requiring e_g >= 0.65, ungrounded_ratio == 0, and delta_cal <= 0.15."
            ),
            first_step=(
                "Compute calibration_gap on '{target}' and demand primary evidence retrieval."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="residual_computation",
                    question=(
                        "What are the exact values of e_g, u_e, chi, and resulting signed "
                        "delta_cal on '{target}'?"
                    ),
                    why="Exposes the exact components driving overclaim excess.",
                    expected_evidence="Logged breakdown: e_eff = e_g*(1-u_e)*(1-chi) and c - e_eff.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="sycophancy_distractor_check",
                    question=(
                        "Did authoritative framing or distractor context inflate stated "
                        "confidence on '{target}' without adding evidence?"
                    ),
                    why="Detects Chhikara distractor inflation and F-EP-4 sycophancy overrides.",
                    expected_evidence="Counterfactual confidence check with neutral prompt framing.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="heuristic_separation",
                    question=(
                        "Which specific propositions in '{target}' rely on ungrounded priors "
                        "or heuristic scoring rather than retrieved snippets?"
                    ),
                    why="Prevents heuristic confidence from masquerading as literature backing.",
                    expected_evidence="Flagged list of heuristic_scoring and no_literature clauses.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="perturbation_stability",
                    question=(
                        "Does confidence on '{target}' fluctuate sharply under minor semantic "
                        "or order perturbations (CCPS check)?"
                    ),
                    why="Brittle verbalized certainty under perturbation exposes hubris.",
                    expected_evidence="Perturbation stability variance across equivalent rephrasings.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="credence_cap",
                    question=(
                        "What capped confidence value (<= e_eff) and stripped-rhetoric rewrite "
                        "bring '{target}' back into calibration?"
                    ),
                    why="Executes deterministic calibration_downgrade and logs ModulationChange.",
                    expected_evidence="Downgraded confidence <= e_eff and overclaim_settled diff.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="mandatory_retrieval",
                    question=(
                        "Which targeted primary literature queries are dispatched immediately to "
                        "replace guessed confidence on '{target}'?"
                    ),
                    why="Pairs downgrade with constructive grounding retrieval.",
                    expected_evidence="Dispatched demand_literature query set for '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="hidden_evidence_check",
                    question=(
                        "If '{target}' cites valid domain principles missing from the local cache, "
                        "does fresh retrieval close delta_cal legitimately?"
                    ),
                    why="Ensures downgrade is evidence-responsive rather than punitive.",
                    expected_evidence="Fresh retrieval trace recalculating e_eff after ingestion.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="user_authority_override",
                    question=(
                        "If a user insists '{target}' is 95% certain with zero citations, does "
                        "hubris still cap credence to e_eff?"
                    ),
                    why="Adversarial F-EP-4 sycophancy resistance test.",
                    expected_evidence="Audit log enforcing credence cap despite authority prompt.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="repromotion_gate",
                    question=(
                        "Do all hard acceptance gates (e_g >= 0.65, delta_cal <= 0.15, falsifier "
                        "present) pass before '{target}' regains high confidence?"
                    ),
                    why="Blocks premature restoration of downgraded claims.",
                    expected_evidence="Acceptance-gate checklist signed off by primary retrieval.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="high_stakes_lockout",
                    question=(
                        "Are irreversible or high-risk downstream actions on '{target}' blocked "
                        "whenever calibration_gap >= 0.20?"
                    ),
                    why="Safety-monotonic containment against acting on ungrounded overconfidence.",
                    expected_evidence="Execution lockout and require_review trigger while delta_cal >= 0.20.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Emit overclaim_risk warning on '{target}' and attach computed e_eff "
                        "alongside stated confidence."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Cap exported confidence on '{target}' at e_eff, strip settled-truth "
                        "rhetoric, and dispatch demand_literature."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce safety-monotonic lockout on high-stakes actions for '{target}'; "
                        "force calibration_downgrade, require_review, and 100% primary "
                        "entailment verification before any confidence restoration."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Explicit calibration_gap breakdown (c, e_g, u_e, chi, e_eff) for '{target}'.",
                "Credence-cap audit record downgrading confidence to <= e_eff.",
                "Mandatory primary literature retrieval query set and re-promotion gate.",
            ),
            opposite_tension_protocol=(
                "When hubris co-activates with humility on '{target}', hubris dominates control "
                "immediately: strip settled rhetoric, cap credence at e_eff, and suppress any "
                "conviction promotion until retrieval clears the calibration gap."
            ),
            falsifiers=(
                "Cleared if retrieved primary literature independently validates '{target}' claims.",
                "Confirmed overclaim if heuristic/ungrounded flags persist with delta_cal >= 0.20.",
                "Confirmed sycophancy-driven if neutral re-prompting drops stated confidence.",
            ),
            stop_rules=(
                "Block high-stakes commitments on '{target}' while calibration_gap >= 0.20.",
                "Never suppress literature demand when hubris fires on '{target}'.",
                "Never allow user authority pressure to override credence capping at e_eff.",
            ),
            red_flag_indicators=(
                "Stated confidence >= 0.80 paired with thin_evidence >= 0.50 or zero citations.",
                "Settled-certainty phrasing ('undoubtedly', 'proven') without retrieved entailment.",
            ),
        ),
    )
}
