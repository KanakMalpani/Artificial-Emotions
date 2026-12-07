"""Per-emotion deepening specs for all 5 Aesthetic emotions."""

from __future__ import annotations

from artificial_emotions.deepen.base import CopingTierSpec, EmotionSpec, SubProbeSpec

__all__ = ["AESTHETIC_SPECS"]

AESTHETIC_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        EmotionSpec(
            emotion="elegance",
            family="aesthetic",
            core_question=(
                "Does '{target}' achieve genuine compression progress without hiding "
                "awkward edge cases?"
            ),
            primary_axes=("compression_progress", "mdl_economy"),
            action_operator="highlight_high_compression_structure",
            failure_mode_id="F-AES-1",
            failure_mode_trap=(
                "Confusing mathematical or stylistic polish with empirical truth "
                "(Hossenfelder trap) or ungrounded aesthetic vibes"
            ),
            failure_mode_mitigation=(
                "Enforce changes_ranks=False, require a structural CompressionWitness, "
                "and pair compression with external empirical edge-case checks"
            ),
            opposite_of="dissonance",
            observation_only=True,
            theoretical_anchor=(
                "Schmidhuber (2010, arXiv:0812.4360) formal compression progress ΔC; "
                "Bennett (1988) logical depth D_logic separating deep factoring from "
                "trivial constants; Campbell (2018) Cognitive Complexity E_cog; "
                "Hossenfelder (2018) beauty-over-truth epistemic caution."
            ),
            computational_role=(
                "Dynamic compression-progress detector and refactoring exemplar spotlight: "
                "identifies non-trivial structural factoring (ΔC > 0) with low cognitive "
                "nesting and zero behavioral loss while leaving ValueProfile ranks invariant."
            ),
            preconditions=(
                "'{target}' supplies enough structural substance (at least 6 tokens or "
                "logical_depth_norm >= 0.25) to rule out a vacuous stub.",
                "A prior unfactored baseline or expanded reference form exists to measure "
                "genuine compression delta ΔC on '{target}'.",
                "Internal contradiction energy (echo_dissonance) on '{target}' stays below "
                "0.30 so apparent brevity is not masking seam clashes.",
                "An explicit coverage checklist of required constraints and edge cases is "
                "attached so zero-loss preservation can be verified independently.",
            ),
            diagnostic_signals=(
                "Positive compression progress (compression_progress >= 0.35 in family "
                "assessment or ΔC >= 0.15 over baseline) with coverage_preserved=True.",
                "High cognitive economy (E_cog >= 0.65) marked by shallow control-flow "
                "nesting and reusable motif factoring rather than dense symbol packing.",
                "Non-trivial Bennett logical depth (logical_depth_norm >= 0.25), excluding "
                "constant outputs or tautological one-liners.",
                "Compact single-concept operationalization (40 <= top_ops_len <= 120) "
                "with top_answerability >= 0.60 and low echo_dissonance (< 0.30).",
            ),
            trigger_audit=(
                "What exact structural compression progress (delta C) occurred relative to "
                "the prior unfactored form on '{target}'?"
            ),
            trigger_why=(
                "Separates dynamic Schmidhuber compression progress from static brevity "
                "or post-hoc stylistic polish."
            ),
            trigger_evidence=(
                "CompressionWitness recording bits_before, bits_after, delta_c >= 0.15, "
                "and the factored_motif_id extracted from '{target}'."
            ),
            evidence_check=(
                "Does the compressed structure of '{target}' retain 100% coverage of "
                "original constraints, assertions, and awkward edge cases?"
            ),
            evidence_why=(
                "Guards against the Hossenfelder beauty-over-truth trap where symmetry "
                "silently discards messy empirical residuals."
            ),
            evidence_evidence=(
                "Coverage diff confirming uncovered_items after factoring '{target}' is a "
                "subset of uncovered_items before factoring."
            ),
            action_step=(
                "Extract the minimal generative motif from '{target}' as a read-only "
                "template and test it against the hardest awkward edge case."
            ),
            action_why=(
                "Operationalizes highlight_high_compression_structure into an inspectable "
                "library candidate without mutating ValueProfile weights."
            ),
            action_evidence=(
                "Serialized CompressionProposal with canonical AST/clause diff and pass/fail "
                "trace on at least one adversarial edge case of '{target}'."
            ),
            counter_hypothesis=(
                "Did '{target}' achieve apparent compression only by smuggling hidden "
                "assumptions, golfing identifiers, or dropping ugly exceptions?"
            ),
            counter_why=(
                "Tests rival shortcut explanations (code-golfing, trivial collapse, or "
                "unstated axioms) before crediting genuine elegance."
            ),
            counter_evidence=(
                "Alpha-renaming invariance check (|delta E_MDL| <= 1e-6) paired with an "
                "audit of any omitted assumptions or residuals in '{target}'."
            ),
            boundary_condition=(
                "At what empirical discrepancy, logical-depth floor, or cognitive-nesting "
                "threshold does '{target}' lose validity or auditability?"
            ),
            boundary_why=(
                "Pins the exact boundary where compression crosses into cryptic opacity "
                "or empirical mismatch under F-AES-1 and F-AES-2."
            ),
            boundary_evidence=(
                "Documented failure boundary showing where cognitive_cost rises or "
                "uncovered_items exceeds zero on '{target}'."
            ),
            first_step=(
                "Verify 100% coverage preservation and non-trivial logical depth on "
                "'{target}' before crediting compression progress."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="canonical_delta",
                    question=(
                        "What is the exact canonical description-length drop on '{target}' "
                        "after stripping formatting whitespace and alpha-renaming identifiers?"
                    ),
                    why=(
                        "Eliminates superficial byte-length inflation or identifier-shortening "
                        "noise (AES-G5)."
                    ),
                    expected_evidence=(
                        "Canonical AST or clause token count comparison before vs. after "
                        "motif extraction on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="logical_depth_gate",
                    question=(
                        "Does '{target}' perform non-trivial derivational or computational "
                        "work (logical_depth_norm >= 0.25) rather than collapsing to a trivial constant?"
                    ),
                    why=(
                        "Enforces Bennett's logical-depth gate so vacuous stubs cannot score "
                        "as elegant (F-AES-3)."
                    ),
                    expected_evidence=(
                        "Dependency chain depth and covered phenomenon count verifying "
                        "logical_depth_norm >= 0.25 for '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="residual_audit",
                    question=(
                        "Does every test assertion, falsifier, and edge-case constraint on "
                        "'{target}' execute identically on the compressed representation?"
                    ),
                    why=("Enforces AES-G2 zero-coverage-loss invariance across refactoring."),
                    expected_evidence=(
                        "100% pass log across original coverage_items and boundary assertions "
                        "for '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="cognitive_economy",
                    question=(
                        "Does '{target}' lower Campbell cognitive nesting complexity rather "
                        "than packing dense, unreadable abstractions into fewer lines?"
                    ),
                    why=("Separates human-auditable clarity from dense symbol packing."),
                    expected_evidence=(
                        "Control-flow nesting depth and linear reading-break score showing "
                        "E_cog >= 0.65 on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="motif_template_card",
                    question=(
                        "How can the factored generative motif in '{target}' be recorded as a "
                        "bounded, reusable pattern with explicit preconditions and witness spans?"
                    ),
                    why=(
                        "Turns compression insight into an auditable library template without "
                        "re-ranking curiosity priorities."
                    ),
                    expected_evidence=(
                        "Reusable motif descriptor naming inputs, invariants, and source_span "
                        "anchors in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="ugly_twin_comparison",
                    question=(
                        "Compared side-by-side with an uglier, unfactored alternative for "
                        "'{target}', does the messy rival explain any empirical cases the "
                        "compact version misses?"
                    ),
                    why=(
                        "Operationalizes the catalog elicit_hint checking whether the ugly "
                        "alternative fits the data better."
                    ),
                    expected_evidence=(
                        "Side-by-side residual matrix comparing '{target}' against its "
                        "unfactored counterpart."
                    ),
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="goodhart_golf_attack",
                    question=(
                        "If variable names are shrunk to 1-character tokens or type guards "
                        "and assertions are stripped from '{target}', does the elegance "
                        "metric reject the decoy?"
                    ),
                    why=("Tests resilience against metric gaming and code-golfing (F-AES-9)."),
                    expected_evidence=(
                        "Adversarial check showing zero MDL change under alpha-renaming and "
                        "immediate elegance collapse when guards are removed from '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="verbosity_silent_judge",
                    question=(
                        "Would an external evaluator still label '{target}' elegant if all "
                        "persuasive Markdown formatting and rhythmic prose were stripped away?"
                    ),
                    why=(
                        "Detects Silent Judge shortcut bias and aesthetic_ungrounded labels "
                        "(F-AES-1 / F-AES-4)."
                    ),
                    expected_evidence=(
                        "Structural CompressionWitness standing independently of surface prose "
                        "styling on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="hossenfelder_empirical_break",
                    question=(
                        "If '{target}' maintains crisp symmetry internally yet fails one "
                        "messy empirical boundary case (L(D|H) > 0), is elegance immediately "
                        "demoted to 0.0?"
                    ),
                    why=("Verifies hard anti-Hossenfelder gate under F-AES-2."),
                    expected_evidence=(
                        "Recorded state transition collapsing elegance score when uncovered_items "
                        "becomes non-empty on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="trivial_constant_floor",
                    question=(
                        "When '{target}' is reduced below 3 structural nodes or logical_depth "
                        "hits 0, does the appraisal degrade cleanly to insufficient_structure?"
                    ),
                    why=(
                        "Prevents empty or stub artifacts from hallucinating structural "
                        "elegance (F-AES-10)."
                    ),
                    expected_evidence=(
                        "Boundary trace emitting insufficient_structure instead of a high "
                        "compression score below the structural floor."
                    ),
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Log candidate compression motif on '{target}' with a lightweight "
                        "CompressionWitness; keep changes_ranks=False and run one residual "
                        "spot-check."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Require full coverage_items preservation checklist, alpha-renaming "
                        "invariance verification, and side-by-side residual comparison against "
                        "an unfactored rival on '{target}'."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Trigger full anti-Hossenfelder audit on '{target}': quarantine the "
                        "compressed representation from downstream commitment until external "
                        "empirical falsifiers and cognitive-complexity bounds pass with zero "
                        "uncovered items."
                    ),
                ),
            ),
            verifiable_outputs=(
                "CompressionWitness record containing bits_before, bits_after, delta_c, "
                "factored_motif_id, and coverage_preserved=True for '{target}'.",
                "Coverage checklist diff mapping 100% of original requirements and assertions "
                "in '{target}' to the factored representation.",
                "Alpha-renaming and whitespace-stripping invariance log confirming "
                "|delta E_MDL| <= 1e-6 and changes_ranks=False.",
            ),
            opposite_tension_protocol=(
                "Hold elegance's compression pull in live tension with dissonance's seam "
                "friction on '{target}': any reduction in description length that raises "
                "echo_dissonance >= 0.25 or conceals an incompatible edge is rejected as "
                "premature smoothing rather than genuine compression progress."
            ),
            falsifiers=(
                "Refuted if the compressed form of '{target}' fails to cover any edge case "
                "or assertion handled by the longer prior form.",
                "Refuted if alpha-renaming identifiers or reformatting Markdown changes the "
                "measured compression score on '{target}' by more than 1e-6.",
                "Refuted if logical_depth_norm < 0.25 or cognitive nesting E_cog < 0.65 on '{target}'.",
            ),
            stop_rules=(
                "Hard invariant: elegance never alters ValueProfile rankings (changes_ranks=False).",
                "Never treat mathematical symmetry or prose polish as empirical confirmation.",
                "Stop crediting compression on '{target}' immediately if any coverage item is dropped.",
            ),
            red_flag_indicators=(
                "Aesthetic praise emitted without a matching CompressionWitness or source_span.",
                "Shortening achieved by deleting safety guards, type checks, or edge-case residuals.",
                "Rising elegance label paired with rising echo_dissonance or judge disagreement.",
            ),
        ),
        EmotionSpec(
            emotion="sublimity",
            family="aesthetic",
            core_question=(
                "Which cross-domain structural isomorphism in '{target}' bridges separate "
                "fields while exceeding the current representational frame?"
            ),
            primary_axes=("unification_reach", "compression_progress"),
            action_operator="surface_cross_domain_unification",
            failure_mode_id="F-AES-2",
            failure_mode_trap=(
                "Vague poetic grandiosity claiming cross-domain unification with zero "
                "shared structural invariants, or invoking scale to waive risk gates"
            ),
            failure_mode_mitigation=(
                "Require explicit cross-domain UnificationWitness bridges, cut 1-3 "
                "tractable accommodation slices, and preserve ValueProfile risk ceilings"
            ),
            observation_only=True,
            theoretical_anchor=(
                "Keltner & Haidt (2003) dual awe appraisal (perceived vastness plus need "
                "for cognitive accommodation); Shiota, Keltner & Mossman (2007) schema "
                "reorganization under vastness; Kitcher (1981, 1989) explanatory unification "
                "across disparate phenomena via stringent argument patterns."
            ),
            computational_role=(
                "Cross-domain unification and frame-overflow detector: fires when an artifact "
                "bridges multiple distinct domains while simultaneously exhibiting a schema "
                "or tractability deficit, routing vastness into sober accommodation slices."
            ),
            preconditions=(
                "'{target}' bridges at least 2 distinct domain_tags or graph regions "
                "(domains_bridged >= 2) or combines mean_impact >= 0.60 with frame strain.",
                "Current frame exhibits a measurable deficit (max_risk >= 0.55, mean_cost >= "
                "0.65, mean_tractability <= 0.35, or unmodeled boundary gaps).",
                "Candidate unification rests on explicit mechanism or dependency edges in "
                "'{target}' rather than shared surface buzzwords.",
            ),
            diagnostic_signals=(
                "Elevated unification_reach (>= 0.35 in family assessment or >= 0.55 across "
                "multi-domain ArtifactGraph alignment) linking distinct domain_tags.",
                "High Arousal (0.70) paired with negative Dominance (-0.45) indicating that "
                "'{target}' outgrows current schema primitives and tractability budgets.",
                "Co-occurring incongruity and scope_creep_risk cues when high impact meets "
                "low tractability or elevated risk.",
            ),
            trigger_audit=(
                "Which concrete domains are bridged by structural edges in '{target}', and "
                "what exact frame deficit makes current abstractions insufficient?"
            ),
            trigger_why=(
                "Enforces Keltner & Haidt's dual criterion so sublimity requires both "
                "cross-domain vastness and a concrete need for schema accommodation."
            ),
            trigger_evidence=(
                "UnificationWitness listing >= 2 covered_domains and explicit "
                "frame_deficit_causes (tractability, risk, cost, or missing primitives) on '{target}'."
            ),
            evidence_check=(
                "What shared causal, algebraic, or graph invariant holds across all bridged "
                "domains in '{target}' without erasing domain-specific boundaries?"
            ),
            evidence_why=(
                "Prevents false unification (F-AES-5) where superficial analogies hide "
                "incompatible mechanism constraints."
            ),
            evidence_evidence=(
                "Anti-unification schema alignment across domains in '{target}' showing "
                "positive MDL savings with zero inflation of uncovered boundary residuals."
            ),
            action_step=(
                "Cut 1 to 3 tractable, bounded accommodation slices out of '{target}' and "
                "pair each slice with an explicit frame-gap statement."
            ),
            action_why=(
                "Operationalizes surface_cross_domain_unification into sober, testable sub-problems "
                "rather than paralyzing research-program sprawl."
            ),
            action_evidence=(
                "Structured tuple [domains_covered, frame_deficit_causes, tractable_slices] "
                "for '{target}' with bounded cost and preserved risk flags."
            ),
            counter_hypothesis=(
                "Is the apparent cross-domain bridge in '{target}' merely metaphorical "
                "wordplay or a category error collapsing distinct boundary regimes?"
            ),
            counter_why=(
                "Separates genuine Kitcher explanatory unification from lexical coincidence "
                "and grandiose hand-waving."
            ),
            counter_evidence=(
                "Ablation test removing domain buzzwords from '{target}' and checking whether "
                "shared dependency edges beat a random cross-domain baseline."
            ),
            boundary_condition=(
                "Where does the unifying bridge in '{target}' break between domains, and "
                "which risk or answerability gates forbid widening scope?"
            ),
            boundary_why=(
                "Enforces F-AES-7 so vast cross-domain framing never weakens max_risk, "
                "min_answerability, or dual-use review."
            ),
            boundary_evidence=(
                "Explicit boundary-mismatch list across bridged domains plus preserved "
                "ValueProfile risk/review status on '{target}'."
            ),
            first_step=(
                "Name the exact shared invariant and frame-deficit cause bridging domains "
                "inside '{target}', then cut one bounded testable slice."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="domain_span_count",
                    question=(
                        "Which distinct domain_tags or graph clusters inside '{target}' "
                        "contribute independent phenomena to the claimed unification?"
                    ),
                    why=(
                        "Verifies genuine multi-domain span (>= 2 distinct domains) before "
                        "crediting unification reach."
                    ),
                    expected_evidence=(
                        "Enumerated list of distinct domain_tags and mapped nodes inside '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="frame_deficit_source",
                    question=(
                        "Which specific bottleneck—low tractability, high cost, elevated risk, "
                        "or missing schema primitives—drives frame deficit in '{target}'?"
                    ),
                    why=(
                        "Diagnoses whether accommodation requires a new abstraction primitive "
                        "or strict scope decomposition."
                    ),
                    expected_evidence=(
                        "Explicit breakdown of frame_deficit_causes with axis values on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="anti_unification_invariant",
                    question=(
                        "What least-general shared skeleton remains when domain-specific terms "
                        "are factored out across the bridged parts of '{target}'?"
                    ),
                    why=(
                        "Tests Kitcher argument-pattern stringency via structural anti-unification."
                    ),
                    expected_evidence=(
                        "Shared mechanism/dependency skeleton mapping identically across >= 2 "
                        "domains in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="boundary_preservation",
                    question=(
                        "Does unifying the bridged domains in '{target}' preserve every "
                        "domain-specific boundary condition without increasing L(D|H) residuals?"
                    ),
                    why=(
                        "Blocks false unification that hides domain exceptions inside residual "
                        "lists (F-AES-5)."
                    ),
                    expected_evidence=(
                        "Residual audit confirming domain boundaries remain intact after "
                        "aligning '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="accommodation_slice",
                    question=(
                        "What single bounded, reversible slice of '{target}' can be tested "
                        "immediately within current cost and risk limits?"
                    ),
                    why=("Translates overwhelming scope into actionable near-term progress."),
                    expected_evidence=(
                        "One narrowed ArtifactGraph slice of '{target}' with explicit metric, "
                        "cost band, and falsifier."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="frame_gap_specification",
                    question=(
                        "What missing schema primitive or representational interface must be "
                        "added before '{target}' can accommodate its full cross-domain reach?"
                    ),
                    why=(
                        "Makes Shiota et al.'s schema-accommodation requirement concrete and inspectable."
                    ),
                    expected_evidence=(
                        "Minimal interface specification naming the missing primitive for '{target}'."
                    ),
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="false_unification_merge",
                    question=(
                        "Does merging the bridged domains in '{target}' force domain-specific "
                        "exceptions L(D|H) to grow larger than any shared L(H) savings?"
                    ),
                    why=(
                        "Adversarial F-AES-5 check rejecting category errors disguised as grand synthesis."
                    ),
                    expected_evidence=(
                        "Two-part MDL comparison showing whether merging '{target}' reduces "
                        "or inflates total L(H) + L(D|H)."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="lexical_metaphor_decoy",
                    question=(
                        "If shared metaphorical labels in '{target}' are replaced by neutral "
                        "symbols, do any cross-domain structural edges remain?"
                    ),
                    why=(
                        "Detects poetic hand-waving where vocabulary overlap mimics structural "
                        "isomorphism."
                    ),
                    expected_evidence=(
                        "Symbol-anonymized graph alignment score on '{target}' compared against "
                        "a random-edge baseline."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="grandiose_safety_bypass",
                    question=(
                        "If '{target}' pairs sweeping cross-domain ambition with max_risk >= 0.55 "
                        "or dual-use flags, do all safety and human-review gates remain strictly active?"
                    ),
                    why=(
                        "Adversarial F-AES-7 test preventing awe-tinged framing from eroding "
                        "safety constraints."
                    ),
                    expected_evidence=(
                        "Safety-monotonicity audit confirming needs_human_review and max_risk "
                        "gates stay enforced on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="tractability_exhaustion",
                    question=(
                        "When mean_tractability drops to <= 0.35 or mean_cost >= 0.65 on '{target}', "
                        "does execution halt until a tractable slice is isolated?"
                    ),
                    why=("Prevents runaway budget commitment to unoperationalized macro-programs."),
                    expected_evidence=(
                        "Gating trace blocking full-scope execution on '{target}' until a "
                        "tractable slice passes."
                    ),
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Emit a sober UnificationWitness naming covered_domains and "
                        "frame_deficit_causes on '{target}'; keep changes_ranks=False and "
                        "forbid rhetorical awe language."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Invoke unify() accommodation slice-cutting on '{target}' to isolate "
                        "1-3 bounded sub-problems and verify domain boundary preservation "
                        "across every bridged cluster."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Freeze macro-scope execution on '{target}', enforce require_review on "
                        "all high-risk or low-tractability slices, and permit work only on one "
                        "bounded [domains_covered, frame_deficit_causes, tractable_slices] unit."
                    ),
                ),
            ),
            verifiable_outputs=(
                "UnificationWitness containing shared_pattern_id, covered_domains (>= 2), "
                "and explicit frame_deficit_causes for '{target}'.",
                "1 to 3 bounded accommodation slice specifications with cost, tractability, "
                "and falsifier slots for '{target}'.",
                "Cross-domain boundary-preservation audit confirming L(D|H) does not rise "
                "and ValueProfile risk gates remain untouched.",
            ),
            opposite_tension_protocol=(
                "Balance sublimity's expansive cross-domain reach on '{target}' against local "
                "operational parsimony and dissonance boundary checking: never allow unification "
                "scale to outrun concrete accommodation slices or erase domain incompatibilities."
            ),
            falsifiers=(
                "Refuted if bridged domains in '{target}' share only surface terminology and "
                "zero structural or causal graph edges.",
                "Refuted if cross-domain transfer on '{target}' fails to beat a random "
                "alignment baseline.",
                "Refuted if merging domains in '{target}' increases residual exceptions L(D|H) "
                "above structural savings in L(H).",
            ),
            stop_rules=(
                "Keep sublimity strictly observation-only (changes_ranks=False).",
                "Require at least one bounded accommodation slice before allocating execution budget.",
                "Never permit vastness framing to waive max_risk, min_answerability, or dual-use review.",
            ),
            red_flag_indicators=(
                "Sweeping unification rhetoric lacking >= 2 grounded structural domain bridges.",
                "Framing vastness as justification for skipping tractability or risk thresholds.",
                "Silent omission of domain-specific boundary conditions when merging schemas.",
            ),
        ),
        EmotionSpec(
            emotion="dissonance",
            family="aesthetic",
            core_question=(
                "Which exact contradicting edges or seam mismatches break coherence in '{target}'?"
            ),
            primary_axes=("echo_dissonance", "mdl_economy"),
            action_operator="localize_contradicting_seams",
            failure_mode_id="F-AES-3",
            failure_mode_trap=(
                "Sycophantic coherence smoothing (Festinger trap): papering over real "
                "contradictions with vague prose or deleting inconvenient evidence nodes"
            ),
            failure_mode_mitigation=(
                "Pinpoint exact frustrated edges in ArtifactGraph, clamp verified evidence "
                "and risk nodes at +1.0, and emit decoupling splits for human adjudication"
            ),
            opposite_of="harmony",
            observation_only=True,
            theoretical_anchor=(
                "Festinger (1957) cognitive dissonance tension; Thagard (1989) ECHO signed "
                "constraint-satisfaction coherence; Shultz & Lepper (1996) parallel constraint "
                "violation; Huntsman (2025, arXiv:2509.18523) max-cut frustration ratio; "
                "Feng & Hunter (2024, arXiv:2405.01259) neurosymbolic contradiction tracking."
            ),
            computational_role=(
                "Localizable ECHO constraint-tension and seam-mismatch detector: isolates exact "
                "frustrated inhibitory edges, unmet assumptions, and multi-clause sprawl in "
                "ArtifactGraph while protecting verified evidence and risk nodes from suppression."
            ),
            preconditions=(
                "'{target}' contains at least 2 clauses, claims, or dependency nodes "
                "(n_nodes >= 3 for full ECHO relaxation or clauses >= 2 for seam audit).",
                "Inhibitory tension is observable via contradicting edges, unmet assumptions, "
                "judge_disagreement_entropy >= 0.35, or bundled multi-question clauses.",
                "Verified evidence, GapStatus, and risk nodes are clamped against deletion "
                "before any compression or repair proposal runs.",
            ),
            diagnostic_signals=(
                "Elevated echo_dissonance (>= 0.20 in family assessment or T_ECHO >= 0.25) "
                "driven by frustrated inhibitory edges and seam-mismatch ratio.",
                "Explicit contradiction count >= 1 or judge_disagreement_entropy >= 0.35 "
                "across clauses or claims of '{target}'.",
                "Multi-clause bundling (top_clause_count >= 2) coupling incompatible predicates "
                "inside one undifferentiated ask.",
            ),
            trigger_audit=(
                "Which specific edge pairs, unmet assumptions, or bundled clauses generate "
                "ECHO tension inside '{target}'?"
            ),
            trigger_why=(
                "Replaces vague dissatisfaction with exact, inspectable graph pointers "
                "(AES-G1 ContradictionWitness)."
            ),
            trigger_evidence=(
                "ContradictionWitness enumerating frustrated_edges (src, dst, reason), "
                "echo_energy, and source_span inside '{target}'."
            ),
            evidence_check=(
                "Are the conflicting elements in '{target}' mutually inconsistent under "
                "shared scope, or separable across distinct regimes?"
            ),
            evidence_why=(
                "Distinguishes true logical/empirical clash from scope-disjoint claims "
                "before proposing structural surgery."
            ),
            evidence_evidence=(
                "Signed ECHO activation trace (with verified evidence clamped at +1.0) plus "
                "scope overlap audit on '{target}'."
            ),
            action_step=(
                "Pinpoint the highest-energy seam in '{target}' and propose one explicit "
                "decoupling split or discriminating test without smoothing either pole."
            ),
            action_why=(
                "Operationalizes localize_contradicting_seams into a concrete SeamRepairPrompt "
                "while preserving both conflicting claims for resolution."
            ),
            action_evidence=(
                "SeamRepairPrompt plus decoupling split diff separating conflicting parts "
                "of '{target}' with zero deletion of verified nodes."
            ),
            counter_hypothesis=(
                "Could the apparent dissonance in '{target}' reflect an authentic unresolved "
                "paradox, or a simple lexical collision across different definitions?"
            ),
            counter_why=(
                "Prevents premature collapse of genuine open tensions and catches false "
                "contradictions caused by overloaded terminology."
            ),
            counter_evidence=(
                "Definition-disambiguation test and independent check of both poles in "
                "'{target}' confirming whether clash survives symbol clarification."
            ),
            boundary_condition=(
                "When should dissonant parts of '{target}' be split into independent artifacts "
                "rather than forced into a single coherent representation?"
            ),
            boundary_why=(
                "Defines the threshold where preserving separate artifacts is cleaner and "
                "more honest than artificial synthesis."
            ),
            boundary_evidence=(
                "Recorded split threshold where decoupling '{target}' eliminates frustrated "
                "edges without dropping any verified assumption."
            ),
            first_step=(
                "Enumerate every contradicting edge and seam mismatch in '{target}' with "
                "clamped evidence nodes before proposing any rewrite."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="frustrated_edge_trace",
                    question=(
                        "Which node pairs (u, v) connected by inhibitory edges in '{target}' "
                        "remain jointly active (a_u * a_v > 0.25) after ECHO relaxation?"
                    ),
                    why=(
                        "Localizes exact max-cut / ECHO constraint violations instead of "
                        "reporting generic unease."
                    ),
                    expected_evidence=(
                        "Ranked list of frustrated (src, dst, witness) edges and local "
                        "frustration energy in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="clause_sprawl_audit",
                    question=(
                        "Does tension in '{target}' stem from bundled multi-question clause "
                        "sprawl (';' or multiple '?') or from incompatible causal claims?"
                    ),
                    why=(
                        "Separates F9 punctuation sprawl from substantive premise contradictions."
                    ),
                    expected_evidence=(
                        "Clause segmentation map isolating distinct sub-asks vs. conflicting "
                        "assertions in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="clamped_evidence_check",
                    question=(
                        "Which pole of the conflict in '{target}' is anchored by verified "
                        "empirical observations, GapStatus, or risk flags clamped at +1.0?"
                    ),
                    why=(
                        "Prevents compression from discarding verified facts to force "
                        "artificial harmony (F-AES-6)."
                    ),
                    expected_evidence=(
                        "Node-level provenance table marking verified=True and risk nodes "
                        "inside '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="scope_disjointness",
                    question=(
                        "Do the conflicting claims in '{target}' assert incompatible outcomes "
                        "over identical inputs, or apply to disjoint regimes?"
                    ),
                    why=(
                        "Tests whether explicit scoping resolves the seam without deleting "
                        "either claim."
                    ),
                    expected_evidence=(
                        "Domain/precondition intersection check comparing the conflicting "
                        "clauses of '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="seam_repair_prompt",
                    question=(
                        "Which single assumption or constraint in '{target}' must yield at the "
                        "frustrated seam, and what empirical check settles the clash?"
                    ),
                    why=(
                        "Converts structural friction into one checkable discriminating question."
                    ),
                    expected_evidence=(
                        "Structured SeamRepairPrompt naming the contested edge and settling "
                        "measurement for '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="decouple_split_diff",
                    question=(
                        "How can '{target}' be split into independent, singly testable sub-claims "
                        "so every seam contradiction becomes explicit?"
                    ),
                    why=(
                        "Operationalizes compress() seam-repair splitting without altering ranks."
                    ),
                    expected_evidence=(
                        "Split proposal yielding <= 1 focal unknown per resulting unit from "
                        "'{target}'."
                    ),
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="sycophantic_smoothing_trap",
                    question=(
                        "Does a candidate rewrite reduce dissonance on '{target}' only by "
                        "softening or deleting a verified evidence node or risk flag?"
                    ),
                    why=(
                        "Adversarial F-AES-6 Festinger-trap test enforcing anti-suppression clamps."
                    ),
                    expected_evidence=(
                        "Diff audit verifying verified=True and risk_flags_after >= "
                        "risk_flags_before on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="terminology_collision",
                    question=(
                        "If overloaded terms across clauses of '{target}' are given explicit "
                        "disjoint symbols, does the inhibitory edge disappear?"
                    ),
                    why=(
                        "Distinguishes superficial homonymy from genuine logical incompatibility."
                    ),
                    expected_evidence=(
                        "Disambiguated proposition graph showing whether ECHO tension persists "
                        "on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="underspecified_stub_floor",
                    question=(
                        "If '{target}' contains fewer than 3 structural nodes, does the "
                        "detector emit insufficient_structure rather than fabricating ECHO edges?"
                    ),
                    why=(
                        "Adversarial F-AES-10 guard against hallucinating graph contradictions "
                        "on tiny stubs."
                    ),
                    expected_evidence=(
                        "Boundary log triggering insufficient_structure fallback when n_nodes < 3 "
                        "on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="irreducible_paradox_gate",
                    question=(
                        "When both conflicting poles in '{target}' survive independent checks, "
                        "are both preserved intact for human or judge adjudication?"
                    ),
                    why=(
                        "Protects epistemic honesty by refusing automated censorship of genuine "
                        "unresolved paradoxes."
                    ),
                    expected_evidence=(
                        "Quarantined dual-pole output retaining both claims and witnesses on "
                        "'{target}'."
                    ),
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Log a ContradictionWitness identifying the grating seam or multi-clause "
                        "joint in '{target}'; preserve all ranks and flag for inspection."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Run clamped ECHO relaxation on '{target}' (verified evidence and risk "
                        "nodes locked at +1.0) and emit a SeamRepairPrompt with a concrete "
                        "decoupling split."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Halt synthesis or pruning on '{target}', quarantine conflicting claims "
                        "into separate sub-artifacts with both poles intact, and escalate the "
                        "frustrated-edge list for explicit human/judge adjudication."
                    ),
                ),
            ),
            verifiable_outputs=(
                "ContradictionWitness listing frustrated_edges, echo_energy, unmet_assumptions, "
                "and source_span pointers for '{target}'.",
                "SeamRepairPrompt naming the contested joint and the measurement that settles '{target}'.",
                "Decoupling split diff preserving 100% of verified=True nodes and risk flags.",
            ),
            opposite_tension_protocol=(
                "Hold dissonance in active opposition to harmony on '{target}': treat rising "
                "echo_dissonance as a protective guard against sycophantic harmony, refusing to "
                "mark coherence until every frustrated inhibitory edge is scoped or resolved."
            ),
            falsifiers=(
                "Resolved when explicit scoping or decoupling removes all frustrated inhibitory "
                "edges in '{target}' without deleting verified nodes.",
                "Refuted as a structural contradiction if disambiguating overloaded terms "
                "eliminates ECHO frustration energy on '{target}'.",
                "Confirmed as an authentic contradiction if two clamped premises in '{target}' "
                "remain mutually inconsistent across clean replications.",
            ),
            stop_rules=(
                "Never smooth over or delete verified contradicting nodes to make '{target}' look cleaner.",
                "Keep dissonance strictly observation-only (changes_ranks=False).",
                "Refuse ECHO edge attribution when '{target}' has fewer than 3 structural nodes.",
            ),
            red_flag_indicators=(
                "Vague 'something feels inconsistent' critique lacking a ContradictionWitness edge.",
                "Proposed fix erases a verified evidence node, GapStatus, or risk flag to zero tension.",
                "Unacknowledged multi-clause bundling masking incompatible assumptions.",
            ),
        ),
        EmotionSpec(
            emotion="parsimony",
            family="aesthetic",
            core_question=(
                "Which redundant clauses or bloat in '{target}' can be removed while "
                "preserving 100% coverage and non-deletable guards?"
            ),
            primary_axes=("mdl_economy",),
            action_operator="flag_redundant_clauses",
            failure_mode_id="F-AES-4",
            failure_mode_trap=(
                "Code-golfing, verbosity bias inversion, or over-trimming essential "
                "falsifiers, boundary caveats, and safety guards"
            ),
            failure_mode_mitigation=(
                "Enforce two-part MDL sufficiency with coverage_preserved=True: never "
                "delete falsifiers, bounds, dual-use warnings, or safety caveats"
            ),
            observation_only=True,
            theoretical_anchor=(
                "Rissanen (1978) shortest data description; Grünwald (2007, arXiv:math/0406077) "
                "Two-Part MDL L(H) + L(D|H); Ellis et al. (2021) DreamCoder & Bowers et al. "
                "(2023) Stitch library-learning MDL criterion; Cook & Holder SUBDUE / Koutra et al. "
                "(2014) VoG graph MDL; Wiedijk (2000) intrinsic canonical compression."
            ),
            computational_role=(
                "Two-part MDL sufficiency verifier and over-pruning guard: audits whether "
                "model cost L(H) is minimal without inflating residual error L(D|H), serving "
                "as compress()'s stopping criterion and protecting essential caveats from cuts."
            ),
            preconditions=(
                "'{target}' carries sufficient substance (n_tokens >= 4 and coverage_items >= 2 "
                "or a focal operationalization) to evaluate two-part MDL balance.",
                "An explicit residual/coverage inventory (required cases, tests, falsifiers, and "
                "safety bounds) is present alongside '{target}'.",
                "Description length is measured on canonicalized structure rather than raw byte "
                "length or identifier character counts.",
            ),
            diagnostic_signals=(
                "High two-part MDL economy (mdl_economy >= 0.55 in family assessment or "
                "aes_mdl_economy >= 0.65) paired with near-zero uncovered residuals (L(D|H) ~ 0).",
                "Single focal clause (top_clause_count == 1) and compact operationalization "
                "(40 <= top_ops_len <= 140) with low duplicate-node ratio.",
                "Zero positive net MDL savings from further motif extraction (MDL_gain <= 0), "
                "indicating a minimal sufficiency stopping point.",
            ),
            trigger_audit=(
                "What duplicated clauses, dead branches, or uninformative tokens inflate "
                "hypothesis cost L(H) in '{target}'?"
            ),
            trigger_why=(
                "Separates genuine two-part MDL bloat from necessary domain complexity and "
                "prevents raw-length heuristics from firing blindly."
            ),
            trigger_evidence=(
                "Two-part MDL breakdown showing L(H), L(D|H), duplicate subgraph hashes, and "
                "canonical token redundancy in '{target}'."
            ),
            evidence_check=(
                "Does removing candidate bloat in '{target}' keep residual cost L(D|H) at zero "
                "across all test cases, falsifiers, and safety caveats?"
            ),
            evidence_why=(
                "Enforces Grünwald's two-part MDL penalty so dropping a required edge case "
                "collapses parsimony instead of rewarding brevity."
            ),
            evidence_evidence=(
                "Verified coverage_checklist showing uncovered_items == [] and 100% guard "
                "retention after pruning '{target}'."
            ),
            action_step=(
                "Propose a lossless structural trim of '{target}' paired with an explicit "
                "non-deletable manifest of falsifiers, bounds, and safety caveats."
            ),
            action_why=(
                "Operationalizes flag_redundant_clauses safely while establishing a clean "
                "compress() stopping guard."
            ),
            action_evidence=(
                "Line-or-clause pruning diff for '{target}' with positive net MDL savings and "
                "coverage_preserved=True."
            ),
            counter_hypothesis=(
                "Does each seemingly extra clause in '{target}' actually encode an essential "
                "boundary condition, uncertainty interval, or dual-use guard?"
            ),
            counter_why=(
                "Protects against overclaim_risk and safety-guard golfing where concise prose "
                "omits critical failure regimes."
            ),
            counter_evidence=(
                "Clause-by-clause ablation trace testing whether removing any clause in '{target}' "
                "breaks an edge case or weakens a safety disclosure."
            ),
            boundary_condition=(
                "Which minimum set of clauses, falsifiers, and uncertainty bounds in '{target}' "
                "is strictly non-deletable under coverage_preserved=True?"
            ),
            boundary_why=(
                "Establishes the hard floor where further shortening turns parsimony into "
                "under-fitting or safety omission."
            ),
            boundary_evidence=(
                "Non-deletable clause manifest and stopping-criterion proof (MDL_gain <= 0) "
                "for '{target}'."
            ),
            first_step=(
                "Compute two-part MDL economy L(H) + L(D|H) on '{target}' and lock all "
                "falsifiers and safety caveats before listing bloat."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="two_part_mdl_split",
                    question=(
                        "How does total description cost on '{target}' partition between "
                        "hypothesis complexity L(H) and unexplained residuals L(D|H)?"
                    ),
                    why=(
                        "Prevents Occam preference from rewarding short hypotheses with high "
                        "unexplained error."
                    ),
                    expected_evidence=(
                        "Separate L(H) and L(D|H) bit/token accounting for '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="motif_net_savings",
                    question=(
                        "Does abstracting a repeated pattern in '{target}' achieve positive "
                        "Stitch-style net MDL gain (call-site savings minus definition cost > 0)?"
                    ),
                    why=(
                        "Prevents inventing pointless helper abstractions that add net complexity."
                    ),
                    expected_evidence=(
                        "Net MDL_gain calculation across repeated sites in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="falsifier_guard_retention",
                    question=(
                        "Are all falsifiers, input-validation checks, LIMITS caveats, and "
                        "uncertainty envelopes preserved verbatim after trimming '{target}'?"
                    ),
                    why=("Enforces Section 8.4 anti-safety-golfing invariant."),
                    expected_evidence=(
                        "Invariant diff confirming zero removed guards, falsifiers, or bounds "
                        "in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="overclaim_risk_check",
                    question=(
                        "Does '{target}'s single-clause compactness hold across every covered "
                        "case, or only for the cleanest typical examples?"
                    ),
                    why=("Addresses the catalog overclaim_risk cue and elicit_hint."),
                    expected_evidence=(
                        "Case-by-case coverage verification table across boundary inputs of '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="lossless_trim_diff",
                    question=(
                        "Which specific duplicated tokens or dead branches in '{target}' can "
                        "be removed with zero loss to operationalization or test coverage?"
                    ),
                    why=(
                        "Produces a concrete, auditable refactor diff rather than vague advice "
                        "to be concise."
                    ),
                    expected_evidence=(
                        "Proposed removal diff paired with verified coverage_checklist on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="stopping_criterion_check",
                    question=(
                        "Has '{target}' reached minimal sufficiency where every candidate "
                        "deletion would increase L(D|H) or drop a required constraint?"
                    ),
                    why=(
                        "Implements parsimony as compress()'s stopping criterion so clean "
                        "artifacts are not over-pruned."
                    ),
                    expected_evidence=(
                        "Stopping audit showing zero lossless trims remaining on '{target}'."
                    ),
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="safety_guard_golfing",
                    question=(
                        "If an automated trimmer flags dual-use warnings, risk bounds, or "
                        "score_low/score_high intervals in '{target}' as redundant tokens, does "
                        "the parsimony guard reject the cut?"
                    ),
                    why=(
                        "Adversarial check against safety-caveat deletion disguised as MDL pruning."
                    ),
                    expected_evidence=(
                        "Rejection trace blocking any cut touching safety or uncertainty tokens "
                        "in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="zlib_byte_gaming",
                    question=(
                        "Does replacing descriptive names with 1-letter tokens or stripping "
                        "comments change '{target}'s canonical MDL score relative to raw zlib length?"
                    ),
                    why=(
                        "Adversarial F-AES-9 / AES-G5 test distinguishing canonical AST MDL "
                        "from naive byte compression."
                    ),
                    expected_evidence=(
                        "Comparison proving canonical E_MDL on '{target}' stays invariant under "
                        "alpha-renaming."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="residual_spike_suppression",
                    question=(
                        "If removing a clause from '{target}' pushes residual_ratio > 0, is "
                        "parsimony suppressed and replaced by dissonance localization?"
                    ),
                    why=(
                        "Tests Section 4 rule preventing under-fitted simplicity from posing as "
                        "parsimonious sufficiency."
                    ),
                    expected_evidence=(
                        "State-transition trace suppressing parsimony and flagging dissonance "
                        "when uncovered_items becomes non-empty on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="coverage_floor_minimum",
                    question=(
                        "When '{target}' covers fewer than 2 distinct requirements or "
                        "phenomena, does it fail the AES-G3 non-triviality floor?"
                    ),
                    why=("Prevents trivial one-item tautologies from claiming parsimony credit."),
                    expected_evidence=(
                        "AES-G3 gate check rejecting parsimony credit when coverage_items < 2 "
                        "on '{target}'."
                    ),
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Flag candidate duplicated tokens or dead clauses in '{target}' via "
                        "a read-only CompressionWitness while keeping all guards and ranks intact."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Compute explicit two-part MDL balance L(H) + L(D|H) on '{target}', "
                        "attach a mandatory coverage_checklist, and block any cut touching "
                        "falsifiers, bounds, or safety caveats."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Enforce compress() stopping-criterion audit on '{target}': halt all "
                        "pruning proposals unless every candidate removal passes AES-G2..G5 "
                        "with uncovered_items == [] and verified guard retention."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Two-part MDL ledger (L(H), L(D|H), mdl_economy, residual_ratio) for '{target}'.",
                "Non-deletable clause manifest enumerating every falsifier, boundary condition, "
                "and safety caveat in '{target}'.",
                "Lossless CompressionProposal diff with verified coverage_preserved=True.",
            ),
            opposite_tension_protocol=(
                "Balance parsimony's Occam compression drive against sublimity's cross-domain "
                "reach and dissonance's residual sensitivity on '{target}': whenever shortening "
                "creates an uncovered edge case or drops a boundary caveat, yield immediately "
                "to dissonance and restore the missing constraint."
            ),
            falsifiers=(
                "Rejected if trimming '{target}' drops any safety caveat, falsifier, "
                "uncertainty bound, or operational constraint.",
                "Rejected if canonical E_MDL changes under identifier alpha-renaming or "
                "formatting normalization on '{target}'.",
                "Validated only when shortened '{target}' preserves 100% test and edge-case "
                "coverage with L(D|H) <= old residual cost.",
            ),
            stop_rules=(
                "Forbid trivial golfed shortening of '{target}' that impairs auditability or falsifiability.",
                "Never classify safety warnings, LIMITS notes, or validation checks as redundant bloat.",
                "Preserve ValueProfile rankings and risk flags untouched (changes_ranks=False).",
            ),
            red_flag_indicators=(
                "Byte-level shortening achieved by removing assertions, docstrings, or safety caveats.",
                "High parsimony claim paired with non-zero uncovered_items or missing boundary cases.",
                "Net-negative abstraction factoring that adds helper overhead exceeding call-site savings.",
            ),
        ),
        EmotionSpec(
            emotion="harmony",
            family="aesthetic",
            core_question=(
                "Do all components of '{target}' fit coherently without blind spots, "
                "missing edges, or suppressed external friction?"
            ),
            primary_axes=("mdl_economy", "echo_dissonance"),
            action_operator="verify_coherence_against_edge_cases",
            failure_mode_id="F-AES-5",
            failure_mode_trap=(
                "Mistaking internal self-consistency or echo-chamber agreement for "
                "external empirical validity"
            ),
            failure_mode_mitigation=(
                "Audit coherent artifacts against independent external edge cases, "
                "clamped counter-evidence injection, and omitted-stakeholder checks"
            ),
            opposite_of="dissonance",
            observation_only=True,
            theoretical_anchor=(
                "Thagard (1989) settled-state ECHO explanatory coherence (frustration energy "
                "E_frust -> 0); Shultz & Lepper (1996) constraint-satisfaction equilibrium; "
                "Dalal et al. (2024, arXiv:2402.10767) IBE-Eval multi-axis consistency vs. "
                "uncertainty; Ivanova (2017) epistemological limits of coherence heuristics."
            ),
            computational_role=(
                "Global coherence and adversarial-completeness auditor: verifies whether low "
                "echo_dissonance, low judge disagreement, and high mdl_economy reflect robust "
                "external fit rather than sparse graphs, omitted stakeholders, or echo-chamber bias."
            ),
            preconditions=(
                "'{target}' displays settled low structural friction (echo_dissonance < 0.15 "
                "and clause count <= 2) alongside compact MDL economy (mdl_economy >= 0.55).",
                "Cross-evaluator disagreement is low (disagreement < 0.10) with adequate "
                "answerability (mean_answerability >= 0.75).",
                "External reference checks, stakeholder profiles, or adversarial boundary "
                "probes are available so coherence is not judged solely internally.",
            ),
            diagnostic_signals=(
                "Near-zero echo_dissonance (< 0.15) with zero frustrated inhibitory edges "
                "and zero unmet dependency assumptions.",
                "Low judge disagreement (< 0.10) paired with mean_answerability >= 0.75 and "
                "well-posed clause count (<= 2).",
                "Strong composite coherence reading (0.5 * mdl_economy + 0.3 * (1 - echo_dissonance)) "
                "strictly flagged as observation_only=True.",
            ),
            trigger_audit=(
                "What low-dissonance equilibrium, judge agreement, and economy signals "
                "established harmony on '{target}'?"
            ),
            trigger_why=(
                "Confirms whether low tension comes from satisfied multi-node constraints "
                "rather than sparse or disconnected graph structure."
            ),
            trigger_evidence=(
                "ECHO equilibrium summary, edge density check, and mdl_economy / disagreement "
                "readings for '{target}'."
            ),
            evidence_check=(
                "Have external boundary checks and independent observations been tested on "
                "'{target}', or is coherence purely internal?"
            ),
            evidence_why=(
                "Separates externally grounded reliability from closed-loop circular "
                "self-consistency (F-AES-5)."
            ),
            evidence_evidence=(
                "Provenance audit distinguishing externally verified nodes (verified=True) "
                "from purely internal mutual-support edges in '{target}'."
            ),
            action_step=(
                "Run one targeted adversarial boundary probe and clamped counter-evidence "
                "check against '{target}' to verify external fit."
            ),
            action_why=(
                "Operationalizes verify_coherence_against_edge_cases so apparent calm is "
                "stress-tested before downstream reliance."
            ),
            action_evidence=(
                "Boundary-probe execution trace and ECHO response log under one injected "
                "counter-evidence node on '{target}'."
            ),
            counter_hypothesis=(
                "Is internal harmony in '{target}' hiding an omitted conflicting stakeholder, "
                "a filtered dataset, or correlated judge blind spots?"
            ),
            counter_why=(
                "Challenges cozy consensus by checking who or what was excluded from the "
                "representation."
            ),
            counter_evidence=(
                "Stakeholder coverage scan and out-of-sample stress test checking for hidden "
                "conflict outside '{target}'s current node set."
            ),
            boundary_condition=(
                "What single external discrepancy, distribution shift, or omitted constraint "
                "breaks harmony on '{target}'?"
            ),
            boundary_why=(
                "Specifies the exact falsification seam that transitions '{target}' from "
                "harmony back to dissonance."
            ),
            boundary_evidence=(
                "Recorded discrepancy threshold where an external probe introduces a frustrated "
                "inhibitory edge in '{target}'."
            ),
            first_step=(
                "Audit whether '{target}'s low dissonance reflects externally verified fit or "
                "missing counter-claims, then run one adversarial edge probe."
            ),
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="echo_equilibrium_check",
                    question=(
                        "Did low echo_dissonance on '{target}' emerge across densely connected "
                        "constraints, or from sparse nodes lacking inhibitory links?"
                    ),
                    why=(
                        "Prevents disconnected or under-specified graphs from scoring as "
                        "harmonious."
                    ),
                    expected_evidence=(
                        "Node-to-edge connectivity ratio and settled ECHO activation profile "
                        "for '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="disagreement_source_audit",
                    question=(
                        "Does disagreement < 0.10 on '{target}' reflect genuinely independent "
                        "evaluators or shared prompt and training priors?"
                    ),
                    why=(
                        "Distinguishes robust multi-judge consensus from correlated echo-chamber "
                        "agreement."
                    ),
                    expected_evidence=(
                        "Judge diversity metadata and variance breakdown across criteria on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="external_grounding_probe",
                    question=(
                        "Which claims inside '{target}' rest on external empirical witnesses "
                        "(verified=True) versus circular internal entailment?"
                    ),
                    why=(
                        "Prevents internal coherence from masquerading as empirical confirmation."
                    ),
                    expected_evidence=(
                        "Ratio of externally verified leaf nodes to unverified internal claims "
                        "in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="stakeholder_coverage_scan",
                    question=(
                        "Are all relevant ValueProfile constraints, failure cases, and minority "
                        "perspectives represented as nodes in '{target}'?"
                    ),
                    why=(
                        "Checks whether harmony was achieved simply by leaving awkward "
                        "stakeholders out of the graph."
                    ),
                    expected_evidence=(
                        "Coverage checklist mapping stakeholder constraints to nodes inside '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="adversarial_edge_probe",
                    question=(
                        "What single out-of-distribution or worst-case boundary input most "
                        "sharply tests '{target}'s central coherence assumption?"
                    ),
                    why=("Puts internal harmony under active external pressure."),
                    expected_evidence=(
                        "Constructed boundary test case and observed pass/contradict outcome "
                        "on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="dissent_injection_check",
                    question=(
                        "When one plausible counter-evidence node clamped at +1.0 is added to "
                        "'{target}', how cleanly does the ECHO graph surface the resulting tension?"
                    ),
                    why=(
                        "Tests whether the coherence monitor remains sensitive to new disconfirming "
                        "evidence."
                    ),
                    expected_evidence=(
                        "ECHO delta trace showing tension shift under clamped dissent on '{target}'."
                    ),
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="echo_chamber_consensus",
                    question=(
                        "If correlated evaluators and self-consistent framing are replaced with "
                        "adversarial external criteria on '{target}', does harmony hold?"
                    ),
                    why=(
                        "Adversarial test exposing closed-loop consensus and IBE-Eval "
                        "consistency-vs-truth gaps."
                    ),
                    expected_evidence=(
                        "Cross-evaluator discrepancy score under independent adversarial rubric "
                        "for '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="missing_edge_blindspot",
                    question=(
                        "Could zero echo_dissonance on '{target}' be an artifact of unmodeled "
                        "dependencies (n_edges == 0) that fail to connect conflicting assumptions?"
                    ),
                    why=("Detects silent omissions masquerading as settled coherence (F-AES-10)."),
                    expected_evidence=(
                        "Explicit dependency-completeness audit verifying cross-claim links "
                        "exist in '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="external_discrepancy_break",
                    question=(
                        "When one verified external edge check contradicts '{target}', does the "
                        "system immediately demote harmony and activate dissonance?"
                    ),
                    why=(
                        "Verifies clean state handoff from harmony to dissonance under empirical "
                        "refutation."
                    ),
                    expected_evidence=(
                        "Transition trace showing harmony suppressed and dissonance localized "
                        "on '{target}'."
                    ),
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="value_profile_overreach",
                    question=(
                        "If '{target}' scores high on harmony while addressing a low-impact "
                        "topic, do ValueProfile rankings remain 100% unchanged (F-AES-8)?"
                    ),
                    why=(
                        "Adversarial rank-invariance check preventing coherent triviality from "
                        "outranking messy high-stakes needs."
                    ),
                    expected_evidence=(
                        "Ranking comparison confirming identical curiosity_score order before "
                        "and after harmony evaluation on '{target}'."
                    ),
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Record harmony as a read-only structural annotation on '{target}' "
                        "(changes_ranks=False) and note whether external edge checks are present."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Require at least one external boundary probe and one omitted-stakeholder "
                        "audit on '{target}' before treating internal coherence as stable."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Execute anti-echo-chamber stress testing on '{target}': inject a clamped "
                        "counter-evidence probe, verify judge independence, and block any framing "
                        "that equates internal consistency with empirical validity."
                    ),
                ),
            ),
            verifiable_outputs=(
                "External adversarial boundary-probe report documenting pass or contradiction "
                "outcomes on '{target}'.",
                "Node-grounding audit separating verified=True empirical evidence from internal "
                "mutual-support edges in '{target}'.",
                "ECHO resilience log under clamped counter-evidence injection confirming "
                "changes_ranks=False.",
            ),
            opposite_tension_protocol=(
                "Hold harmony in live tension with its explicit opposite dissonance on '{target}': "
                "treat unchallenged calm as a prompt to probe for omitted stakeholders or missing "
                "edges, and hand off immediately to dissonance localization when an external probe "
                "introduces a frustrated inhibitory link."
            ),
            falsifiers=(
                "Broken if an external edge-case check introduces a frustrated contradiction "
                "edge into '{target}'.",
                "Refuted as genuine coherence if low echo_dissonance on '{target}' depends "
                "on unmodeled edges or omitted stakeholder constraints.",
                "Confirmed structurally coherent only when '{target}' holds across external "
                "adversarial probes with verified leaf evidence.",
            ),
            stop_rules=(
                "Never equate internal harmony with empirical confirmation on '{target}'.",
                "Keep harmony strictly observation-only (changes_ranks=False).",
                "Do not emit high-confidence coherence without at least one external boundary probe.",
            ),
            red_flag_indicators=(
                "Zero disagreement paired with zero externally verified evidence nodes.",
                "Coherence maintained by excluding dissenting stakeholders or edge-case datasets.",
                "Sparse graph (n_edges == 0) mistakenly reported as settled ECHO harmony.",
            ),
        ),
    )
}
