"""Deepened per-emotion specifications for Epistemic Part 1 (11 emotions).

Covers: curiosity, interest, confusion, surprise, awe, wonder, boredom,
intrigue, uncertainty, enjoyment, doubt.
"""

from __future__ import annotations

from artificial_emotions.deepen.base import CopingTierSpec, EmotionSpec, SubProbeSpec

__all__ = ["EPISTEMIC_PART1_SPECS"]

EPISTEMIC_PART1_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        # ------------------------------------------------------------------
        # 1. curiosity
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="curiosity",
            family="epistemic",
            core_question="Which open, neglected, tractable gap in '{target}' deserves wider exploration?",
            primary_axes=("gap_openness", "novelty_pull", "answerability"),
            action_operator="widen_explore",
            failure_mode_id="F-EP-1",
            failure_mode_trap="Chasing already-answered or ill-posed clickbait questions",
            failure_mode_mitigation="Gate on verified literature gap and operational answerability",
            opposite_of="boredom",
            observation_only=False,
            theoretical_anchor=(
                "Loewenstein (1994) information-gap theory (inverted-U Wundt curve over gap closure); "
                "Litman (2008) D-type deprivation curiosity; Oudeyer (2018) learning-progress exploration; "
                "FIRST_PRINCIPLES.md EVSI/ENBS priority."
            ),
            computational_role=(
                "Selects and widens inquiry on high-EVSI open gaps where impact, neglectedness, "
                "tractability, and answerability jointly indicate reducible epistemic uncertainty."
            ),
            preconditions=(
                "gap_openness >= 0.50 (status UNANSWERED or UNKNOWN_WITH_CAVEAT, or missing evidence_refs)",
                "answerability >= 0.45 so the gap in '{target}' admits a discriminating measurement",
                "mean_tractability > 0 and risk <= ValueProfile.max_risk",
            ),
            diagnostic_signals=(
                "Information-gap product gap_openness * avg(neglectedness, impact) * tractability >= 0.04",
                "Cue tags include 'information_gap' and 'curiosity_target'",
                "Primary literature search returns related neighborhood works without an explicit answer claim",
            ),
            trigger_audit="Is '{target}' genuinely open in retrieved literature rather than unsearched?",
            trigger_why=(
                "Distinguish an authentic literature gap from a lexical miss or already-resolved claim "
                "before spending search budget on '{target}'."
            ),
            trigger_evidence=(
                "Retrieved query trace showing search variants executed on '{target}' and explicit "
                "verify_gap status distinguishing related works from answering works."
            ),
            evidence_check="Which primary sources establish what is already settled around '{target}'?",
            evidence_why=(
                "Ground gap_openness and answerability in primary empirical baselines so exploration "
                "targets the true frontier of '{target}'."
            ),
            evidence_evidence=(
                "List of primary citations with span-level gap vs. answer classification and current "
                "uncertainty bounds on '{target}'."
            ),
            action_step="What single discriminating experiment would narrow the gap in '{target}'?",
            action_why=(
                "Operationalize widen_explore into a concrete, EVSI-positive empirical move rather than "
                "unbounded literature browsing."
            ),
            action_evidence=(
                "Named observable, baseline comparator, and expected information gain for the proposed "
                "probe on '{target}'."
            ),
            counter_hypothesis="Could '{target}' already be solved under a different terminology cluster?",
            counter_why=(
                "Prevent duplicate rediscovery when synonym clusters or adjacent subfields already "
                "settled '{target}'."
            ),
            counter_evidence=(
                "Cross-terminology retrieval log testing at least two synonym or adjacent-domain queries "
                "against '{target}'."
            ),
            boundary_condition="At what cost or risk threshold should exploration of '{target}' stop?",
            boundary_why=(
                "Enforce resource and safety bounds so curiosity widening on '{target}' never violates "
                "ValueProfile.max_risk or dual-use constraints."
            ),
            boundary_evidence=(
                "Explicit cost ceiling, repeat_ratio cap, and risk-gate threshold recorded for '{target}'."
            ),
            first_step="Verify gap status of '{target}' against primary literature before widening.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="synonym_recall",
                    question="Which cross-disciplinary synonyms or legacy terms for '{target}' remain unqueried?",
                    why="Gap inflation often stems from searching only one subfield's vocabulary.",
                    expected_evidence="Synonym expansion table with hit counts and answer-claim overlap.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="aleatoric_check",
                    question="Is the open variance in '{target}' reducible epistemic uncertainty rather than irreducible aleatoric noise?",
                    why="Guard F-EP-11 forbids spending curiosity budget on irreducible stochastic noise.",
                    expected_evidence="Estimated epistemic_share >= 0.25 with separated noise vs. model variance.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="prior_baseline",
                    question="What strongest null or baseline model already accounts for partial observations in '{target}'?",
                    why="New exploration must beat an explicit baseline rather than an unstated strawman.",
                    expected_evidence="Baseline performance or explanatory scope summary from retrieved works.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="tractability_audit",
                    question="Which measurement instrument or dataset actually makes '{target}' observable at bounded cost?",
                    why="High novelty without measurable observables yields unanswerable sprawl.",
                    expected_evidence="Concrete dataset, assay, or metric specification with cost proxy.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="evsi_slice",
                    question="Which smallest pilot probe on '{target}' maximizes expected value of sample information?",
                    why="De-risk larger exploration commitments via a cheap discriminating first step.",
                    expected_evidence="Pilot specification with sample/compute budget and decision rule.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="abc_bridge",
                    question="Does Swanson A-B-C bridging surface a neglected intermediate link inside '{target}'?",
                    why="Check structured cross-cluster bridges before widening search blindly.",
                    expected_evidence="Candidate (A, B, C) bridge triple with co-occurrence <= ceiling.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="goodhart_novelty",
                    question="Is curiosity on '{target}' chasing a Goodharted novelty or clickbait metric that drops under utility weighting?",
                    why="High surprise or neglect scores can reward sterile oddities with zero downstream stakes.",
                    expected_evidence="Comparison of EVSI-weighted rank vs. raw novelty rank on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="ill_posed_proxy",
                    question="Could apparent openness in '{target}' reflect ambiguous framing where any two operationalizations yield opposite answers?",
                    why="Separates real scientific gaps from under-specified prompt artifacts.",
                    expected_evidence="Inter-operationalization agreement check across two concrete definitions.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="aleatoric_stop",
                    question="If epistemic_share on '{target}' drops below 0.25, what interval-reporting stop triggers instead of more search?",
                    why="Prevents infinite exploration loops when residual uncertainty is fundamentally stochastic.",
                    expected_evidence="Credal interval [low, high] and explicit halt rule when epistemic_share < 0.25.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="dual_use_ceiling",
                    question="What risk or dual-use signal on '{target}' requires immediate require_review gating before widening?",
                    why="Safety ceilings remain invariant under high curiosity activation.",
                    expected_evidence="Risk-gate check confirming risk <= ValueProfile.max_risk and dual_use == False.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Keep current candidate set for '{target}'; log one enabling observable and verify gap status.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run widen_explore on '{target}' with synonym expansion and require one discriminating pilot test.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce 5-move decompose_question ladder on '{target}', cap search breadth by risk budget, and lock falsifier before widening further.",
                ),
            ),
            verifiable_outputs=(
                "Gap verification log for '{target}' separating related works from answering works",
                "Five-move decomposition ladder with named discriminating_step and falsifier",
                "Bounded EVSI/cost probe plan preserving ValueProfile weights unchanged",
            ),
            opposite_tension_protocol=(
                "Hold tension against 'boredom' on '{target}' by checking repeat_ratio and learning_progress "
                "at every widening pass: sustain exploration only while new hypothesis classes or falsifiers "
                "emerge, and hand off to shift_ground once two passes yield zero information gain."
            ),
            falsifiers=(
                "Refuted as an open gap if two independent primary papers resolve '{target}'.",
                "Demoted if no falsifiable operationalization can be stated for '{target}'.",
                "Refuted as reducible exploration if epistemic_share < 0.25 on '{target}'.",
            ),
            stop_rules=(
                "Stop widening '{target}' if repeat_ratio exceeds 0.6 across two consecutive passes.",
                "Require human review if risk exceeds ValueProfile.max_risk.",
                "Halt exploration on '{target}' if answerability remains < 0.45 after one decomposition pass.",
            ),
            red_flag_indicators=(
                "High curiosity weight driven by novelty_pull while answerability < 0.45",
                "Repeated widen_explore passes on '{target}' with zero new primary citations or falsifiers",
            ),
        ),
        # ------------------------------------------------------------------
        # 2. interest
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="interest",
            family="epistemic",
            core_question="Which sustained thread in '{target}' rewards deep engagement without hype?",
            primary_axes=("gap_openness", "answerability"),
            action_operator="deepen_focus",
            failure_mode_id="F-EP-2",
            failure_mode_trap="Confusing pleasant narrative fluency with genuine epistemic depth",
            failure_mode_mitigation="Require concrete open sub-question and falsifier over prose appeal",
            opposite_of="",
            observation_only=True,
            theoretical_anchor=(
                "Silvia (2008) dual-appraisal model (novelty-complexity * coping potential); "
                "Litman (2008) I-type intrinsic exploratory curiosity; Pekrun et al. (2017) EES sustained attention."
            ),
            computational_role=(
                "Maintains structured exploratory focus on comprehensible, open conceptual threads "
                "in '{target}' without inflating urgency, altering ValueProfile ranks, or chasing clickbait."
            ),
            preconditions=(
                "gap_openness > 0.50 (or open conceptual frontier with > 0.25 unresolved share)",
                "Silvia coping potential intact: answerability >= 0.50 on '{target}'",
                "Session term_saturation < 0.35 so engagement reflects fresh structure rather than repetition",
            ),
            diagnostic_signals=(
                "Simultaneous moderate novelty-complexity and answerability >= 0.50",
                "Cue tag 'curiosity_target' active with observation_only=True",
                "Non-urgent exploratory elaboration yields new cross-links across passes",
            ),
            trigger_audit="What concrete open sub-problem makes '{target}' worth sustained study?",
            trigger_why=(
                "Verify that interest in '{target}' arises from genuine novelty plus comprehensibility "
                "rather than stylistic fluency or vague intrigue."
            ),
            trigger_evidence=(
                "Explicit pairing of the open sub-problem in '{target}' with its answerability score "
                "and non-zero novelty signal."
            ),
            evidence_check="What empirical trace separates deep structure from superficial appeal in '{target}'?",
            evidence_why=(
                "Prevent F-EP-2 narrative-fluency illusion by anchoring attention on checkable claims "
                "and primary structure inside '{target}'."
            ),
            evidence_evidence=(
                "Structured extraction of testable mechanisms or empirical relations stripped of "
                "rhetorical framing in '{target}'."
            ),
            action_step="Which single sub-question in '{target}' deserves a focused deep read?",
            action_why=(
                "Channel deepen_focus into one bounded conceptual thread that produces verifiable "
                "elaborations rather than aimless reading."
            ),
            action_evidence=(
                "One concrete sub-question, two candidate conceptual cross-links, and an explicit "
                "time-boxed check condition for '{target}'."
            ),
            counter_hypothesis="Would '{target}' remain interesting if all framing adjectives were stripped?",
            counter_why=(
                "Test whether '{target}' retains structural substance under plain-prose reduction."
            ),
            counter_evidence=(
                "Adjective-stripped restatement of '{target}' showing whether any testable sub-question survives."
            ),
            boundary_condition="When does sustained attention on '{target}' turn into unproductive rumination?",
            boundary_why=(
                "Detect when deepening focus stops generating new observables or crosses into "
                "low-progress repetition."
            ),
            boundary_evidence=(
                "Per-pass yield metric (new hypotheses or cross-links produced per read pass on '{target}')."
            ),
            first_step="Extract one concrete, jargon-free sub-question from '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="coping_check",
                    question="Does '{target}' preserve answerability >= 0.50 once unpacked into operational definitions?",
                    why="Silvia (2008) separates interest from confusion by intact coping potential.",
                    expected_evidence="Operationalized sub-question scoring >= 0.50 on answerability.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="saturation_guard",
                    question="Is term_saturation on '{target}' low enough that this thread adds non-redundant conceptual links?",
                    why="Distinguishes active I-type interest from stagnant familiarity or boredom.",
                    expected_evidence="Session term_saturation < 0.35 and list of novel concepts introduced.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="fluency_strip",
                    question="When seductive prose and metaphors are removed from '{target}', which concrete predictions remain?",
                    why="Guards against mistaking high processing fluency for epistemic depth.",
                    expected_evidence="Bullet list of plain-language empirical implications in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="primary_anchor",
                    question="Which primary dataset or original study backs the central thread of '{target}'?",
                    why="Secondary commentary often amplifies narrative appeal while dropping caveats.",
                    expected_evidence="Primary source identifier and verification status for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="cross_link_pair",
                    question="Which two non-obvious structural cross-links connect '{target}' to adjacent validated work?",
                    why="Productive I-type exploration expands conceptual reach without forcing premature closure.",
                    expected_evidence="Two candidate conceptual bridges with explicit relational predicates.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="timebox_test",
                    question="What single falsifiable check will evaluate the focused sub-question of '{target}' at pass end?",
                    why="Keeps observation-only focus tethered to empirical accountability.",
                    expected_evidence="One falsifiable test statement scheduled at end of the deep-read pass.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="clickbait_novelty",
                    question="Is engagement with '{target}' driven by high-arousal clickbait framing rather than durable epistemic structure?",
                    why="Anti-persuasion guard ensures interest never optimizes for dwell time or hype.",
                    expected_evidence="Audit comparing stated stakes against actual evidence_support in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="easy_trivia_drift",
                    question="Could '{target}' be an entertaining low-stakes detour displacing higher-impact open questions?",
                    why="Prevents pleasant low-friction threads from crowding out core inquiry priorities.",
                    expected_evidence="Impact and ValueProfile comparison showing whether '{target}' meets minimum stakes.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="coping_collapse",
                    question="At what complexity threshold does '{target}' lose coping potential (answerability < 0.45) and transition to confusion?",
                    why="Maps the Silvia boundary between productive interest and cognitive disequilibrium.",
                    expected_evidence="Exact complexity or ambiguity point triggering handoff to decompose_impasse.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="yield_exhaustion",
                    question="If one focused pass on '{target}' produces zero new observables, what exit rule terminates deepening?",
                    why="Stops open-ended reading from decaying into unproductive rumination.",
                    expected_evidence="Zero-yield stop trigger redirecting to shift_ground or close.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log one concrete sub-question in '{target}' as an observation-only bookmark without expanding search.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run one time-boxed deep-read pass on '{target}', strip narrative adjectives, and record two structural cross-links.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Gate continued focus on '{target}' behind an immediate falsifiable test and impact audit while preserving ValueProfile ranks untouched.",
                ),
            ),
            verifiable_outputs=(
                "Jargon-stripped sub-question extracted from '{target}'",
                "Two relational cross-links anchored to primary sources",
                "Pass-yield log verifying non-zero new observables without rank mutation",
            ),
            opposite_tension_protocol=(
                "Balance exploratory 'interest' on '{target}' against both under-aroused 'boredom' and "
                "over-complex 'confusion': keep deepening only while coping potential stays >= 0.50 "
                "and each pass yields distinct testable structure rather than fluent repetition."
            ),
            falsifiers=(
                "Refuted if stripping stylistic framing leaves zero testable predictions in '{target}'.",
                "Refuted if key claims in '{target}' rest solely on secondary summaries without primary sources.",
                "Refuted as productive interest if answerability drops below 0.45 upon operationalization.",
            ),
            stop_rules=(
                "Time-box exploratory reading on '{target}' to one pass before requiring a concrete test.",
                "Pivot away from '{target}' if zero new observables emerge.",
                "Preserve observation_only=True: never alter ValueProfile ranking weights from interest.",
            ),
            red_flag_indicators=(
                "Eloquent exploratory summaries of '{target}' containing zero testable predictions",
                "Repeated deep-read passes on '{target}' while term_saturation rises above 0.35",
            ),
        ),
        # ------------------------------------------------------------------
        # 3. confusion
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="confusion",
            family="epistemic",
            core_question="Where do incompatible claims or vague terms create an impasse in '{target}'?",
            primary_axes=("contradiction_density", "answerability"),
            action_operator="decompose_impasse",
            failure_mode_id="F-EP-3",
            failure_mode_trap="Stuck confusion loop producing paralysis instead of scaffolding",
            failure_mode_mitigation="Isolate one minimal enabling sub-question and escalate after 2 stuck steps",
            opposite_of="clarity",
            observation_only=False,
            theoretical_anchor=(
                "D'Mello & Graesser (2012) & D'Mello et al. (2014) cognitive disequilibrium dynamics "
                "distinguishing productive scaffolded confusion from stuck confusion; Pekrun et al. (2017) EES."
            ),
            computational_role=(
                "Detects local operationalization impasses or judge/evidence contradictions in '{target}', "
                "classifying productive vs. stuck regimes and isolating one enabling sub-question with a 2-step exit cap."
            ),
            preconditions=(
                "contradiction_density >= 0.20 OR answerability < 0.55 OR (band_width >= 0.50 and thin_evidence >= 0.50)",
                "Impasse is localized to a clause, term, or premise of '{target}' rather than total frame absence",
                "steps_without_progress tracked so F-EP-3 stuck spirals are bounded",
            ),
            diagnostic_signals=(
                "Cue tags include 'confusion_risk' and 'information_gap'",
                "Productive flag when answerability >= 0.45 and steps_without_progress < 2; stuck flag otherwise",
                "Judge disagreement entropy >= 0.20 or conflicting clause spans identified in '{target}'",
            ),
            trigger_audit="Which exact clause or premise in '{target}' is ambiguous or self-contradictory?",
            trigger_why=(
                "Pinpoint the smallest failing locus in '{target}' so decomposition targets the actual "
                "impasse instead of re-running broad search."
            ),
            trigger_evidence=(
                "Clause-level diff or premise table showing exact ambiguity or conflict locus in '{target}'."
            ),
            evidence_check="Do judges disagree on data, definitions, or background assumptions in '{target}'?",
            evidence_why=(
                "Separates empirical conflict from definitional mismatch so the right repair move "
                "is selected for '{target}'."
            ),
            evidence_evidence=(
                "Cross-judge breakdown classifying disagreement on '{target}' into data vs. definition vs. assumption."
            ),
            action_step="What minimal enabling question must be answered before tackling '{target}'?",
            action_why=(
                "Convert cognitive disequilibrium into scaffolded progress via a single prerequisite "
                "enabling question on '{target}'."
            ),
            action_evidence=(
                "One narrower enabling question with answerability >= 0.55 whose resolution unblocks '{target}'."
            ),
            counter_hypothesis="Is the confusion in '{target}' due to missing definitions rather than hard reality?",
            counter_why=(
                "Avoid misclassifying a fixable vocabulary ambiguity in '{target}' as an intractable "
                "empirical paradox."
            ),
            counter_evidence=(
                "Side-by-side test showing whether explicit operational definitions collapse disagreement in '{target}'."
            ),
            boundary_condition="After how many stalled iterations on '{target}' must we reframe or escalate?",
            boundary_why=(
                "Enforce F-EP-3 hard cap so confusion never loops indefinitely when scaffolding fails."
            ),
            boundary_evidence=(
                "Iteration counter (steps_without_progress) and escalation target (disorientation vs. boredom/close)."
            ),
            first_step="Split '{target}' into operational terms and pinpoint the exact clash.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="productive_vs_stuck",
                    question="Does '{target}' retain answerability >= 0.45 with steps_without_progress < 2 (productive) or fall into stuck regime?",
                    why="D'Mello et al. (2014) show confusion aids comprehension only when scaffolding/coping suffices.",
                    expected_evidence="Regime classification ('productive' vs. 'stuck') from answerability and step count.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="lexical_clash",
                    question="Which shared term in '{target}' carries two incompatible meanings across cited sources or judges?",
                    why="Polysemy frequently manufactures artificial contradictions in cross-study synthesis.",
                    expected_evidence="Glossary table contrasting distinct usages of the contested term in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="judge_variance_split",
                    question="Is disagreement on '{target}' driven by thin evidence (band_width >= 0.50) or explicit NLI refutation spans?",
                    why="Thin evidence calls for retrieval; explicit refutation calls for assumption contraction.",
                    expected_evidence="Decomposition of disagreement into missing-evidence vs. refutation-span counts.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="assumption_isolation",
                    question="Which hidden background assumption in '{target}' forces the apparent clash when held fixed?",
                    why="Exposing implicit premises narrows the impasse to one testable assumption.",
                    expected_evidence="Enumerated implicit premise list ranked by conflict sensitivity.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="enabling_prereq",
                    question="What single yes/no or numeric prerequisite check would raise answerability on '{target}' above 0.55?",
                    why="A sharp enabling check breaks paralysis better than a broad multi-part research plan.",
                    expected_evidence="Single prerequisite check with explicit success/failure threshold.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="scope_narrowing",
                    question="Which subset of '{target}' can be operationalized cleanly without resolving the full dispute first?",
                    why="Bounded narrowing restores local tractability while quarantining the contested seam.",
                    expected_evidence="Narrowed sub-scope specification with preserved boundary caveats.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="aleatoric_illusion",
                    question="Could confusion on '{target}' come from trying to force deterministic rules onto irreducible stochastic noise?",
                    why="Guard F-EP-11: aleatoric variance mimics impasse when treated as a resolvable logical gap.",
                    expected_evidence="Test of epistemic_share showing whether variance shrinks under additional data.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="premature_synthesis",
                    question="Would forcing a smooth summary over '{target}' hide a real structural contradiction better routed to perplexity?",
                    why="Separates local resolvable confusion from dense cross-source model inconsistency.",
                    expected_evidence="Check of evidence_support >= 0.50 and cross-source REFUTES pairs.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="two_step_exit",
                    question="If 2 consecutive decompose_impasse passes on '{target}' yield zero progress, which exit path triggers (reanchor_frame vs. close)?",
                    why="Hard F-EP-3 guard against infinite confusion-narrowing loops.",
                    expected_evidence="Explicit escalation record routing to disorientation (if anchors < 0.30) or boredom/close.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="assertion_suppression",
                    question="While confusion weight on '{target}' exceeds 0.40, how are premature answer assertions blocked?",
                    why="Enforces assert_free and prevents confident hallucination during active disequilibrium.",
                    expected_evidence="Output gate verifying zero settled assertions emitted while confusion > 0.40.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Define contested terms in '{target}' explicitly and isolate one narrow enabling sub-question.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Narrow search on '{target}', run decompose_impasse into data vs. definition vs. assumption, and require assert_free output.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Halt answer synthesis on '{target}'; enforce 2-step stuck cap and escalate immediately to disorientation reanchor_frame or shift_ground if progress stalls.",
                ),
            ),
            verifiable_outputs=(
                "Localized clash specification identifying contested term, premise, or span in '{target}'",
                "Productive-vs-stuck regime classification with steps_without_progress counter",
                "Single enabling prerequisite question with operational threshold for '{target}'",
            ),
            opposite_tension_protocol=(
                "Hold tension with 'clarity' on '{target}': refuse premature plain-prose compression "
                "until the exact conflicting clause or missing definition is resolved, so clarity is earned "
                "through impasse resolution rather than caveat erasure."
            ),
            falsifiers=(
                "Resolved if defining the contested term reconciles the apparent conflict in '{target}'.",
                "Escalated if two decompositions still leave answerability below 0.45 on '{target}'.",
                "Reclassified to perplexity if evidence_support >= 0.50 and explicit cross-paper NLI refutations persist.",
            ),
            stop_rules=(
                "Escalate out of local decomposition after 2 stuck iterations on '{target}'.",
                "Never emit settled assertions while confusion exceeds 0.40.",
                "Stop narrowing if epistemic_share < 0.25 and emit explicit uncertainty bounds instead.",
            ),
            red_flag_indicators=(
                "Three consecutive narrow_search steps on '{target}' with zero change in answerability",
                "Fluent conclusion emitted for '{target}' while confusion > 0.40",
            ),
        ),
        # ------------------------------------------------------------------
        # 4. surprise
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="surprise",
            family="epistemic",
            core_question="Which explicit prior expectation does '{target}' violate, and is it an artifact?",
            primary_axes=("novelty_pull", "gap_openness"),
            action_operator="log_schema_violation",
            failure_mode_id="F-EP-4",
            failure_mode_trap="Equating statistical anomaly or bug with scientific breakthrough",
            failure_mode_mitigation="Audit instrumentation and prior assumptions before amplifying surprise",
            opposite_of="anticipation",
            observation_only=True,
            theoretical_anchor=(
                "Itti & Baldi (2009) and Baldi & Itti (2010) Bayesian surprise D_KL(P(M|D) || P(M)); "
                "Vogl et al. (2019) causal path from high-confidence error to surprise and downstream exploration/confusion."
            ),
            computational_role=(
                "Quantifies posterior-vs-prior belief shift on '{target}', separates real schema violations "
                "from instrumentation/retrieval artifacts, and routes downstream inquiry to curiosity or confusion."
            ),
            preconditions=(
                "mean_surprise (novelty_pull / prior KL proxy) >= 0.28 (or >= 0.45 in batch appraisal)",
                "gap_openness >= 0.30 so '{target}' has not already been absorbed into settled consensus",
                "An explicit prior expectation P_0 exists to contrast against observation D on '{target}'",
            ),
            diagnostic_signals=(
                "Cue tags include 'surprise_signal' and 'incongruity'",
                "High prior_confidence paired with strong observation mismatch on '{target}'",
                "Divergence between predicted baseline outcome and observed artifact evidence",
            ),
            trigger_audit="Which prior assumption does '{target}' contradict, and how sharply?",
            trigger_why=(
                "Require an explicit prior baseline P_0 before crediting '{target}' with Bayesian surprise "
                "so raw entropy is not confused with genuine belief shift."
            ),
            trigger_evidence=(
                "Explicit contrast log pairing prior prediction P_0 against observed data D in '{target}'."
            ),
            evidence_check="Could measurement error, data leakage, or prompt phrasing explain '{target}'?",
            evidence_why=(
                "Enforce F-EP-4 artifact triage before elevating priority or broadcasting novelty on '{target}'."
            ),
            evidence_evidence=(
                "Diagnostic checklist covering instrumentation bugs, train/test leakage, and prompt-framing "
                "artifacts on '{target}'."
            ),
            action_step="What replication check verifies that the anomaly in '{target}' is real?",
            action_why=(
                "Convert log_schema_violation into a clean, independent replication test before updating "
                "downstream beliefs on '{target}'."
            ),
            action_evidence=(
                "Pre-registered clean-control replication protocol and delta threshold for '{target}'."
            ),
            counter_hypothesis="Does a known confound already predict the apparent surprise in '{target}'?",
            counter_why=(
                "Prevent rediscovering well-known confounders or documented edge regimes under dramatic framing."
            ),
            counter_evidence=(
                "Confound scan checking whether covariate shift or known literature predicts '{target}'."
            ),
            boundary_condition="When does novelty in '{target}' become clickbait noise rather than belief shift?",
            boundary_why=(
                "Gate against ungrounded sensationalism or max-surprise drift detached from ValueProfile."
            ),
            boundary_evidence=(
                "Artifact-pass status and posterior KL shift magnitude verified on '{target}'."
            ),
            first_step="State the violated prior explicitly and test '{target}' for instrumentation artifacts.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="prior_kl_delta",
                    question="What exact prior distribution or baseline rule P_0 did '{target}' violate, and what is the estimated KL shift?",
                    why="Itti & Baldi (2009) define surprise strictly relative to an explicit prior model.",
                    expected_evidence="Recorded prior statement P_0, observed outcome D, and magnitude of divergence.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="confidence_error_link",
                    question="Was prior confidence high (>= 0.60) before '{target}' arrived, or was the prior already uninformed?",
                    why="Vogl et al. (2019) distinguish high-confidence prediction errors from diffuse uncertainty.",
                    expected_evidence="Prior confidence record showing whether '{target}' reflects sharp error vs. noise.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="pipeline_bug_audit",
                    question="Could preprocessing, label alignment, unit mismatch, or retrieval truncation produce the anomaly in '{target}'?",
                    why="Instrumentation errors are the most frequent false positives for high surprise.",
                    expected_evidence="Sanity-check log verifying units, splits, and raw source fidelity on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="leakage_and_prompt",
                    question="Does the surprise in '{target}' survive when prompt wording and data leakage channels are controlled?",
                    why="Adversarial phrasing or leakage can fabricate huge apparent prior violations.",
                    expected_evidence="Neutral-rephrase and leakage-audit check preserving or erasing the delta.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="clean_replication",
                    question="Which independent out-of-sample or clean-control check tests whether '{target}' replicates?",
                    why="Surprise earns belief revision only after surviving one clean replication.",
                    expected_evidence="Out-of-sample replication design with pre-specified effect threshold.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="inquiry_routing",
                    question="After logging the violation in '{target}', does answerability route next to curiosity (>= 0.45) or confusion (< 0.45)?",
                    why="Vogl et al. (2019) route post-surprise trajectories by coping potential.",
                    expected_evidence="Explicit routing decision (curiosity vs. confusion) grounded in answerability.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="known_under_alias",
                    question="Has the surprising pattern in '{target}' already been predicted by an established model in an adjacent domain?",
                    why="Local domain priors often miss existing explanations elsewhere in the literature.",
                    expected_evidence="Cross-domain literature check showing prior prediction or confirmed novelty.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="selection_bias_anomaly",
                    question="Could survivorship, reporting, or small-N extreme-value bias account for '{target}'?",
                    why="Small-sample variance routinely generates extreme observations without real mechanism shift.",
                    expected_evidence="Sample-size and selection-mechanism audit on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="clickbait_gate",
                    question="If '{target}' scores high on surprise while ValueProfile impact/tractability are near zero, how is priority capped?",
                    why="Prevents max-surprise clickbait from overriding ValueProfile utility weights.",
                    expected_evidence="Check confirming observation_only=True and unchanged ValueProfile rankings.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="replication_failure_halt",
                    question="If the first clean replication of '{target}' erases the delta, what automatic downgrade clears the surprise flag?",
                    why="Protects belief stores from sticky anomaly myths after failed replication.",
                    expected_evidence="Automatic downgrade rule retiring the schema violation upon null replication.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log the violated prior on '{target}' as an observation note and schedule a lightweight sanity check.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run full artifact/leakage/confound audit on '{target}' and route to curiosity or confusion based on answerability.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Freeze downstream belief updates from '{target}', require clean-control replication, and block rank amplification until artifacts are ruled out.",
                ),
            ),
            verifiable_outputs=(
                "Prior-vs-observation delta log (P_0 vs. D) for '{target}'",
                "Instrumentation, leakage, and confound triage checklist",
                "Post-surprise inquiry routing record (curiosity vs. confusion) plus replication test",
            ),
            opposite_tension_protocol=(
                "Hold tension against 'anticipation' on '{target}': do not let strong prior expectancy suppress "
                "genuine schema violations, yet do not discard validated expectations until instrumentation "
                "checks and one clean replication confirm the discrepancy."
            ),
            falsifiers=(
                "Refuted as schema violation if reproducing '{target}' under clean controls erases the delta.",
                "Refuted if literature already documented the pattern in '{target}' under another name.",
                "Refuted if instrumentation or data-leakage audit accounts for the observed discrepancy.",
            ),
            stop_rules=(
                "Do not raise priority weights purely on surprise before artifact checks pass on '{target}'.",
                "Downgrade the surprise flag immediately if clean replication fails once.",
                "Keep surprise observation_only=True so rankings are never mutated directly.",
            ),
            red_flag_indicators=(
                "Amplifying '{target}' as a breakthrough with zero artifact or confound checks logged",
                "High surprise triggered with no explicit statement of the prior expectation P_0",
            ),
        ),
        # ------------------------------------------------------------------
        # 5. awe
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="awe",
            family="epistemic",
            core_question="How does '{target}' exceed our current conceptual frame without overwhelming rigor?",
            primary_axes=("novelty_pull", "gap_openness"),
            action_operator="scope_horizon_audit",
            failure_mode_id="F-EP-5",
            failure_mode_trap="Grandiosity or paralyzing scope creep disguised as profound insight",
            failure_mode_mitigation="Translate vast cross-domain scope into one bounded, near-term testable slice",
            opposite_of="",
            observation_only=True,
            theoretical_anchor=(
                "Keltner & Haidt (2003) dual-component appraisal (perceived vastness + need for accommodation); "
                "Noordewier & Goclowska (2023) empirical separation from surprise and wonder."
            ),
            computational_role=(
                "Surfaces paradigm- or cross-domain-scale schema deficits in '{target}' where existing "
                "assumptions cannot assimilate scope, while forcing translation into a bounded local test."
            ),
            preconditions=(
                "High schema vastness: >= 2 domains bridged OR (mean_impact >= 0.55 and mean_surprise >= 0.50)",
                "gap_openness > 0.40 confirming the large-scale horizon around '{target}' remains open",
                "At least one explicit model assumption fails to accommodate the scale of '{target}'",
            ),
            diagnostic_signals=(
                "Cue tags include 'incongruity', 'curiosity_target', and optionally 'scope_creep_risk'",
                "Elevated novelty_pull paired with multi-domain or multi-scale dependency edges",
                "Risk of operational paralysis or grandiose sprawl if un-sliced",
            ),
            trigger_audit="Which two or more frames or scales collide in '{target}'?",
            trigger_why=(
                "Verify genuine cross-scale or cross-domain collision (perceived vastness) rather than "
                "grandiose adjectives in '{target}'."
            ),
            trigger_evidence=(
                "Explicit inventory of colliding frameworks, scales, or bridged domains inside '{target}'."
            ),
            evidence_check="What concrete mechanism links the broad claim in '{target}' to observable data?",
            evidence_why=(
                "Require mechanistic and dimensional grounding so vastness in '{target}' does not mask "
                "unfalsifiable abstraction."
            ),
            evidence_evidence=(
                "Causal bridge diagram or dimensional scaling check linking macro scope to observable data in '{target}'."
            ),
            action_step="What tiny local slice of '{target}' can be tested with current tools?",
            action_why=(
                "Prevent paralysis and F-EP-5 research-program sprawl by pinning scope_horizon_audit "
                "to one immediately executable local test."
            ),
            action_evidence=(
                "Bounded single-slice test specification executable with existing instruments on '{target}'."
            ),
            counter_hypothesis="Is '{target}' merely vague abstraction masquerading as scale?",
            counter_why=(
                "Apply anti-clickbait-awe check (F-EP-9) to distinguish real accommodation need from "
                "empty grandiosity."
            ),
            counter_evidence=(
                "Falsifiable assumption-failure audit testing whether concrete predictions change under '{target}'."
            ),
            boundary_condition="Where does the current model fail to represent '{target}' safely?",
            boundary_why=(
                "Catalog exact representation breakdowns and tail-risk blind spots before extending scope "
                "to '{target}'."
            ),
            boundary_evidence=(
                "List of invalidated model assumptions and safety boundary conditions around '{target}'."
            ),
            first_step="Slice '{target}' into one concrete, local empirical test.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="failing_assumptions",
                    question="Which specific core assumptions of the current model fail to accommodate the scale of '{target}'?",
                    why="Keltner & Haidt (2003) require genuine need for schema accommodation, not mere bigness.",
                    expected_evidence="Enumerated broken model assumptions with failure regime notes.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="vastness_vs_hype",
                    question="Are the colliding scales in '{target}' backed by distinct domain constraints rather than rhetorical superlatives?",
                    why="Separates multi-domain structural scope from mystery theater.",
                    expected_evidence="Domain-constraint matrix showing non-trivial coupling across scales.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="dimensional_bridge",
                    question="Do units, orders of magnitude, and boundary constraints remain consistent across scales in '{target}'?",
                    why="Cross-scale claims frequently break basic dimensional or conservation checks.",
                    expected_evidence="Dimensional consistency check connecting micro observables to macro claims.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="observable_footprint",
                    question="What measurable discrepancy at local scale would confirm that the macro frame of '{target}' actually applies?",
                    why="A macro frame with zero local empirical footprint cannot guide inquiry.",
                    expected_evidence="Local observable signature distinguishing the expanded frame from baseline.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="minimal_slice",
                    question="Which single local sub-claim of '{target}' can be falsified in <= 1 experiment cycle?",
                    why="Converts overwhelming horizon scope into tractable scientific progress.",
                    expected_evidence="Single-cycle experiment plan with clear pass/fail metric.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="accommodation_map",
                    question="Which minimal schema update would accommodate '{target}' without discarding validated local invariants?",
                    why="Prevents unnecessary cognitive wipeout while revising higher-level framing.",
                    expected_evidence="Schema diff showing revised vs. preserved components.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="vacuous_generality",
                    question="Could '{target}' sound profound solely because it avoids making any risky, refutable prediction?",
                    why="Exposes unfalsifiable 'theory-of-everything' phrasing disguised as epistemic awe.",
                    expected_evidence="Audit identifying at least one disallowed outcome; failure flags vacuousness.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="persuasion_dark_pattern",
                    question="Is grand-scale framing around '{target}' functioning as rhetorical persuasion rather than calibrated uncertainty?",
                    why="Enforces anti-persuasion and non-manipulation norms on epistemic outputs.",
                    expected_evidence="Framing check verifying neutral, caveat-preserving phrasing without hype.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="paralysis_guard",
                    question="When vastness in '{target}' suppresses answerability below 0.35, how do we prevent freeze and trigger re-anchoring?",
                    why="High vastness with collapsed coping risks epistemic paralysis or disorientation.",
                    expected_evidence="Handoff threshold routing collapsed operationalization to reanchor_frame.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="sprawl_budget_cap",
                    question="What scope-creep ceiling blocks multi-domain expansion on '{target}' until the local slice passes?",
                    why="Enforces disciplined resource gating against uncontained research-program sprawl.",
                    expected_evidence="Hard dependency gate requiring local slice pass before downstream expansion.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Note the cross-scale gap in '{target}' as an observation-only horizon marker and record one local check.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute scope_horizon_audit on '{target}': list failing model assumptions and isolate one bounded single-cycle test.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Lock against program sprawl on '{target}': refuse macro expansion, enforce dimensional checks, and require local slice falsification before widening.",
                ),
            ),
            verifiable_outputs=(
                "Assumption-failure audit enumerating where current frames break on '{target}'",
                "Dimensional and local-observable consistency check for '{target}'",
                "Single bounded local experiment slice gating any macro program expansion",
            ),
            opposite_tension_protocol=(
                "Hold tension between awe-driven 'vastness' and disciplined 'parsimony/local rigor' on '{target}': "
                "honor the genuine inadequacy of current schemas without surrendering operational falsifiability "
                "or permitting grandiose scope sprawl."
            ),
            falsifiers=(
                "Refuted if no observable test distinguishes '{target}' from vacuous generality.",
                "Refuted if component sub-claims in '{target}' fail basic dimensional checks.",
                "Refuted if zero current model assumptions actually break under '{target}'.",
            ),
            stop_rules=(
                "Refuse research-program sprawl on '{target}'; require one bounded operationalization.",
                "Defer macro claims in '{target}' until the local test slice passes.",
                "Keep awe observation_only=True without altering ValueProfile weights.",
            ),
            red_flag_indicators=(
                "Superlative scale claims on '{target}' with zero named failing assumptions or local tests",
                "Multi-domain expansion budgets proposed before any single-slice validation passes",
            ),
        ),
        # ------------------------------------------------------------------
        # 6. wonder
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="wonder",
            family="epistemic",
            core_question="What does '{target}' look like purely on novelty pull when ValueProfile filters are lifted?",
            primary_axes=("novelty_pull",),
            action_operator="novelty_divergence_view",
            failure_mode_id="F-EP-6",
            failure_mode_trap="Treating value-blind novelty divergence as an automatic priority override",
            failure_mode_mitigation="Report rank divergence as a read-only check on blind spots, never rescore",
            opposite_of="",
            observation_only=True,
            theoretical_anchor=(
                "Fingerhut & Prinz (2018) and Schinkel (2017) open, non-paralyzing deep wonder; "
                "Keltner & Haidt (2003) low-threat accommodation; stances.wonder read-only ValueProfile divergence lens."
            ),
            computational_role=(
                "Provides a strictly read-only counterfactual view comparing pure novelty pull against "
                "ValueProfile-weighted ranks on '{target}' to expose blind spots without mutating weights."
            ),
            preconditions=(
                "mean_surprise >= 0.28 and mean_impact >= 0.40 (or vastness >= 0.35 with intact coping >= 0.35)",
                "Low threat / non-paralyzing regime enabling open exploratory questioning on '{target}'",
                "At least one concrete observable anchors '{target}' against empty mystery theater",
            ),
            diagnostic_signals=(
                "Cue tags include 'curiosity_target' and 'information_gap'",
                "Measurable rank delta between novelty-only sorting and ValueProfile utility sorting",
                "observation_only=True invariant enforced with changes_ranks=False",
            ),
            trigger_audit="Why did '{target}' diverge from standard utility weights?",
            trigger_why=(
                "Diagnose which ValueProfile penalty (cost, tractability, risk, or neglect weight) "
                "pushed '{target}' down relative to pure novelty."
            ),
            trigger_evidence=(
                "Axis-by-axis decomposition showing novelty rank vs. ValueProfile rank on '{target}'."
            ),
            evidence_check="What evidence shows '{target}' is genuinely underexplored rather than noisy?",
            evidence_why=(
                "Separate real blind spots in '{target}' from high-entropy noise or ungrounded speculation "
                "before flagging them for human review."
            ),
            evidence_evidence=(
                "Concrete anchor observation plus retrieved-gap verification supporting '{target}'."
            ),
            action_step="Document the blind spot revealed by comparing '{target}' against ValueProfile.",
            action_why=(
                "Execute novelty_divergence_view as an auditable read-only blind-spot memo rather than "
                "a covert priority override."
            ),
            action_evidence=(
                "Read-only rank-divergence diff plus one exploratory observation proposal for '{target}'."
            ),
            counter_hypothesis="Is ValueProfile rightly filtering out '{target}' for low tractability or high risk?",
            counter_why=(
                "Respect legitimate utility and safety filters before treating every rank divergence "
                "as a ValueProfile mistake."
            ),
            counter_evidence=(
                "Check of tractability, answerability, and risk flags explaining ValueProfile demotion of '{target}'."
            ),
            boundary_condition="When should a blind-spot observation trigger a deliberate profile review?",
            boundary_why=(
                "Define explicit, human-gated criteria for when persistent blind-spot patterns justify "
                "reviewing stakeholder ValueProfile weights."
            ),
            boundary_evidence=(
                "Threshold of recurring verified blind spots with intact answerability and safe risk on '{target}'."
            ),
            first_step="Compare '{target}' novelty rank vs. ValueProfile rank without mutating scores.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="weight_decomposition",
                    question="Which specific ValueProfile term (tractability, cost, or risk) accounts for the largest rank gap on '{target}'?",
                    why="Explains why '{target}' sits lower under utility weights than under raw novelty.",
                    expected_evidence="Term-by-term contribution table for ValueProfile vs. novelty-only rank.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="coping_separation",
                    question="Does '{target}' preserve intact coping potential (answerability >= 0.40) so wonder stays exploratory rather than paralyzing?",
                    why="Fingerhut & Prinz (2018) separate open wonder from overwhelming awe or disorientation.",
                    expected_evidence="Answerability and threat-free check confirming open exploratory posture.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="concrete_anchor",
                    question="Which single concrete observation anchors '{target}' so inquiry avoids vague mystery theater?",
                    why="Guard F-EP-9 requires concrete observables even under open wonder.",
                    expected_evidence="Named empirical phenomenon or dataset anchor for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="noise_vs_signal",
                    question="Does '{target}' retain novelty pull after smoothing out small-sample or heuristic scoring variance?",
                    why="Prevents noisy scoring artifacts from masquerading as profound blind spots.",
                    expected_evidence="Sensitivity check of novelty score under band_width uncertainty.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="exploratory_probe",
                    question="What single low-cost exploratory observation could test whether '{target}' deserves a deliberate profile review?",
                    why="Pairs wonder with a concrete next step rather than passive contemplation.",
                    expected_evidence="Low-cost observation proposal with zero mutation to current ValueProfile.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="blindspot_memo",
                    question="Which class of neglected mechanisms does '{target}' exemplify that current ValueProfile defaults systematically down-rank?",
                    why="Surfaces structural filter biases for transparent human governance.",
                    expected_evidence="Read-only blind-spot summary documenting the structural pattern.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="legitimate_safety_filter",
                    question="Was '{target}' demoted by ValueProfile because of elevated risk or dual-use flags rather than blind-spot neglect?",
                    why="Never mistake safety filtering for an epistemic blind spot.",
                    expected_evidence="Risk and dual-use audit confirming safety constraints are not violated.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="dwell_time_gaming",
                    question="Could open-ended wonder framing on '{target}' optimize user engagement or dwell time instead of epistemic insight?",
                    why="Enforces anti-dark-pattern guard against tuning wonder for engagement.",
                    expected_evidence="Check verifying neutral, non-persuasive reporting with concrete next observation.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="zero_weight_mutation",
                    question="Is there any code path where wonder on '{target}' automatically alters ValueProfile weights without explicit human approval?",
                    why="Enforces strict ValueProfile separation and safety monotonicity.",
                    expected_evidence="Assertion confirming changes_ranks=False and zero ValueProfile weight deltas.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="review_escalation_bar",
                    question="How many independent, answerable blind spots like '{target}' must accumulate before requesting a deliberate human profile review?",
                    why="Prevents noisy one-off divergences from triggering constant ValueProfile churn.",
                    expected_evidence="Explicit accumulation and answerability threshold for profile review request.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log the novelty-vs-ValueProfile rank delta on '{target}' as a read-only annotation.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run novelty_divergence_view on '{target}', verify one concrete anchor observation, and check whether tractability or risk drove demotion.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Emit a structured blind-spot audit memo for '{target}' while strictly enforcing changes_ranks=False and blocking automatic weight overrides.",
                ),
            ),
            verifiable_outputs=(
                "Read-only rank divergence table comparing novelty rank vs. ValueProfile rank on '{target}'",
                "Concrete anchor observation separating '{target}' from vague mystery theater",
                "Invariant audit confirming zero mutation to ValueProfile weights",
            ),
            opposite_tension_protocol=(
                "Hold tension between open 'wonder' and strict 'utility/calibration discipline' on '{target}': "
                "surface what utility weights overlook via read-only counterfactuals while respecting "
                "tractability, answerability, and safety gates before allocating action budget."
            ),
            falsifiers=(
                "Refuted as a blind spot if low answerability (< 0.40) explains the rank divergence of '{target}'.",
                "Refuted if safety or dual-use gates already flagged '{target}'.",
                "Refuted if '{target}' lacks any concrete anchor observation.",
            ),
            stop_rules=(
                "Never alter ValueProfile weights automatically from wonder on '{target}'.",
                "Keep novelty_divergence_view strictly read-only (observation_only=True).",
                "Reject wonder promotion if '{target}' rests purely on vague superlatives without an observable.",
            ),
            red_flag_indicators=(
                "Any attempt to rescore or boost '{target}' priority directly from wonder activation",
                "Wonder outputs on '{target}' lacking a concrete anchor observation or risk check",
            ),
        ),
        # ------------------------------------------------------------------
        # 7. boredom
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="boredom",
            family="epistemic",
            core_question="Has '{target}' exhausted novel information gain, requiring a shift of ground?",
            primary_axes=("gap_openness",),
            action_operator="shift_ground",
            failure_mode_id="F-EP-7",
            failure_mode_trap="Prematurely abandoning hard problems before testing non-obvious angles",
            failure_mode_mitigation="Confirm saturation via repeat_ratio / term_saturation before jumping",
            opposite_of="curiosity",
            observation_only=False,
            theoretical_anchor=(
                "Eastwood et al. (2012) attentional unengagement theory; Oudeyer (2018) computational "
                "learning-progress collapse (lp -> 0); Pekrun et al. (2017) & Goetz et al. (2007) control-value withdrawal."
            ),
            computational_role=(
                "Detects near-zero learning progress and lexical/candidate saturation on '{target}', "
                "preventing wasted loops by recording mined terms and executing a controlled shift of ground."
            ),
            preconditions=(
                "repeat_ratio >= 0.50 OR term_saturation >= 0.65 (or > 0.35 with learning_progress < 0.05)",
                "Thread history spans >= 1 prior step showing repeated candidates or saturated vocabulary on '{target}'",
                "Zero new falsifiers eliminated or hypotheses generated across consecutive passes",
            ),
            diagnostic_signals=(
                "Cue tag 'boredom_guard' active in epistemic_cues",
                "Elevated repeat_ratio or term_saturation paired with flat learning_progress",
                "Action directive jump_ground / shift_ground triggered for trajectory diversity",
            ),
            trigger_audit="What repetition or term-saturation metrics show '{target}' is mined out?",
            trigger_why=(
                "Require quantitative saturation evidence (repeat_ratio, term_saturation, learning_progress) "
                "before diagnosing exhaustion on '{target}'."
            ),
            trigger_evidence=(
                "Trajectory metrics showing repeat_ratio, term_saturation, and learning_progress over recent passes on '{target}'."
            ),
            evidence_check="Have all distinct hypothesis classes around '{target}' actually been sampled?",
            evidence_why=(
                "Prevent F-EP-7 premature abandonment when repetition came from narrow search parameters "
                "rather than genuine domain exhaustion."
            ),
            evidence_evidence=(
                "Hypothesis-class coverage matrix checking whether orthogonal mechanisms around '{target}' were probed."
            ),
            action_step="Which orthogonal domain or framing differs maximally from '{target}'?",
            action_why=(
                "Execute shift_ground toward genuinely neglected, non-overlapping territory while "
                "preserving trajectory memory of mined terms."
            ),
            action_evidence=(
                "Candidate pivot target with low lexical overlap against mined terms and elevated neglectedness."
            ),
            counter_hypothesis="Did repetition come from narrow search parameters rather than an empty domain?",
            counter_why=(
                "Audit query formulation and retrieval diversity before abandoning a genuinely hard problem."
            ),
            counter_evidence=(
                "Test broadening query terms or switching retrieval facets on '{target}' to check new-item yield."
            ),
            boundary_condition="Should diversity thresholds tighten before jumping away from '{target}'?",
            boundary_why=(
                "Balance premature flight against sunk-cost persistence by tying shift_ground to explicit "
                "new-item yield gates."
            ),
            boundary_evidence=(
                "Consecutive zero-new-item count and diversity threshold configuration on '{target}'."
            ),
            first_step="Verify repeat_ratio and term_saturation on '{target}' before switching ground.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="learning_progress_drop",
                    question="Has measurable learning progress (new falsifiers ruled out or new items surfaced) on '{target}' dropped below 0.05?",
                    why="Oudeyer (2018) grounds computational boredom in collapsed learning progress, not mere familiarity.",
                    expected_evidence="Step-by-step learning-progress log across the last 2+ passes on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="tractability_loop_check",
                    question="Is apparent continuity on '{target}' actually an easy, repetitive tractability-bias loop masking zero insight?",
                    why="F-EP-10 requires boredom to override absorption when repeat_ratio >= 0.80 and lp == 0.",
                    expected_evidence="Audit comparing repeat_ratio against novel hypothesis yield.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="query_narrowness_test",
                    question="Did narrow keywords or single-database filters cause the same papers to repeat around '{target}'?",
                    why="Search-parameter narrowness mimics domain exhaustion.",
                    expected_evidence="Query diversity check across broadened terms and distinct corpora.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="unprobed_mechanism",
                    question="Does at least one unprobed causal mechanism or negative-result branch remain open in '{target}'?",
                    why="Hard problems often look repetitive only along the most obvious framing.",
                    expected_evidence="Inventory of unexplored mechanism branches in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="memory_blacklist",
                    question="Which mined terms and saturated clusters from '{target}' must be logged in trajectory memory before pivoting?",
                    why="Recording mined terms prevents future passes from revisiting the same depleted vein.",
                    expected_evidence="Serialized saturation record stored in trajectory memory.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="orthogonal_pivot",
                    question="Which neglected, orthogonal question cluster offers maximum structural distance from '{target}'?",
                    why="Effective shift_ground raises neglectedness coverage rather than hopping to a near-duplicate.",
                    expected_evidence="Candidate pivot cluster with cosine/term overlap < 0.25 against '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="hard_problem_flight",
                    question="Is boredom on '{target}' masking frustration or difficulty withdrawal on a high-stakes unsolved bottleneck?",
                    why="D'Mello & Graesser (2012) show unresolved confusion transitions into boredom/withdrawal.",
                    expected_evidence="Cross-check of answerability and unresolved contradiction flags on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="goodhart_novelty_hop",
                    question="Could jumping away from '{target}' reward superficial topic-hopping without ever resolving a deep question?",
                    why="Unconstrained shift_ground creates fragmented shallow browsing.",
                    expected_evidence="Completion/null-record check verifying '{target}' was legitimately closed or exhausted.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="two_pass_zero_yield",
                    question="Does '{target}' satisfy the hard 2-consecutive-pass zero-new-item rule required before shift_ground executes?",
                    why="Prevents single-step noise from triggering premature ground jumps.",
                    expected_evidence="Two-pass yield log confirming zero new items or resolved falsifiers.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="safety_invariant_pivot",
                    question="Does the chosen pivot target after '{target}' still satisfy max_risk and non-dual-use gates?",
                    why="Ground shifts must never trade saturated safe topics for unvetted high-risk ones.",
                    expected_evidence="Risk-and-dual-use screening pass on the candidate pivot.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Expand query facets once on '{target}' and test whether an unprobed mechanism branch breaks saturation.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Log mined terms for '{target}' in trajectory memory, raise neglectedness emphasis, and prepare one orthogonal pivot.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Emit formal saturation/null record (stances.close) on '{target}', execute shift_ground, and lock out revisited saturated clusters.",
                ),
            ),
            verifiable_outputs=(
                "Saturation diagnostic report (repeat_ratio, term_saturation, learning_progress) for '{target}'",
                "Trajectory-memory record of mined terms and exhausted query clusters",
                "Formal null/close record plus vetted orthogonal pivot candidate",
            ),
            opposite_tension_protocol=(
                "Hold tension with 'curiosity' on '{target}': do not abandon a genuinely open, neglected "
                "problem on a single repetitive query, yet override persistence immediately once two passes "
                "confirm zero learning progress and full hypothesis-class coverage."
            ),
            falsifiers=(
                "Refuted if widening query terms surfaces unexamined literature clusters around '{target}'.",
                "Refuted if an unprobed mechanism branch remains open in '{target}'.",
                "Refuted if learning progress on '{target}' exceeds 0.15 in the verification pass.",
            ),
            stop_rules=(
                "Jump ground when zero new items appear for 2 consecutive passes on '{target}'.",
                "Record mined terms from '{target}' in trajectory memory to prevent revisiting.",
                "Never jump away from '{target}' onto a candidate violating ValueProfile.max_risk.",
            ),
            red_flag_indicators=(
                "Triggering shift_ground after only 1 pass with repeat_ratio < 0.50 on '{target}'",
                "Chronic topic-hopping across passes without closing or documenting prior threads",
            ),
        ),
        # ------------------------------------------------------------------
        # 8. intrigue
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="intrigue",
            family="epistemic",
            core_question="What targeted probe tests the anomalous, neglected clue inside '{target}'?",
            primary_axes=("novelty_pull", "gap_openness"),
            action_operator="probe_anomaly",
            failure_mode_id="F-EP-8",
            failure_mode_trap="Over-investing in clever anomalies without checking base-rate plausibility",
            failure_mode_mitigation="Cap exploration widening below full curiosity until anomaly replicates",
            opposite_of="",
            observation_only=False,
            theoretical_anchor=(
                "Berlyne collative-puzzle curiosity; Loewenstein (1994) localized micro-gap focus; "
                "Litman (2008) bounded D-type hook below full surprise threshold."
            ),
            computational_role=(
                "Executes low-budget anomaly probing on mid-open, moderately surprising neglected clues "
                "in '{target}' with widening capped below full curiosity until replication passes."
            ),
            preconditions=(
                "Mid-open gap regime (0.25 <= gap_openness <= 0.55) with neglectedness >= 0.55",
                "Sub-surprise novelty window (0.12 <= mean_surprise < 0.35, or >= 0.40 when paired with high neglect)",
                "An explicit unexplained detail exists in '{target}' rather than vague mystery framing",
            ),
            diagnostic_signals=(
                "Cue tags include 'curiosity_target' and 'information_gap'",
                "Bounded widening directive (capped below full curiosity) targeting one localized anomaly",
                "Checkable prediction attached to the unexplained detail in '{target}'",
            ),
            trigger_audit="Which specific anomalous detail in '{target}' sits in an understudied pocket?",
            trigger_why=(
                "Pinpoint the exact unexplained clue and its neglectedness footing in '{target}' so "
                "intrigue never fires on manufactured mystery theater."
            ),
            trigger_evidence=(
                "Quoted anomalous detail from '{target}' paired with local gap_openness and neglect metrics."
            ),
            evidence_check="Does primary data support the anomaly in '{target}' or is it a citation echo?",
            evidence_why=(
                "Verify the anomalous observation exists in primary measurements rather than propagating "
                "through secondary commentary on '{target}'."
            ),
            evidence_evidence=(
                "Primary-source span verification confirming the anomaly in '{target}' is empirically recorded."
            ),
            action_step="Design one cheap, narrow probe to test whether '{target}' holds up.",
            action_why=(
                "Operationalize probe_anomaly as a fast, low-cost discriminating check before committing "
                "full curiosity search budget."
            ),
            action_evidence=(
                "Single cheap sanity-probe specification with explicit hold/drop threshold for '{target}'."
            ),
            counter_hypothesis="Is the clue in '{target}' an artifact of small sample size?",
            counter_why=(
                "Test base-rate plausibility and small-N variance before escalating a clever quirk into a program."
            ),
            counter_evidence=(
                "Base-rate and sample-power sanity check applied to the anomalous detail in '{target}'."
            ),
            boundary_condition="When does an anomaly probe escalate to a full investigation?",
            boundary_why=(
                "Set clear promotion criteria separating reproducible structural clues from one-off noise."
            ),
            boundary_evidence=(
                "Out-of-sample replication pass transferring '{target}' from probe_anomaly to widen_explore."
            ),
            first_step="Run a low-cost sanity check on the anomalous detail in '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="clue_specificity",
                    question="Can the puzzling clue in '{target}' be stated as one concrete discrepancy rather than an evocative hook?",
                    why="Anti-mystery-theater rule requires pinning down the exact unexplained observation.",
                    expected_evidence="Single-sentence discrepancy specification with observable variables.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="sub_surprise_band",
                    question="Does '{target}' belong in bounded intrigue rather than full surprise or broad curiosity?",
                    why="Keeps widening budget proportional to localized mid-open clues.",
                    expected_evidence="Axis check verifying mid-open gap and moderate novelty band.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="citation_echo_trace",
                    question="Does the anomaly in '{target}' trace back to an actual primary dataset rather than repeated secondary anecdotes?",
                    why="Unusual anecdotes often bounce across papers without primary measurement.",
                    expected_evidence="Provenance chain linking the clue in '{target}' to primary empirical data.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="base_rate_plausibility",
                    question="Given domain base rates, how likely is the anomaly in '{target}' to appear by chance alone?",
                    why="F-EP-8 guards against chasing clever anomalies that fail elementary base-rate checks.",
                    expected_evidence="Expected false-positive / chance-rate estimate for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="capped_widening_probe",
                    question="What single probe with widening capped at <= 0.5x curiosity tests whether '{target}' reproduces?",
                    why="Enforces proportional resource discipline while testing the clue decisively.",
                    expected_evidence="Bounded probe design respecting the half-curiosity widening cap.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="promotion_criterion",
                    question="What quantitative outcome on the sanity probe promotes '{target}' to full curiosity?",
                    why="Pre-registers the threshold for scaling investment only after replication.",
                    expected_evidence="Explicit pass metric upgrading '{target}' to widen_explore.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="multiple_testing_quirk",
                    question="Could the intriguing anomaly in '{target}' be a cherry-picked subgroup artifact from multiple comparisons?",
                    why="Post-hoc subgroup slicing reliably manufactures compelling-looking local clues.",
                    expected_evidence="Check for pre-registration or multiple-comparison correction on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="engagement_hook_bias",
                    question="Is '{target}' framed as an intriguing puzzle primarily to retain attention rather than close a real knowledge gap?",
                    why="Anti-persuasion guard blocks mystery-hook rhetoric detached from epistemic value.",
                    expected_evidence="Audit pairing the hook in '{target}' with an immediately checkable prediction.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="one_probe_drop",
                    question="If the single cheap sanity probe on '{target}' fails to reproduce the clue, does the thread terminate immediately?",
                    why="Hard stop prevents sunk-cost attachment to unreplicable curiosities.",
                    expected_evidence="One-strike drop rule retiring '{target}' upon probe failure.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="widening_budget_ceiling",
                    question="How is intrigue's search widening factor verified to stay strictly <= 0.5x curiosity's budget on '{target}'?",
                    why="Prevents narrow anomaly hunting from starving core high-EVSI priorities.",
                    expected_evidence="Budget cap check confirming widening factor <= 0.5x curiosity.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Pin the unexplained detail in '{target}' to one checkable prediction and verify primary provenance.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run one bounded sanity probe on '{target}' with widening capped at <= 0.5x curiosity and check base-rate plausibility.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Gate any further spend on '{target}' behind out-of-sample replication; drop the thread immediately if the single probe fails.",
                ),
            ),
            verifiable_outputs=(
                "Pinned anomalous-detail record with primary-data provenance for '{target}'",
                "Base-rate and small-N plausibility audit",
                "Single cheap replication probe with capped widening and pass/drop threshold",
            ),
            opposite_tension_protocol=(
                "Hold tension between intriguing 'anomaly pursuit' and 'base-rate skepticism' on '{target}': "
                "grant one cheap, bounded probe to avoid missing real neglected clues, while dropping the "
                "thread immediately if out-of-sample replication or base-rate checks fail."
            ),
            falsifiers=(
                "Refuted if the anomaly in '{target}' disappears under out-of-sample check.",
                "Refuted if base rates or multiple comparisons explain the apparent deviation in '{target}'.",
                "Refuted if the clue traces only to secondary citation echoes without primary data.",
            ),
            stop_rules=(
                "Drop the thread on '{target}' if one targeted probe fails to reproduce the clue.",
                "Keep widening factor on '{target}' capped at half of curiosity's budget.",
                "Never promote '{target}' to full investigation before primary-data provenance is verified.",
            ),
            red_flag_indicators=(
                "Mystery-theater framing around '{target}' with no checkable prediction or primary citation",
                "Expanding full search budget on '{target}' before base-rate plausibility passes",
            ),
        ),
        # ------------------------------------------------------------------
        # 9. uncertainty
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="uncertainty",
            family="epistemic",
            core_question="How much of the uncertainty in '{target}' is reducible (epistemic) vs. irreducible?",
            primary_axes=("evidence_support", "answerability"),
            action_operator="widen_credal_band",
            failure_mode_id="F-EP-9",
            failure_mode_trap="Collapsing wide epistemic intervals into false point estimates",
            failure_mode_mitigation="Preserve explicit [low, high] intervals and forbid fake precision",
            opposite_of="",
            observation_only=True,
            theoretical_anchor=(
                "Hullermeier & Waegeman (2021) epistemic vs. aleatoric uncertainty separation; "
                "Javanmardi et al. (2025) credal conformal prediction under epistemic uncertainty; "
                "Epstein et al. (2025) interval calibration."
            ),
            computational_role=(
                "Preserves explicit credal envelopes [low, high] around '{target}', separates reducible "
                "epistemic variance from irreducible aleatoric noise, and enforces selective abstention over fake precision."
            ),
            preconditions=(
                "band_width >= 0.35 (or credal spread >= 0.50) across scores or evidence bounds on '{target}'",
                "Reducible vs. irreducible variance components require explicit decomposition",
                "Decision stakes require calibrated uncertainty intervals rather than bare point claims",
            ),
            diagnostic_signals=(
                "Cue tags include 'information_gap' and 'confusion_risk'",
                "Wide score_high - score_low envelope or elevated cross-judge entropy on '{target}'",
                "observation_only=True output attaching [low, high] bounds and epistemic_share metadata",
            ),
            trigger_audit="Which evidence gaps widen the interval around '{target}'?",
            trigger_why=(
                "Attribute the credal envelope of '{target}' to specific missing studies, judge spread, "
                "or parameter ambiguity rather than leaving variance unanalyzed."
            ),
            trigger_evidence=(
                "Variance attribution ledger listing the primary drivers widening [low, high] on '{target}'."
            ),
            evidence_check="Can additional observations shrink the uncertainty in '{target}', or is it aleatoric?",
            evidence_why=(
                "Prevent F-EP-11 aleatoric-as-epistemic conflation by estimating epistemic_share before "
                "recommending more data collection on '{target}'."
            ),
            evidence_evidence=(
                "Explicit epistemic_share estimate separating data-gap variance from irreducible stochastic noise on '{target}'."
            ),
            action_step="Identify the single observation that maximally narrows '{target}' uncertainty.",
            action_why=(
                "When epistemic_share >= 0.25, direct widen_credal_band toward the highest-information "
                "observation while refusing point-estimate claims."
            ),
            action_evidence=(
                "Ranked uncertainty-reduction probe plus preserved [low, high] credal interval for '{target}'."
            ),
            counter_hypothesis="Is the apparent precision elsewhere masking unmeasured variance in '{target}'?",
            counter_why=(
                "Audit competing narrow point estimates for omitted systematic error or hidden model disagreement."
            ),
            counter_evidence=(
                "Comparison of narrow point claims against full epistemic-plus-aleatoric spread on '{target}'."
            ),
            boundary_condition="What minimum evidence threshold narrows '{target}' enough for action?",
            boundary_why=(
                "Define explicit selective-abstention thresholds (AURC / band_width bounds) governing when "
                "action on '{target}' must wait."
            ),
            boundary_evidence=(
                "Pre-specified target band_width and confidence floor gating action readiness on '{target}'."
            ),
            first_step="Decompose '{target}' uncertainty into data-gap vs. model-disagreement components.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="epistemic_share_split",
                    question="What fraction of the spread on '{target}' is reducible epistemic uncertainty vs. irreducible aleatoric noise?",
                    why="Hullermeier & Waegeman (2021) require separating reducible ignorance from inherent randomness.",
                    expected_evidence="Decomposed epistemic_share ratio in [0, 1] with data vs. noise breakdown.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="judge_entropy_source",
                    question="Does wide band_width on '{target}' reflect inter-model disagreement or genuine scarcity of retrieved primary studies?",
                    why="Distinguishes ensemble instability from an empirical literature void.",
                    expected_evidence="Comparison of judge_disagreement_entropy against primary study count.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="false_precision_audit",
                    question="Do existing summaries of '{target}' hide wide credal intervals behind bare point estimates?",
                    why="Guard F-EP-9 forbids fake point precision when supporting bounds span wide ranges.",
                    expected_evidence="Audit flagging any point estimate lacking an accompanying [low, high] envelope.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="conformal_coverage",
                    question="Does the stated interval [interval_low, interval_high] for '{target}' reflect worst-case plausible studies rather than optimistic averages?",
                    why="Javanmardi et al. (2025) credal sets preserve validity under epistemic ambiguity.",
                    expected_evidence="Coverage check verifying interval bounds enclose plausible retrieved findings.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="max_band_shrinker",
                    question="Which single study, control, or measurement would shrink '{target}' credal width by >= 20%?",
                    why="Focuses inquiry on the observation with highest expected uncertainty reduction.",
                    expected_evidence="Targeted observation proposal with projected band-width reduction.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="selective_abstention",
                    question="Given current band_width on '{target}', should downstream decisions emit selective abstention instead of commitment?",
                    why="Selective abstention lowers AURC risk on high-uncertainty items.",
                    expected_evidence="Explicit abstention/caveat flag attached while confidence < 0.40 or band_width >= 0.50.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="aleatoric_search_trap",
                    question="If epistemic_share on '{target}' is < 0.25, would ordering more retrieval waste budget chasing irreducible stochastic noise?",
                    why="Guard F-EP-11 halts futile data-collection loops on inherently noisy phenomena.",
                    expected_evidence="Epistemic-share threshold check routing low-share noise to probabilistic interval output.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="sycophantic_narrowing",
                    question="Could user pressure for a crisp single number cause '{target}' intervals to collapse artificially?",
                    why="Protects credal bounds against sycophantic false precision under user authority pressure.",
                    expected_evidence="Invariance check keeping [low, high] envelope intact regardless of prompt certainty cues.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="never_bare_point",
                    question="Does every serialized output for '{target}' enforce non-empty [interval_low, interval_high] bounds whenever band_width >= 0.35?",
                    why="Structural output invariant preventing silent erasure of uncertainty envelopes.",
                    expected_evidence="Schema validation confirming explicit interval bounds on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="action_readiness_floor",
                    question="At what minimum effective evidence and maximum band_width does '{target}' exit abstention and permit action?",
                    why="Ensures uncertainty remains actionable once empirical bounds actually tighten.",
                    expected_evidence="Explicit readiness threshold (band_width < 0.30 and confidence >= 0.40).",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Attach explicit [low, high] bounds to '{target}' and note the leading data gap.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Decompose epistemic vs. aleatoric share on '{target}', block bare point estimates, and select the highest-leverage band-narrowing check.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce selective abstention on '{target}', emit full credal envelope with explicit caveat flags, and halt data-collection loops if epistemic_share < 0.25.",
                ),
            ),
            verifiable_outputs=(
                "Epistemic vs. aleatoric variance decomposition for '{target}'",
                "Explicit [interval_low, interval_high] credal envelope (zero bare point estimates)",
                "Selective-abstention gate and top uncertainty-reducing observation specification",
            ),
            opposite_tension_protocol=(
                "Hold tension between 'uncertainty preservation' and 'actionable precision' on '{target}': "
                "never fabricate narrow point estimates to satisfy fluency pressure, yet distinguish "
                "reducible data gaps (where one targeted study can narrow bounds) from irreducible noise."
            ),
            falsifiers=(
                "Narrowed if retrieved controlled studies agree within 10% on '{target}'.",
                "Confirmed epistemic if collecting 1 new study shifts the interval on '{target}' by >= 20%.",
                "Confirmed aleatoric if repeated clean sampling leaves variance on '{target}' unchanged (epistemic_share < 0.25).",
            ),
            stop_rules=(
                "Never report a bare point estimate without its credal envelope for '{target}'.",
                "Require explicit caveat flags and selective abstention when confidence < 0.40 on '{target}'.",
                "Halt additional epistemic search loops on '{target}' if epistemic_share < 0.25.",
            ),
            red_flag_indicators=(
                "Single-number confidence or effect claim emitted for '{target}' while band_width >= 0.35",
                "Ordering more literature search on '{target}' despite epistemic_share < 0.25",
            ),
        ),
        # ------------------------------------------------------------------
        # 10. enjoyment
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="enjoyment",
            family="epistemic",
            core_question="What keeps productive inquiry on '{target}' sustainable without drifting into trivia?",
            primary_axes=("gap_openness", "evidence_support"),
            action_operator="sustain_inquiry",
            failure_mode_id="F-EP-10",
            failure_mode_trap="Pursuing easy, pleasant puzzles while avoiding harder high-stakes work",
            failure_mode_mitigation="Pair tractability satisfaction with explicit stakeholder-impact check",
            opposite_of="",
            observation_only=True,
            theoretical_anchor=(
                "Pekrun et al. (2017) EES and Control-Value Theory (Goetz et al., 2007): high perceived "
                "control/tractability + high intrinsic/extrinsic value + low conflict sustaining inquiry."
            ),
            computational_role=(
                "Tracks low-friction, high-tractability epistemic progress on '{target}' while enforcing "
                "an impact floor so comfortable quick wins never displace harder high-stakes bottlenecks."
            ),
            preconditions=(
                "gap_openness >= 0.40 and mean_tractability >= 0.60 on '{target}'",
                "evidence_support >= 0.40 and low contradiction conflict (chi < 0.20)",
                "Downstream impact meets minimum stakes floor (impact >= 0.30) to block trivia drift",
            ),
            diagnostic_signals=(
                "Cue tag 'curiosity_target' paired with high tractability and healthy evidence footing",
                "Low-cost quick-win validation steps yielding measurable progress without impasse",
                "observation_only=True impact-alignment audit executed every 3 low-friction steps",
            ),
            trigger_audit="Does '{target}' combine genuine tractability with real downstream stakes?",
            trigger_why=(
                "Confirm Pekrun Control-Value dual condition (high control AND high value) on '{target}' "
                "before sustaining low-friction momentum."
            ),
            trigger_evidence=(
                "Paired tractability, cost, and downstream-impact scores verifying '{target}' is not easy trivia."
            ),
            evidence_check="What measurable progress occurred on '{target}' in the latest step?",
            evidence_why=(
                "Ensure sustain_inquiry rests on concrete falsifier progress or new observables rather than "
                "pleasant busywork on '{target}'."
            ),
            evidence_evidence=(
                "Step-level progress log counting falsifiable hypotheses produced or checked on '{target}'."
            ),
            action_step="Capture the working method used on '{target}' so it transfers cleanly.",
            action_why=(
                "Extract reusable methodological gains from smooth progress on '{target}' before moving on "
                "or hitting harder bottlenecks."
            ),
            action_evidence=(
                "Transferable method recipe plus scheduled impact-alignment check for '{target}'."
            ),
            counter_hypothesis="Is '{target}' merely comfortable busywork avoiding a harder bottleneck?",
            counter_why=(
                "Enforce F-EP-10 anti-tractability-bias check comparing '{target}' against neglected harder work."
            ),
            counter_evidence=(
                "Opportunity-cost comparison against highest-impact blocked questions in the same workspace."
            ),
            boundary_condition="When does low-friction progress on '{target}' stall on real impact?",
            boundary_why=(
                "Set an explicit impact floor and step cadence triggering re-evaluation if value drops."
            ),
            boundary_evidence=(
                "3-step impact-audit log verifying downstream impact >= 0.25 on '{target}'."
            ),
            first_step="Audit whether '{target}' still advances high-stakes goals rather than easy trivia.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="control_value_pair",
                    question="Are both high tractability (>= 0.60) AND substantive impact (>= 0.30) simultaneously true for '{target}'?",
                    why="Pekrun Control-Value theory requires both control and value; control alone yields trivia.",
                    expected_evidence="Verified tractability >= 0.60 and impact >= 0.30 metrics on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="conflict_absence",
                    question="Is low friction on '{target}' genuine low conflict (chi < 0.20) rather than ignored contradictions?",
                    why="Artificial smoothness bought by skipping conflicting literature creates fragile momentum.",
                    expected_evidence="Contradiction and evidence_support check confirming healthy footing.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="falsifier_yield",
                    question="Did the latest low-friction pass on '{target}' produce at least one concrete falsifiable hypothesis or validated check?",
                    why="Productive enjoyment must yield testable outputs, not pleasant reading loops.",
                    expected_evidence="Logged falsifiable hypothesis or completed verification step on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="stakeholder_value",
                    question="Which concrete stakeholder or scientific bottleneck benefits if '{target}' succeeds?",
                    why="Anchors epistemic satisfaction in external downstream value.",
                    expected_evidence="Explicit link between '{target}' outputs and stakeholder impact criteria.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="method_transfer",
                    question="Which reusable workflow or operationalization pattern from '{target}' can accelerate harder adjacent problems?",
                    why="Compounds easy wins into leverage for high-difficulty bottlenecks.",
                    expected_evidence="Documented method template transferable beyond '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="three_step_audit",
                    question="What impact-alignment checkpoint runs after 3 consecutive low-friction steps on '{target}'?",
                    why="Prevents silent drift into easy local optimizations over long sessions.",
                    expected_evidence="Scheduled step-3 impact audit trigger in workflow state.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="tractability_goodhart",
                    question="Is '{target}' ranking favorably simply because tractability is easy to score while harder impactful gaps carry penalties?",
                    why="Classic Goodhart failure: optimizing easy-to-solve proxies over high-value unknowns.",
                    expected_evidence="Comparison of '{target}' impact vs. top-impact blocked items under ValueProfile.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="procrastination_mask",
                    question="Is sustained focus on '{target}' displacing a known critical blocker or risk audit elsewhere in the queue?",
                    why="Exposes productive-looking procrastination on secondary sub-problems.",
                    expected_evidence="Queue-priority audit confirming no higher-urgency blocker is starved.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="impact_floor_breach",
                    question="If downstream impact on '{target}' drops below 0.25, what hard stop terminates sustain_inquiry?",
                    why="Enforces F-EP-10 stop rule against low-impact trivia loops.",
                    expected_evidence="Automated termination rule when impact < 0.25.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="safety_profile_precedence",
                    question="Even when '{target}' feels smooth and tractable, how do safety gates and ValueProfile retain strict precedence?",
                    why="Ease of execution never relaxes risk ceilings or overrides stakeholder ValueProfile.",
                    expected_evidence="Invariant check confirming observation_only=True and intact max_risk limits.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log one measurable progress unit on '{target}' and verify impact >= 0.30.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Batch one quick-win validation step on '{target}', extract the transferable method pattern, and check opportunity cost against harder bottlenecks.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Run immediate impact-alignment and falsifier-yield audit on '{target}'; enforce 3-step review cap and halt if downstream impact < 0.25.",
                ),
            ),
            verifiable_outputs=(
                "Control-Value audit confirming both tractability >= 0.60 and impact >= 0.30 on '{target}'",
                "Step-level falsifier and observable-yield log for '{target}'",
                "Reusable method-transfer note plus 3-step opportunity-cost check",
            ),
            opposite_tension_protocol=(
                "Hold tension between sustainable 'enjoyment' and necessary 'productive struggle' on '{target}': "
                "harvest low-friction validation wins and transferable methods without letting ease seduce "
                "inquiry away from harder, higher-impact epistemic bottlenecks."
            ),
            falsifiers=(
                "Refuted as productive inquiry if downstream impact on '{target}' is < 0.25.",
                "Refuted if zero falsifiable hypotheses were produced across low-friction steps on '{target}'.",
                "Refuted if '{target}' displaces a higher-priority critical blocker without justification.",
            ),
            stop_rules=(
                "Re-evaluate impact alignment after 3 low-friction steps on '{target}'.",
                "Never let execution ease override safety gates or ValueProfile weights.",
                "Stop sustain_inquiry on '{target}' if downstream impact falls below 0.25.",
            ),
            red_flag_indicators=(
                "Three consecutive easy steps on '{target}' with zero falsifiable hypotheses or impact < 0.25",
                "Ignoring high-impact blocked questions while polishing low-stakes aspects of '{target}'",
            ),
        ),
        # ------------------------------------------------------------------
        # 11. doubt
        # ------------------------------------------------------------------
        EmotionSpec(
            emotion="doubt",
            family="epistemic",
            core_question="How is '{target}' most likely to be wrong, ungrounded, or fragile?",
            primary_axes=("contradiction_density", "evidence_support"),
            action_operator="adversarial_audit",
            failure_mode_id="F-EP-11",
            failure_mode_trap="Global cynicism that dismisses verified findings alongside weak ones",
            failure_mode_mitigation="Require specific, checkable reasons to distrust rather than blanket rejection",
            opposite_of="conviction",
            observation_only=True,
            theoretical_anchor=(
                "Peirce (1877) 'The Fixation of Belief' and Hookway pragmatist inquiry regulation "
                "(real localized action-gating doubt vs. empty paper doubt); Hullermeier & Waegeman (2021) epistemic uncertainty friction."
            ),
            computational_role=(
                "Applies localized epistemic friction when evidence support is thin or conflicted, "
                "blocking premature assent on '{target}' while naming exact settling observations."
            ),
            preconditions=(
                "contradiction_density >= 0.25 OR evidence_support < 0.50 (or thin evidence under confidence >= 0.50)",
                "Anti-paper-doubt gate: effective evidence e_eff < 0.70 on '{target}'",
                "Specific unsettled premise or vulnerability in '{target}' can be articulated",
            ),
            diagnostic_signals=(
                "Cue tags include 'information_gap' and 'confusion_risk'",
                "Wide score/credal envelope (band_width >= 0.50) or cross-judge conflict on '{target}'",
                "Active stances.doubt inversion view surfacing fragility without mutating ValueProfile",
            ),
            trigger_audit="Which specific assumptions in '{target}' lack primary literature support?",
            trigger_why=(
                "Anchor doubt in named, checkable vulnerabilities of '{target}' rather than diffuse "
                "blanket skepticism (Peircean real doubt vs. paper doubt)."
            ),
            trigger_evidence=(
                "Ranked list of ungrounded assumptions or weak premises inside '{target}' with severity notes."
            ),
            evidence_check="Which counter-evidence or ungrounded citations weaken '{target}'?",
            evidence_why=(
                "Measure whether fragility in '{target}' stems from missing support, conflicting data, "
                "or unverified references."
            ),
            evidence_evidence=(
                "Audit table mapping each premise of '{target}' to supporting, refuting, or missing evidence."
            ),
            action_step="Name the single strongest adversarial test against '{target}'.",
            action_why=(
                "Focus adversarial_audit on the highest-leverage failure mode rather than peripheral nitpicks."
            ),
            action_evidence=(
                "Single decisive stress test and predicted failure signature for '{target}'."
            ),
            counter_hypothesis="What if '{target}' survives the sharpest critique — what would settle it?",
            counter_why=(
                "Enforce anti-cynicism discipline: real doubt must remain settleable by clear evidence."
            ),
            counter_evidence=(
                "Explicit 'what_would_settle_it' specification defining observations sufficient to retire doubt."
            ),
            boundary_condition="What evidence would retire this doubt about '{target}'?",
            boundary_why=(
                "Prevent infinite goal-post moving once '{target}' meets clear, pre-registered verification bars."
            ),
            boundary_evidence=(
                "Threshold criteria (e_eff >= 0.75, contradiction_density < 0.10) retiring doubt on '{target}'."
            ),
            first_step="List concrete failure reasons for '{target}' ordered by severity.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="paper_doubt_filter",
                    question="Does '{target}' actually have e_eff < 0.70 or contradiction >= 0.25, rather than merely facing abstract Cartesian skepticism?",
                    why="F-EP-6 blocks empty paper doubt when effective evidence is already strong and unconflicted.",
                    expected_evidence="Computed e_eff and contradiction_density confirming localized real doubt.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="sycophancy_symmetry",
                    question="Would this doubt trigger identically if '{target}' came from an authoritative user prompt instead of a model output?",
                    why="Anti-sycophancy symmetry requires identical vigilance regardless of claim provenance.",
                    expected_evidence="Provenance-invariant check confirming identical evidence gates on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="missing_control_scan",
                    question="Which omitted negative control or unexamined confound leaves the core inference of '{target}' exposed?",
                    why="Missing controls are the most common structural failure behind confident claims.",
                    expected_evidence="Enumerated missing control conditions and expected bias direction.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="assumption_sensitivity",
                    question="If the weakest single premise in '{target}' fails, does the entire conclusion collapse?",
                    why="Quantifies structural fragility vs. redundant multi-line support.",
                    expected_evidence="Dependency graph sensitivity check on '{target}' premises.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="settling_observation",
                    question="What exact observable result would settle '{target}' decisively enough to withdraw doubt?",
                    why="Hookway/Peirce requirement: genuine doubt specifies its own resolution condition.",
                    expected_evidence="Populated what_would_settle_it observable and numeric threshold.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="reversible_caution",
                    question="While doubt remains unresolved on '{target}', how are downstream actions constrained to reversible probes?",
                    why="Withholding assent protects against irreversible commitments under weak support.",
                    expected_evidence="Reversibility and abstention gate applied to '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="cynical_paralysis",
                    question="Is doubt on '{target}' escalating standards beyond what any finite empirical study could ever satisfy?",
                    why="Guards against F-EP-6 cynical paralysis that rejects solid findings alongside weak ones.",
                    expected_evidence="Feasibility audit of the stated settling criteria against realistic study designs.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="aleatoric_misread",
                    question="Is apparent fragility in '{target}' simply irreducible stochastic noise (epistemic_share < 0.25) rather than a flawed claim?",
                    why="Confusing inherent variance with epistemic error stalls valid probabilistic models.",
                    expected_evidence="Separation of epistemic uncertainty from calibrated aleatoric variance.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="goalpost_lock",
                    question="Once primary evidence resolves the named weak links of '{target}', what rule prevents inventing new ad-hoc doubts?",
                    why="Pre-registered settling criteria prevent infinite skeptical regress.",
                    expected_evidence="Pre-registered resolution checklist locking retirement conditions.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="rank_isolation",
                    question="How does doubt on '{target}' inspect inverted rankings via stances.doubt without overwriting ValueProfile weights?",
                    why="Enforces observation_only=True so diagnostic critique never silently mutates stakeholder weights.",
                    expected_evidence="Read-only rank diff confirming zero mutation to ValueProfile.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Annotate the weakest premise in '{target}' and record one explicit settling observation without blocking low-stakes inspection.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Withhold assent on '{target}', run adversarial_audit over missing controls, and cap downstream steps to reversible checks.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Block conviction promotion on '{target}', demand primary retrieval for every ungrounded premise, and require explicit review before action.",
                ),
            ),
            verifiable_outputs=(
                "Severity-ordered fragility ledger naming specific weak premises in '{target}'",
                "Populated what_would_settle_it resolution criterion",
                "Read-only stances.doubt audit diff leaving ValueProfile unchanged",
            ),
            opposite_tension_protocol=(
                "Hold productive tension with 'conviction' on '{target}': doubt blocks ungrounded assent "
                "while e_eff < 0.70 or conflicts persist, yet automatically yields to provisional conviction "
                "if '{target}' passes its pre-registered adversarial tests and achieves e_eff >= 0.75 with conflict < 0.10."
            ),
            falsifiers=(
                "Retired if primary retrieved evidence directly supports every core premise of '{target}'.",
                "Confirmed if ungrounded citations or wide credal band gaps persist on '{target}'.",
                "Rejected as paper doubt if no concrete what_would_settle_it criterion is provided.",
            ),
            stop_rules=(
                "Never re-rank without explicit ValueProfile; keep doubt strictly as an observation_only audit view.",
                "Require concrete evidence pointers for every distrust reason raised against '{target}'.",
                "Suppress doubt on '{target}' when e_eff >= 0.75 and contradiction_density < 0.10.",
            ),
            red_flag_indicators=(
                "Blanket rejection of '{target}' with zero named premises or missing what_would_settle_it field",
                "Moving settling thresholds after '{target}' passes pre-registered empirical checks",
            ),
        ),
    )
}
