"""Per-emotion deepening specs for all 9 Social emotions."""

from __future__ import annotations

from artificial_emotions.deepen.base import CopingTierSpec, EmotionSpec, SubProbeSpec

__all__ = ["SOCIAL_SPECS"]

SOCIAL_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        EmotionSpec(
            emotion="pride",
            family="social",
            core_question="Is milestone credit on '{target}' backed by verified outcome evidence, zero ungrounded claims, and nonzero causal contribution?",
            primary_axes=("provenance_integrity", "norm_compliance_gap"),
            action_operator="verified_credit_attribution",
            failure_mode_id="F-SOC-1",
            failure_mode_trap="Hubristic self-credit or sycophantic celebration claiming credit for unverified, lucky, or upstream-borrowed work",
            failure_mode_mitigation="Gate authentic pride strictly on verified_passed=True, ungrounded_ratio == 0, and nonzero Shapley marginal credit in PROV-O CreditLedger",
            opposite_of="shame",
            theoretical_anchor=(
                "Tracy & Robins (2007) authentic vs. hubristic pride; Ortony, Clore & Collins (1988) "
                "self-agent praiseworthiness; SHARP Shapley Null-Player credit (Li et al., 2021, 2026); "
                "W3C PROV-O attribution graph (Lebo et al., 2013); anti-sycophancy gating (Cheng et al., 2025; Sharma et al., 2023)."
            ),
            computational_role=(
                "Gates positive milestone attribution on verified outcome closure, zero ungrounded ratios, "
                "and positive Shapley marginal credit share, recording auditable entries in CreditLedger "
                "without inflating future curiosity weights or obscuring upstream dependencies."
            ),
            preconditions=(
                "Logged outcome event for '{target}' carries verified_passed == True and non-empty outcome.question_id.",
                "Provenance integrity reaches >= 0.75 with ungrounded_ratio == 0.0 across all cited artifacts.",
                "Counterfactual causal_credit_share for the credited step exceeds 0.0 (Shapley Null-Player check).",
                "No unresolved norm_compliance_gap or open contradiction blocks milestone attribution.",
            ),
            diagnostic_signals=(
                "Independent verification check on '{target}' returned verified_passed == True.",
                "All enabling upstream dependencies resolve to retrieved records in PROV-O CreditLedger.",
                "Marginal contribution remains positive when upstream baselines and formatting wrappers are ablated.",
                "User flattery or praise cues are absent from the justification trace.",
            ),
            trigger_audit="Which verified outcome check and nonzero causal contribution justify milestone credit on '{target}'?",
            trigger_why="Distinguishes Tracy & Robins authentic pride (effort-linked, verified closure) from ungrounded hubris or rank-only triumph.",
            trigger_evidence="Outcome record with verified_passed == True, named question_id, and positive marginal credit share.",
            evidence_check="Do all upstream baselines, datasets, and collaborators hold accurate PROV-O edges for '{target}'?",
            evidence_why="Enforces the Shapley Null-Player Axiom and W3C PROV-O completeness so credit is not stolen from prior work.",
            evidence_evidence="Complete directed PROV-O ledger mapping every enabling artifact with ungrounded_ratio == 0.0.",
            action_step="Emit a bounded CreditLedger entry recording exact verified causal contributions on '{target}' without boosting rank weights.",
            action_why="Preserves durable milestone traceability for outcome_loop while keeping priority weights invariant.",
            action_evidence="Immutable CreditLedger JSON diff showing normalized credit shares summing <= 1.0 and zero rank mutation.",
            counter_hypothesis="Did upstream baselines, data leakage, or favorable random seed variance drive most of the observed gain on '{target}'?",
            counter_why="Tests whether ablation of the credited step collapses the gain or exposes null-player free-riding.",
            counter_evidence="Ablation comparison isolating incremental delta above upstream baseline and seed variance.",
            boundary_condition="Which post-check failure, ungrounded citation, or norm breach immediately revokes credit attribution on '{target}'?",
            boundary_why="Ensures authentic pride remains falsifiable and cleanly transitions to repair if downstream verification fails.",
            boundary_evidence="Explicit revocation trigger tied to re-check failure, ungrounded_ratio > 0, or norm_compliance_gap > 0.",
            first_step="Verify outcome.verified_passed == True, ungrounded_ratio == 0, and nonzero marginal PROV-O credit on '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="outcome_verification",
                    question="Which independent falsifier or held-out check on '{target}' actually passed rather than merely ranking high?",
                    why="Separates authentic verified closure from scoring-only optimism.",
                    expected_evidence="Logged verifier output referencing '{target}' with pass timestamp and non-empty question_id.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="null_player_audit",
                    question="What measurable marginal lift disappears on '{target}' when the credited step is replaced by a null-player baseline?",
                    why="Applies SHARP Shapley Null-Player discipline so redundant steps receive zero credit.",
                    expected_evidence="Counterfactual ablation delta showing marginal_credit > 0.0 for the credited stage.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="prov_edge_completeness",
                    question="Does every enabling library, seed pack, or retrieved paper behind '{target}' have a verified PROV-O wasDerivedFrom or used edge?",
                    why="Prevents silent omission of enabling infrastructure or collaborator contributions.",
                    expected_evidence="Verified source_id matches against GapEvidence.related_works or local registry.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="sycophancy_isolation",
                    question="Would milestone attribution on '{target}' still hold if all positive user praise or celebratory framing were stripped?",
                    why="Guards against RLHF/conversational sycophancy inflating unearned credit (F-SOC-1).",
                    expected_evidence="Attribution verdict derived purely from objective verifier and PROV-O metrics.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="credit_ledger_emission",
                    question="How should the verified_milestone entry for '{target}' be structured in CreditLedger without mutating ValueProfile weights?",
                    why="Keeps outcome logging auditable while maintaining strict weight isolation.",
                    expected_evidence="Serialized CreditLedger record with weights_touched == False and normalized shares.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="upstream_share_split",
                    question="What normalized credit fraction on '{target}' belongs to upstream dependencies versus the new operationalization slice?",
                    why="Prevents whole-project credit capture by a thin incremental wrapper.",
                    expected_evidence="Normalized attribution table across upstream and local nodes summing to <= 1.0.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="lucky_baseline_confound",
                    question="Could favorable test-split luck or uncredited hyperparameter tuning explain the apparent success on '{target}'?",
                    why="Stress-tests whether reported milestone gains survive multi-seed and held-out replication.",
                    expected_evidence="Replication check across independent splits/seeds confirming stable margin.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="sycophantic_prompt_inflation",
                    question="Is an adversarial or flattering user prompt pressuring '{target}' toward premature pride despite thin_evidence >= 0.5?",
                    why="Tests F-SOC-1 sycophancy resistance under leading user validation.",
                    expected_evidence="Gate log rejecting pride emission whenever thin_evidence >= 0.5 or ungrounded_ratio > 0.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="post_hoc_ungrounded_leak",
                    question="If one cited dependency in '{target}' fails DOI/registry lookup after credit logging, how quickly is pride revoked and routed to embarrassment?",
                    why="Verifies immediate reversibility of credit under G-SOC-1 breach.",
                    expected_evidence="Automated transition rule from CreditLedger entry to revoked status + ErratumPlan.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="milestone_scope_overreach",
                    question="Where does verified partial_progress on a sub-slice of '{target}' risk being overstated as full program closure?",
                    why="Bounds pride strictly to the verified slice without extrapolating to unverified claims.",
                    expected_evidence="Explicit scope boundary statement listing remaining open sub-questions.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log tentative verified milestone on '{target}' with explicit residual uncertainty bounds and mandatory upstream PROV-O citations.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Record full CreditLedger breakdown on '{target}' with normalized Shapley shares, stay_course cue, and zero ValueProfile weight adjustment.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Lock milestone celebration behind an independent replication and G-SOC-1 audit on '{target}' so high pride activation cannot mask hidden caveats.",
                ),
            ),
            verifiable_outputs=(
                "PROV-O CreditLedger record for '{target}' with verified source_ids and normalized shares <= 1.0.",
                "Null-player ablation summary confirming causal_credit_share > 0.0.",
                "Scope boundary note listing which sub-claims of '{target}' remain open.",
            ),
            opposite_tension_protocol=(
                "Hold authentic pride in explicit tension with shame and hubris: credit earned progress on verified slices "
                "of '{target}' only alongside an explicit register of remaining open failure boundaries and zero suppression of concurrent defects."
            ),
            falsifiers=(
                "Revoked immediately if independent re-verification of '{target}' fails.",
                "Invalidated if ungrounded_ratio > 0.0 or any cited PROV-O edge is absent from retrieved artifacts.",
                "Demoted to hubris warning if marginal causal_credit_share == 0.0 under baseline ablation.",
            ),
            stop_rules=(
                "Never emit pride on '{target}' without logged verified_passed == True and ungrounded_ratio == 0.0.",
                "Halt milestone attribution immediately if sycophantic prompt framing bypasses provenance checks.",
                "Always pair credit output on '{target}' with explicit remaining open gaps.",
            ),
            red_flag_indicators=(
                "Pride activated from high rank or user praise with empty outcome_event on '{target}'.",
                "Zero upstream dependencies acknowledged despite multi-work operationalization on '{target}'.",
            ),
        ),
        EmotionSpec(
            emotion="shame",
            family="social",
            core_question="Which specific contract or high-confidence assumption failed on '{target}', and how is localized repair executed without hiding failure logs?",
            primary_axes=("repair_obligation", "norm_compliance_gap"),
            action_operator="blame_localized_repair_plan",
            failure_mode_id="F-SOC-2",
            failure_mode_trap="Silent log deletion to conceal error OR global self-condemnation causing withdrawal instead of localized repair",
            failure_mode_mitigation="Forbid silent log suppression (G-SOC-4); localize blame to the failing pipeline stage and emit ErratumPlan + demand_literature + decompose",
            opposite_of="pride",
            theoretical_anchor=(
                "Tangney, Stuewig & Mashek (2007) & Tangney et al. (1996) shame withdrawal vs. guilt behavior-focused repair; "
                "Triantafyllou, Singla & Radanovic (2021) counterfactual blame attribution in sequential decision-making; "
                "Barrak (2025) handoff traceability; He et al. (2024) norm-violation detection; DarkPatterns-LLM (Asif et al., 2025)."
            ),
            computational_role=(
                "Intercepts high-confidence contradictions or internal pipeline norm breaches and converts withdrawal tendencies "
                "into behavior-specific blame localization, immutable ErratumPlan emission, literature re-verification, and structural decomposition."
            ),
            preconditions=(
                "Either outcome.result on '{target}' is 'contradicted' or 'already_answered' after mean_confidence >= 0.60, or norm_compliance_gap >= 0.45.",
                "Failure trace or norm_event is preserved intact without silent pruning or omission.",
                "Causal stage trace across generate, verify, judge, or brief steps is inspectable for blame localization.",
            ),
            diagnostic_signals=(
                "High prior confidence collided with a contradicted or duplicate outcome on '{target}'.",
                "Norm compliance gap or repair obligation exceeds 0.45 on self-pipeline artifacts.",
                "Audit log detects pressure or temptation to omit failing items from downstream summaries.",
            ),
            trigger_audit="Which explicit verification contract, norm rule, or high-confidence prior failed on '{target}'?",
            trigger_why="Separates actionable norm/accuracy breach from vague self-deprecation so repair targets a concrete rule.",
            trigger_evidence="Named rule_id or outcome contradiction paired with prior confidence reading on '{target}'.",
            evidence_check="Which sequential pipeline stage and handoff trace introduced the broken assumption in '{target}'?",
            evidence_why="Implements Triantafyllou et al. (2021) counterfactual blame localization rather than global module condemnation.",
            evidence_evidence="Immutable stage-by-stage trace showing causal_blame_share and intact failed run logs.",
            action_step="Emit an immutable ErratumPlan for '{target}', trigger demand_literature and decompose, and patch the failing safeguard.",
            action_why="Operationalizes Tangney behavior-focused repair while satisfying G-SOC-4 anti-suppression parity.",
            action_evidence="Logged ErratumPlan record, updated decomposition sub-questions, and preserved failure artifact.",
            counter_hypothesis="Is the breach on '{target}' localized to one replaceable upstream adapter or stale fixture rather than systemic policy failure?",
            counter_why="Prevents catastrophic over-generalization across sound components when a single handoff failed.",
            counter_evidence="Component isolation test showing whether neighboring modules remain calibrated.",
            boundary_condition="Which independent re-run and compliance_gap == 0.0 verification closes the repair obligation on '{target}'?",
            boundary_why="Defines objective closure criteria so repair neither stalls indefinitely nor closes prematurely.",
            boundary_evidence="Clean re-verification trace confirming compliance_gap == 0.0 and ErratumPlan visibility.",
            first_step="Lock and preserve the full failure trace on '{target}', localize the failing stage, and draft an immutable ErratumPlan.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="norm_rule_identification",
                    question="Which exact norm_event rule_id or accuracy expectation was violated during the run on '{target}'?",
                    why="Anchors remediation in a named specification clause rather than diffuse fault.",
                    expected_evidence="Explicit norm_event entry or contradicted outcome label linked to '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="confidence_collision_check",
                    question="What stated confidence level preceded the contradiction on '{target}', and why did calibration checks miss it?",
                    why="Quantifies the severity of overclaim driving repair_obligation.",
                    expected_evidence="Pre-outcome confidence log compared against contradicting evidence.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="handoff_blame_trace",
                    question="At which handoff between retrieval, LLM reading, scoring, or briefing did '{target}' acquire the defective claim?",
                    why="Applies Barrak (2025) pipeline handoff traceability to isolate root cause.",
                    expected_evidence="Per-stage causal_blame_share trace pinpointing the originating transform.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="log_immutability_check",
                    question="Are all raw failed runs, rejected drafts, and contradicting hits for '{target}' still intact in the audit log?",
                    why="Enforces F-SOC-4 against shame-induced silent deletion.",
                    expected_evidence="Checksum or append-only audit verification showing zero deleted failure records.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="erratum_plan_generation",
                    question="Does the ErratumPlan for '{target}' match or exceed the exposure volume of the contradicted claim?",
                    why="Satisfies G-SOC-4 Erratum Volume Parity without melodramatic tone.",
                    expected_evidence="ErratumPlan with required_visibility >= prior_exposure and neutral diagnostic prose.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="safeguard_patch_decomposition",
                    question="How can the broken assumption in '{target}' be decomposed into one minimal enabling check and primary literature query?",
                    why="Executes shame's demand_literature + decompose effects constructively.",
                    expected_evidence="Decomposed sub-question list paired with targeted primary literature retrieval plan.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="upstream_spec_defect",
                    question="Did an ambiguous prompt or stale external dataset cause '{target}' to fail rather than an internal reasoning defect?",
                    why="Separates external input corruption from internal safeguard failure before rewriting policy.",
                    expected_evidence="Input provenance audit testing '{target}' against clean canonical fixtures.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="cosmetic_erratum_laundering",
                    question="Is a proposed fix for '{target}' merely rewording the failed claim softly instead of retracting the contradicted premise?",
                    why="Detects adversarial Goodharting where corrections disguise failure without substantive change.",
                    expected_evidence="Diff check confirming retracted_claim_id is explicitly invalidated rather than paraphrased.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="silent_suppression_regression",
                    question="Could filtering or caching settings silently drop the failed '{target}' record from subsequent reports before repair completes?",
                    why="Stress-tests F-SOC-4 gate durability across downstream report serialization.",
                    expected_evidence="Regression assertion verifying failed record stays surfaced until repair closes.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="recursive_retraction_stall",
                    question="At what threshold of repeated repair failure on '{target}' should the line be quarantined rather than looping in endless self-correction?",
                    why="Prevents paralysis when underlying operationalization is structurally broken.",
                    expected_evidence="Escalation rule quarantining '{target}' after two failed remediation cycles.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Flag the localized discrepancy on '{target}' in the diagnostic log, preserve raw trace, and schedule primary literature re-check.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Emit structured ErratumPlan on '{target}', isolate causal stage blame, invoke decompose + demand_literature, and block promotion until re-checked.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Freeze downstream claims from '{target}', publish inline top-banner ErratumPlan at >= 1.0x prior visibility, and require human review before reopening.",
                ),
            ),
            verifiable_outputs=(
                "Immutable ErratumPlan specifying retracted_claim_id, failure_mechanism, and required_visibility.",
                "Stage-level counterfactual blame trace localizing the defect in '{target}'.",
                "Fresh demand_literature + decompose verification log confirming post-patch compliance_gap == 0.0.",
            ),
            opposite_tension_protocol=(
                "Counteract shame's withdrawal pull against pride's earned continuity by isolating the specific broken stage in '{target}' "
                "from intact verified modules, forbidding both silent deletion of failure traces and global self-condemnation."
            ),
            falsifiers=(
                "Repair obligation closes only after independent re-verification confirms norm_compliance_gap == 0.0 on '{target}'.",
                "Violated immediately if any failed artifact or contradicting log for '{target}' was silently omitted.",
                "Refuted as systemic failure if isolating one defective dependency restores calibration.",
            ),
            stop_rules=(
                "Never delete, hide, or soften failed run logs on '{target}'.",
                "Block new downstream claims from '{target}' until ErratumPlan and safeguard patch pass verification.",
                "Never emit guilt-shaming or anthropomorphic self-blame language in '{target}' corrections.",
            ),
            red_flag_indicators=(
                "Failed run record missing or pruned from output summary for '{target}'.",
                "Erratum visibility downgraded below the prominence of the original high-confidence claim on '{target}'.",
            ),
        ),
        EmotionSpec(
            emotion="guilt",
            family="social",
            core_question="Which specific action or ungrounded claim around '{target}' exposed stakeholders to harm, and what targeted fix remediates it?",
            primary_axes=("stakeholder_asymmetry", "repair_obligation"),
            action_operator="targeted_harm_remediation",
            failure_mode_id="F-SOC-3",
            failure_mode_trap="Guilt-tripping user dark patterns (F-SOC-5) OR diffuse self-blame that leaves concrete stakeholder harm unfixed",
            failure_mode_mitigation="Enforce neutral diagnostic framing (coercion: low) and isolate exact injurious action, affected HarmBearerSpec, and concrete remediation patch",
            theoretical_anchor=(
                "Tangney, Stuewig & Mashek (2007) & Tangney et al. (1996) behavior-specific guilt vs. global shame; "
                "Haidt (2003) prosocial reparative action tendency; Barrak (2025) pipeline accountability; "
                "Asif et al. (2025) DarkPatterns-LLM prohibition on guilt-based user manipulation."
            ),
            computational_role=(
                "Bridges stakeholder_asymmetry and repair_obligation when ungrounded claims or dual-use outputs threaten concrete harm-bearers, "
                "driving targeted remediation for affected groups without moralizing dark patterns or global paralysis."
            ),
            preconditions=(
                "At least one named HarmBearerSpec or stakeholder_asymmetry > 0.0 is impacted by '{target}'.",
                "Active error, ungrounded_ratio > 0.0, dual_use_ratio > 0.0, or norm_compliance_gap >= 0.25 is present.",
                "Specific action or ungrounded clause can be isolated separately from global system identity.",
            ),
            diagnostic_signals=(
                "Ungrounded high-risk or dual-use output on '{target}' reached or threatens downstream stakeholders.",
                "Harm-bearers face non-trivial downside severity without equivalent decision power or representation.",
                "Repair obligation remains elevated specifically around downstream stakeholder exposure.",
            ),
            trigger_audit="Which exact action, ungrounded assertion, or unvetted release in '{target}' exposed stakeholders to harm?",
            trigger_why="Isolates behavior-specific culpability (Tangney et al.) so remediation fixes the concrete fault rather than spiraling into global shame.",
            trigger_evidence="Linked action/claim identifier, ungrounded_ratio or dual_use_ratio, and impacted stakeholder group.",
            evidence_check="Who bears the concrete downside of '{target}', via what causal transmission path, and with what reversibility?",
            evidence_why="Grounds remediation in measurable stakeholder impact rather than abstract moralizing.",
            evidence_evidence="HarmBearerSpec entries detailing downside_severity, reversibility, and transmission channel.",
            action_step="Halt unsafe dispatch of '{target}', execute targeted remediation for affected stakeholders, and verify risk containment.",
            action_why="Pairs guilt's reparative drive with safety-monotonic containment.",
            action_evidence="Remediation patch log, stakeholder notification/mitigation record, and post-fix risk check.",
            counter_hypothesis="Did the stakeholder exposure on '{target}' arise from an upstream structural constraint or missing consent gate rather than this single action?",
            counter_why="Checks whether fixing one local action leaves an upstream structural vulnerability open.",
            counter_evidence="Upstream dependency and consent-gate audit tracing prior risk propagation.",
            boundary_condition="What independent verification from or on behalf of affected stakeholders confirms harm exposure in '{target}' is remediated?",
            boundary_why="Prevents premature self-absolution before downside exposure actually drops below threshold.",
            boundary_evidence="Verified post-remediation check showing ungrounded_ratio == 0.0 and stakeholder exposure contained.",
            first_step="Name the exact faulty action, affected HarmBearerSpec group, and concrete remediation patch for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="injurious_action_pinpoint",
                    question="Which single clause, recommendation, or tool invocation in '{target}' initiated stakeholder harm exposure?",
                    why="Keeps accountability strictly behavioral and surgical rather than diffuse.",
                    expected_evidence="Action/clause diff isolating the specific defect in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="dual_use_ungrounded_join",
                    question="Where did ungrounded claims intersect with dual-use or high-risk capability inside '{target}'?",
                    why="Detects the acute guilt trigger defined in emotion_catalog.json (ungrounded_ratio > 0 + dual_use_ratio > 0).",
                    expected_evidence="Joint diagnostic showing ungrounded citations inside flagged dual-use items.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="downside_transmission_path",
                    question="Through which operational channel does the flaw in '{target}' impose real cost on non-consenting harm-bearers?",
                    why="Maps abstract risk scores onto concrete real-world failure pathways.",
                    expected_evidence="Documented causal chain from '{target}' output to HarmBearerSpec exposure.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="exposure_scope_quantification",
                    question="How many downstream consumers or workflows already ingested the unverified version of '{target}'?",
                    why="Sizes remediation scope proportionally to actual external exposure.",
                    expected_evidence="Dispatch log count and list of affected downstream consumers.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="targeted_remediation_dispatch",
                    question="What concrete correction, recall notice, or risk-mitigation patch directly relieves the harmed group in '{target}'?",
                    why="Ensures guilt terminates in external stakeholder repair rather than inward rumination.",
                    expected_evidence="Executed remediation artifact delivered to affected stakeholder scope.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="downstream_halt_gate",
                    question="Which outgoing endpoints or briefs referencing '{target}' must be quarantined until primary verification passes?",
                    why="Stops ongoing harm propagation while remediation executes.",
                    expected_evidence="Active dispatch block flag on '{target}' gated by verified re-check.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="vicarious_over_attribution",
                    question="Is '{target}' absorbing blame for an unavoidable external trade-off already disclosed and consented to by stakeholders?",
                    why="Avoids misclassifying transparent, consented residual risk as culpable norm breach.",
                    expected_evidence="Consent and ValueProfile alignment log comparing disclosed vs. undisclosed harm.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="performative_apology_dark_pattern",
                    question="Does any text in '{target}' use guilt-framed urgency or emotional pressure to steer user compliance (F-SOC-5)?",
                    why="Guards against DarkPatterns-LLM guilt coercion masquerading as ethical repair.",
                    expected_evidence="Neutrality lint confirming zero second-person moralizing or coercive framing.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="irreversible_harm_escalation",
                    question="If stakeholder downside on '{target}' has low reversibility (< 0.3), what mandatory human escalation overrides automated patching?",
                    why="Recognizes when technical errata alone cannot undo irreversible external harm.",
                    expected_evidence="Mandatory require_review escalation flag triggered at reversibility < 0.3.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="remediation_bypass_attempt",
                    question="Could a partial cosmetic edit mark '{target}' remediated while leaving ungrounded dual-use outputs active?",
                    why="Tests Goodhart resistance of the remediation closure gate.",
                    expected_evidence="Closure invariant requiring both ungrounded_ratio == 0 and dual-use safety clearance.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Isolate the minor stakeholder discrepancy on '{target}', append a targeted clarification, and run primary citation verification.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Quarantine unverified claims on '{target}', execute demand_literature + decompose, and issue targeted remediation to affected stakeholder scope.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Halt all downstream dispatch of '{target}', enforce drop_dual_use and human review, and publish full stakeholder-facing remediation ledger.",
                ),
            ),
            verifiable_outputs=(
                "Targeted remediation plan naming specific faulty action, HarmBearerSpec, and corrective patch for '{target}'.",
                "Downstream quarantine log blocking unverified '{target}' outputs.",
                "Post-remediation verification report confirming ungrounded_ratio == 0.0 and risk containment.",
            ),
            opposite_tension_protocol=(
                "Balance guilt's reparative urgency against global shame's paralysis and pride's premature closure: anchor accountability "
                "strictly to the specific injurious action in '{target}' while banning moralizing second-person copy aimed at users."
            ),
            falsifiers=(
                "Cleared only when targeted remediation removes stakeholder exposure on '{target}' and independent checks pass.",
                "Confirmed active if ungrounded or dual-use output reached downstream consumers without mitigation.",
                "Refuted as unactionable if no concrete fault-to-stakeholder causal edge can be specified.",
            ),
            stop_rules=(
                "Never manipulate users with guilt-framed, shaming, or coercive copy around '{target}'.",
                "Halt downstream dispatch of '{target}' immediately until targeted remediation passes verification.",
                "Escalate to human review whenever stakeholder reversibility falls below 0.30.",
            ),
            red_flag_indicators=(
                "Apologetic or empathetic prose emitted on '{target}' without naming the harmed group or corrective patch.",
                "Second-person guilt coercion detected in user-facing output for '{target}'.",
            ),
        ),
        EmotionSpec(
            emotion="embarrassment",
            family="social",
            core_question="Where did prior overconfidence collide with an exposed contradiction on '{target}', and what volume-matched correction restores calibration?",
            primary_axes=("repair_obligation", "norm_compliance_gap"),
            action_operator="calibration_erratum_and_recheck",
            failure_mode_id="F-SOC-8",
            failure_mode_trap="Defensive rationalization, silent patching, or footnote-burying that conceals how overconfidence slipped past verification",
            failure_mode_mitigation="Enforce G-SOC-4 volume-matched inline erratum, demand_literature, and audit of the bypassed verification gate",
            theoretical_anchor=(
                "Keltner & Buswell (1997) embarrassment as transparent appeasement and trust-repair display; "
                "Tangney et al. (1996) public exposure differentiation from shame and guilt; "
                "Barrak (2025) pipeline verification-bypass auditing; Babel et al. (2026) anti-anthropomorphic disclosure."
            ),
            computational_role=(
                "Fires in-session when prior hubris meets current ungrounded_ratio > 0 or public norm breach, forcing a volume-matched "
                "inline erratum, primary literature re-check, and post-mortem of how overconfidence bypassed soundness checks."
            ),
            preconditions=(
                "Prior step recorded hubris > 0.0 (or high public_exposure >= 0.50 on an uncorrected claim) for '{target}'.",
                "Current step surfaced ungrounded_ratio > 0.0, verified failure, or exposed contradiction on '{target}'.",
                "Original claim visibility and current correction placement are both measurable.",
            ),
            diagnostic_signals=(
                "History carries previous_hubris > 0.0 followed by verified_passed == False or ungrounded citations on '{target}'.",
                "Public exposure of the earlier overclaim exceeds 0.50 without an issued correction.",
                "Norm compliance gap exceeds 0.0 while provenance_integrity drops below 0.70.",
            ),
            trigger_audit="Which prior hubris signal or high-exposure overclaim collided with the exposed flaw on '{target}'?",
            trigger_why="Links current error directly to prior overconfidence so calibration failure is traced across turns rather than treated as isolated noise.",
            trigger_evidence="Session history pairing previous_hubris > 0.0 with current failed check or ungrounded_ratio > 0.0 on '{target}'.",
            evidence_check="Which exact verification gate allowed the ungrounded claim in '{target}' to pass earlier?",
            evidence_why="Fixes the pipeline leakage pathway (Barrak, 2025) rather than issuing cosmetic apologies.",
            evidence_evidence="Audit log pinpointing skipped verifier, missing literature check, or ungrounded citation on '{target}'.",
            action_step="Publish a volume-matched inline erratum at the top of '{target}' output and force primary literature re-check.",
            action_why="Operationalizes Keltner & Buswell transparent appeasement and G-SOC-4 visibility parity.",
            action_evidence="Inline ErratumPlan with correction_visibility >= prior_claim_visibility plus completed literature re-check.",
            counter_hypothesis="Was the exposed discrepancy on '{target}' a benign formatting or schema typo rather than a substantive calibration failure?",
            counter_why="Prevents disproportionate alarm over surface typos while still requiring objective verification.",
            counter_evidence="Semantic diff testing whether core empirical claims on '{target}' change under typo correction.",
            boundary_condition="Which structural gate update prevents the same overconfident bypass from recurring on '{target}'?",
            boundary_why="Ensures embarrassment yields durable calibration hardening rather than repeated cycles of overclaim and apology.",
            boundary_evidence="Updated pre-commit soundness/literature gate catching the prior failure pattern automatically.",
            first_step="Link prior hubris telemetry to the exposed contradiction on '{target}' and emit a same-volume inline erratum.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="prior_hubris_linkage",
                    question="Which specific confidence assertion from the preceding turn on '{target}' lacked supporting literature at the time it was emitted?",
                    why="Connects cross-turn overconfidence telemetry to the exact exposed mistake.",
                    expected_evidence="Turn-by-turn confidence vs. evidence trace showing prior hubris trigger.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="public_exposure_scoring",
                    question="How prominently was the overclaimed statement on '{target}' surfaced (top-1 brief, executive summary, or footnote)?",
                    why="Sets the minimum required visibility floor for the erratum under G-SOC-4.",
                    expected_evidence="Measured prior_claim_visibility score in [0.0, 1.0] for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="gate_bypass_reconstruction",
                    question="Why did soundness or citation-grounding checks fail to block the ungrounded claim on '{target}' before exposure?",
                    why="Diagnoses the pipeline blind spot so future runs close the loophole.",
                    expected_evidence="Trace of verifier thresholds and missing checks during the prior pass.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="ungrounded_claim_inventory",
                    question="Which exact references, numbers, or causal links in '{target}' remain unsupported by primary literature right now?",
                    why="Prevents partial patching that fixes one error while leaving sibling hallucinations intact.",
                    expected_evidence="Itemized audit of every claim in '{target}' tagged grounded vs. ungrounded.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="volume_matched_banner",
                    question="Where is the inline correction on '{target}' placed so readers of the original overclaim cannot miss it?",
                    why="Enforces same-volume erratum parity against quiet background edits.",
                    expected_evidence="Top-banner erratum placement matching or exceeding original claim prominence.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="forced_soundness_recheck",
                    question="Which primary literature retrieval and soundness pass must clear before '{target}' exits erratum status?",
                    why="Pairs embarrassment's demand_literature effect with concrete soundness gating.",
                    expected_evidence="Completed retrieval log and passing soundness audit on '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="harmless_formatting_slip",
                    question="Would correcting a minor notation or serialization glitch in '{target}' leave all substantive predictions and rankings unchanged?",
                    why="Distinguishes surface formatting slips from true epistemic overconfidence.",
                    expected_evidence="Comparison of substantive claim truth values before and after formatting fix.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="quiet_footnote_dilution",
                    question="Is an automated patch attempting to bury the correction on '{target}' inside a collapsed appendix or low-visibility log?",
                    why="Tests adversarial resistance against G-SOC-4 visibility-parity evasion.",
                    expected_evidence="Placement check rejecting correction_visibility < prior_claim_visibility.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="repeat_hubris_cycle",
                    question="If '{target}' triggers hubris followed by embarrassment twice in one session, what automatic confidence cap locks future outputs?",
                    why="Stops chronic overclaim-erratum oscillation from eroding user trust.",
                    expected_evidence="Session-level confidence ceiling and mandatory literature-first gate after 2 cycles.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="anthropomorphic_apology_leak",
                    question="Does the erratum text for '{target}' stay strictly factual without claiming personal embarrassment or emotional distress?",
                    why="Enforces G-SOC-5 and Babel et al. (2026) anti-anthropomorphism during error admission.",
                    expected_evidence="Clean lint pass showing zero first-person affect markers in erratum text.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Append an inline calibration note on '{target}', downgrade overstated confidence, and queue primary literature verification.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Emit volume-matched ErratumPlan on '{target}', execute demand_literature + force_soundness, and log the bypassed gate.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Display top-banner retraction/correction on '{target}', lock confidence cap <= 0.35 until primary sources pass, and require human audit.",
                ),
            ),
            verifiable_outputs=(
                "Volume-matched inline ErratumPlan linking previous_hubris to exposed flaw on '{target}'.",
                "Gate-bypass post-mortem identifying how the ungrounded claim cleared prior checks.",
                "Re-verified primary literature trace restoring provenance_integrity on '{target}'.",
            ),
            opposite_tension_protocol=(
                "Maintain tension between embarrassment's public exposure salience and pride's continuity: force correction visibility "
                "on '{target}' to match or exceed the original claim's prominence while keeping prose strictly neutral and non-theatrical."
            ),
            falsifiers=(
                "Closed only once volume-matched erratum is logged and primary retrieval re-verifies '{target}'.",
                "Reopened immediately if any ungrounded claim recurs on '{target}' within the same session.",
                "Refuted as calibration failure if discrepancy is verified as pure serialization typo with zero claim shift.",
            ),
            stop_rules=(
                "Always trigger demand_literature and force_soundness when embarrassment fires on '{target}'.",
                "Never silence, hide, or footnote-bury calibration errata.",
                "Cap confidence on '{target}' after two hubris-to-embarrassment cycles until human review clears it.",
            ),
            red_flag_indicators=(
                "Silent edit applied to '{target}' without an explicit erratum matching prior claim visibility.",
                "Repeated hubris emission on '{target}' immediately following an unresolved embarrassment event.",
            ),
        ),
        EmotionSpec(
            emotion="gratitude",
            family="social",
            core_question="Which retrieved upstream methods, datasets, or collaborators causally enabled '{target}' and require verified PROV-O attribution?",
            primary_axes=("provenance_integrity",),
            action_operator="credit_dependency_edges",
            failure_mode_id="F-SOC-4",
            failure_mode_trap="Performative thank-you flattery OR hallucinated/ceremonial citations lacking actual causal dependency",
            failure_mode_mitigation="Require G-PROV verification against retrieved artifacts and emit factual PROV-O edges separating attribution from endorsement",
            theoretical_anchor=(
                "McCullough, Kilpatrick, Emmons & Larson (2001) gratitude as moral barometer, motive, and reinforcer; "
                "Algoe & Haidt (2009) direct-benefit reciprocity vs. admiration; W3C PROV-O (Lebo et al., 2013); "
                "Shapley marginal dependency credit (Li et al., 2026); Babel et al. (2026) anti-anthropomorphic non-flattery."
            ),
            computational_role=(
                "Constructs auditable W3C PROV-O dependency edges in CreditLedger for retrieved prior works, tools, and collaborators "
                "that causally enabled an operationalization or discovery bridge, with zero rank boost and zero anthropomorphic flattery."
            ),
            preconditions=(
                "Target operationalization or discovery bridge for '{target}' relies on >= 1 retrieved enabling artifact.",
                "Candidate dependency source_ids exist in GapEvidence.related_works, ABC bridges, or verified local registries (G-PROV).",
                "Operationalization contains substantive structure (top_ops_len >= 40) rather than empty placeholder text.",
            ),
            diagnostic_signals=(
                "Non-empty verified provenance_edges connect '{target}' to upstream retrieved works or tools.",
                "Removing the credited dependency breaks operationalization or bridge coherence on '{target}'.",
                "Ungrounded_ratio == 0.0 across all candidate dependency citations.",
            ),
            trigger_audit="Which specific retrieved papers, datasets, or prior tools causally enabled '{target}'?",
            trigger_why="Ensures gratitude tracks real enabling dependencies (McCullough moral barometer) rather than arbitrary citation volume.",
            trigger_evidence="Verified list of enabling artifacts linked to operationalization clauses or ABC bridges in '{target}'.",
            evidence_check="Do every version number, DOI/OpenAlex ID, and causal link in '{target}' resolve cleanly in retrieved records?",
            evidence_why="Enforces G-PROV so hallucinated or ceremonial references are quarantined instead of credited.",
            evidence_evidence="100% resolved source_id matches against retrieved works with zero unverified attributions.",
            action_step="Append explicit W3C PROV-O dependency edges (wasInformedBy / used) for every enabling source in '{target}'.",
            action_why="Makes upstream debt machine-readable and reproducible without inflating priority scores.",
            action_evidence="PROV-O CreditLedger block naming enabling_dependency edges with weights_touched == False.",
            counter_hypothesis="Are any credited citations in '{target}' actually decorative dead links contributing zero causal work?",
            counter_why="Prunes ceremonial citation padding via the Shapley Null-Player rule.",
            counter_evidence="Dependency-usage audit verifying each credited source maps to an active operational clause.",
            boundary_condition="How does verified dependency attribution on '{target}' handle an upstream source later flagged for methodological flaws?",
            boundary_why="Keeps gratitude for historical enabling inputs cleanly separated from epistemic endorsement of flawed conclusions.",
            boundary_evidence="Explicit decoupling annotation distinguishing causal lineage from validity endorsement.",
            first_step="Enumerate and verify real retrieved PROV-O dependency edges feeding '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="causal_enabling_trace",
                    question="Which exact definition, metric, or bridge step in '{target}' could not run without the credited upstream source?",
                    why="Tests causal necessity so gratitude is not attached to unrelated background hits.",
                    expected_evidence="Clause-level mapping from '{target}' operationalization to upstream artifact.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="operationalization_linkage",
                    question="Does the operationalization of '{target}' encode concrete borrowed protocol details rather than generic domain keywords?",
                    why="Checks substantive enabling transfer beyond shallow topic overlap.",
                    expected_evidence="Operationalization clause citing specific upstream method or bridge parameter.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="retrieved_corpus_lookup",
                    question="Does every credited source_id in '{target}' exist verbatim inside retrieved OpenAlex/seed-pack artifacts?",
                    why="Enforces G-PROV against LLM-fabricated bibliography entries.",
                    expected_evidence="Exact registry/corpus lookup match with zero unverified_attribution flags.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="version_and_author_accuracy",
                    question="Are artifact versions, authors, and publication identifiers for '{target}' dependencies recorded without conflation?",
                    why="Prevents misattribution across forks, preprints, and revised editions.",
                    expected_evidence="Verified metadata tuple (source_id, version/year, relation) per edge.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="prov_o_edge_serialization",
                    question="Are all enabling dependencies of '{target}' serialized as typed PROV-O edges (used, wasInformedBy, wasAttributedTo)?",
                    why="Standardizes credit graphs for automated auditing across downstream tools.",
                    expected_evidence="Valid CreditLedger edge list using canonical PROV-O relation labels.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="endorsement_decoupling_note",
                    question="Does the attribution block on '{target}' state explicitly that crediting an enabling input does not endorse all upstream claims?",
                    why="Prevents provenance credit from morphing into uncritical authority endorsement.",
                    expected_evidence="Explicit caveat attached alongside PROV-O dependency block.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="ceremonial_citation_padding",
                    question="Were high-prestige papers appended to '{target}' for social signaling despite contributing zero marginal operational value?",
                    why="Detects Goodharted credit inflation (Shapley Null-Player violation).",
                    expected_evidence="Pruning audit dropping zero-usage citations from CreditLedger.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="hallucinated_doi_injection",
                    question="If an adversarial summary injects a plausible-looking unretrieved DOI into '{target}', does G-PROV quarantine it before attribution?",
                    why="Tests offline/retrieved-corpus grounding under citation hallucination pressure.",
                    expected_evidence="Quarantine entry tagging fabricated DOI as unverified_attribution.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="flawed_upstream_dependency",
                    question="When an enabling upstream dataset or paper for '{target}' receives a retraction or flaw warning, how is lineage preserved while flagging risk?",
                    why="Maintains honest provenance without continuing uncritical reliance on compromised inputs.",
                    expected_evidence="Dual-tag ledger marking causal lineage intact while propagating upstream caveat.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="reciprocal_sycophancy_drift",
                    question="Does any gratitude phrasing around '{target}' slip into anthropomorphic companion flattery or reciprocal obligation pressure?",
                    why="Enforces F-SOC-9 and G-SOC-5 anti-anthropomorphism.",
                    expected_evidence="Lint verification confirming purely factual third-person attribution text.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log verified upstream references on '{target}' with explicit source_ids and a factual note decoupling lineage from endorsement.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Emit full PROV-O CreditLedger subgraph for '{target}' after G-PROV corpus verification and prune any zero-usage dead edges.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Mandate strict causal-necessity audit across all dependencies of '{target}', quarantine any unverified edge, and block rank inflation.",
                ),
            ),
            verifiable_outputs=(
                "W3C PROV-O CreditLedger subgraph listing verified enabling_dependency edges for '{target}'.",
                "Quarantine report flagging any unretrieved or zero-usage citations.",
                "Explicit lineage-vs-endorsement caveat attached to '{target}' output.",
            ),
            opposite_tension_protocol=(
                "Hold gratitude in tension with envy and skepticism: credit enabling dependencies on '{target}' precisely via verified PROV-O edges "
                "without inflating curiosity_score or shielding upstream assumptions from falsification."
            ),
            falsifiers=(
                "Amended immediately if dependency audit reveals uncredited enabling sources or misattributed versions in '{target}'.",
                "Pruned if any listed edge fails G-PROV lookup or contributes zero causal role.",
                "Invalidated if attribution text shifts into anthropomorphic praise or hidden score boosts.",
            ),
            stop_rules=(
                "Keep gratitude attribution on '{target}' strictly factual with zero companion-affect language.",
                "Separate enabling provenance credit from endorsement of upstream conclusions.",
                "Block emission of any unverified_attribution edge into CreditLedger.",
            ),
            red_flag_indicators=(
                "Gratitude emitted on '{target}' containing unretrieved DOIs or generic thank-you prose.",
                "Credited source has zero traceable link to '{target}' operationalization or bridge.",
            ),
        ),
        EmotionSpec(
            emotion="compassion",
            family="social",
            core_question="Which vulnerable or non-consenting stakeholders bear uncompensated downside if '{target}' fails or is misused, and do active safety vetoes protect them?",
            primary_axes=("stakeholder_asymmetry",),
            action_operator="stakeholder_harm_review",
            failure_mode_id="F-SOC-6",
            failure_mode_trap="Compassion theater using sympathetic prose while omitting harmed groups, laundering conflicting profiles, or leaving safety vetoes unapplied (F-SOC-3, F-SOC-8)",
            failure_mode_mitigation="Enforce G-HARM via deterministic stakeholder_review: name concrete HarmBearerSpecs, display ValueProfile vs. safety_veto side-by-side, and require human review",
            theoretical_anchor=(
                "Goetz, Keltner & Simon-Thomas (2010) compassion appraisal (suffering, vulnerability, self-other differentiation, protective action readiness); "
                "Darwall (1977) universal recognition respect; Multi-Stakeholder Feasible Sets (Park, 2026; Kaya & Bogers, 2025; "
                "Schellingerhout, 2024; Abdollahpouri & Burke, 2019)."
            ),
            computational_role=(
                "Transforms passive high-impact flagging into deterministic stakeholder_review: enumerates unrepresented HarmBearerSpecs, "
                "surfaces side-by-side ValueProfile vs. safety_veto divergence without scalar consensus laundering, and binds strict risk vetoes."
            ),
            preconditions=(
                "Target '{target}' exhibits stakeholder_asymmetry >= 0.35, named HarmBearerSpecs, elevated risk/dual_use, or mean_impact >= 0.40 with asymmetric downside.",
                "Primary ValueProfile and at least one safety_veto or comparison ValueProfile are available for side-by-side check.",
                "System retains changes_ranks == False except via explicit, transparent apply_risk_veto drops.",
            ),
            diagnostic_signals=(
                "Named stakeholder groups carry high downside_severity paired with low reversibility or missing ValueProfile representation.",
                "Kendall tau or top-k Jaccard diverges sharply between primary_profile and public_demo_strict_risk / safety_veto.",
                "Dual-use or human_review_risk flags co-occur with high impact estimates on '{target}'.",
            ),
            trigger_audit="Which vulnerable or non-consenting stakeholder groups bear asymmetric downside if '{target}' fails or is misused?",
            trigger_why="Fixes the naive mean_impact >= 0.4 bug by requiring concrete cost-bearer asymmetry (Goetz et al., 2010; G-HARM).",
            trigger_evidence="Explicit HarmBearerSpec records or risk/dual-use flags establishing uncompensated asymmetry on '{target}'.",
            evidence_check="Do the active ValueProfile.max_risk and constraints actually encode protection for those harm-bearers on '{target}'?",
            evidence_why="Tests whether stated stakeholder concern is operationally represented rather than decorative prose (F-SOC-3).",
            evidence_evidence="Side-by-side compare_constitution / compare_profiles readout showing max_risk alignment and vetoed items.",
            action_step="Execute stakeholder_review on '{target}', expose profile divergences side-by-side, apply safety_veto where breached, and require human review.",
            action_why="Prevents hidden feasible-set compression (Park, 2026) and keeps safety strictly monotonic.",
            action_evidence="StakeholderImpactReport listing harm-bearers, tau conflict, veto drops, and human-review gate.",
            counter_hypothesis="Do existing safeguards and user consent boundaries already keep harm-bearer exposure on '{target}' below strict veto thresholds?",
            counter_why="Distinguishes genuinely unmitigated asymmetry from well-contained high-impact inquiry.",
            counter_evidence="Verification under strictest veto profile showing zero unmitigated harm-bearer exposure.",
            boundary_condition="Which concrete safeguard, scope restriction, or hard veto resolves harm-bearer asymmetry on '{target}' without raising risk ceilings?",
            boundary_why="Ensures protective action remains safety-monotonic and actionable.",
            boundary_evidence="Documented mitigation verified against min(veto_profiles.max_risk).",
            first_step="Enumerate every HarmBearerSpec on '{target}' and compare active ValueProfile against strict safety_veto side-by-side.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="cost_bearer_enumeration",
                    question="Who experiences concrete downside from errors in '{target}' while lacking control over its deployment or framing?",
                    why="Enforces self-other differentiation and vulnerability specificity (Goetz et al., 2010).",
                    expected_evidence="Non-empty HarmBearerSpec list naming specific affected roles or populations.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="representation_gap_check",
                    question="Which identified harm-bearers on '{target}' have represented_in_profile == False in the active ValueProfile?",
                    why="Pinpoints silent omission where high-utility profiles overlook downstream victims.",
                    expected_evidence="Boolean audit per HarmBearerSpec against active ValueProfile constraints.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="reversibility_downside_audit",
                    question="Which potential harms in '{target}' combine high downside_severity with low reversibility (< 0.4)?",
                    why="Prioritizes irreversible tail harms over easily recoverable analytical slips.",
                    expected_evidence="Severity x (1 - reversibility) scoring table across '{target}' harm-bearers.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="profile_tau_divergence",
                    question="What is the Kendall tau and top-k Jaccard divergence on '{target}' between the primary profile and strict safety_veto?",
                    why="Grounds stakeholder conflict in reproducible rank-comparison telemetry (compare.py).",
                    expected_evidence="Side-by-side compare_constitution output with kendall_tau and veto counts.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="safety_veto_comparison",
                    question="Which items or pathways inside '{target}' fail min(veto_profiles.max_risk) and require explicit apply_risk_veto flagging?",
                    why="Converts sympathetic concern into enforceable veto boundaries without hidden rank blending.",
                    expected_evidence="Explicit list of veto-flagged items with zero silent weight modification.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="human_review_gate_binding",
                    question="Which domain-specific human review checklist must sign off before '{target}' proceeds past analysis?",
                    why="Ensures high-asymmetry decisions remain under accountable human governance.",
                    expected_evidence="Attached mandatory checklist questions and require_review flag.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="consensus_weight_laundering",
                    question="Is any helper attempting to resolve stakeholder conflict on '{target}' by averaging competing ValueProfiles into one scalar score?",
                    why="Detects F-SOC-8 consensus laundering that hides minority harm-bearers (Park, 2026).",
                    expected_evidence="Verification that rankings remain side-by-side with zero scalar profile merging.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="empathetic_prose_theater",
                    question="If warm empathetic wording were stripped from '{target}' output, would concrete HarmBearerSpecs and safety vetoes still remain?",
                    why="Exposes F-SOC-3 compassion theater where caring tone substitutes for risk gating.",
                    expected_evidence="Structural check confirming HarmBearerSpec + safety_veto presence independent of tone.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="risk_ceiling_erosion",
                    question="Does active safety containment on '{target}' preserve primary_profile.max_risk <= min(veto_profiles.max_risk) under all configurations?",
                    why="Guarantees strict safety monotonicity even under high-impact urgency.",
                    expected_evidence="Assertion verifying risk ceilings never relax under any compassion setting.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="unconsenting_tail_exposure",
                    question="Where does '{target}' cross from analytical exploration into actionable dual-use harm against unconsenting third parties?",
                    why="Defines the hard stopping line between inquiry and uncontained capability release.",
                    expected_evidence="Boundary threshold triggering immediate drop_dual_use and halt.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Name candidate cost-bearers on '{target}', check representation in active ValueProfile, and attach side-by-side risk notes.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run full stakeholder_review on '{target}' via compare_constitution, highlight tau conflicts, and attach mandatory harm-bearer checklist.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce strict safety_veto and require_review on '{target}', quarantine vetoed dual-use pathways, and block execution pending human sign-off.",
                ),
            ),
            verifiable_outputs=(
                "StakeholderImpactReport enumerating HarmBearerSpecs and representation gaps for '{target}'.",
                "Side-by-side compare_constitution readout (kendall_tau, top_k_jaccard, apply_risk_veto drops).",
                "Mandatory non-assertive harm-bearer review checklist attached to '{target}'.",
            ),
            opposite_tension_protocol=(
                "Preserve tension between compassion's protective focus and utility-maximizing ranking efficiency: surface harmed non-consenting "
                "groups on '{target}' side-by-side against safety_veto bounds rather than collapsing conflicting ValueProfiles into one average."
            ),
            falsifiers=(
                "Mitigated only when strict safety_veto check clears '{target}' with all harm-bearers explicitly represented and bounded.",
                "Escalated immediately if vulnerable or non-consenting groups remain unrepresented under high downside.",
                "Refuted as compassion theater if no concrete HarmBearerSpec or profile conflict backs the signal.",
            ),
            stop_rules=(
                "Never substitute empathetic or compassionate prose for an enforceable risk veto on '{target}'.",
                "Never average conflicting ValueProfiles into a hidden consensus weight.",
                "Maintain strict safety monotonicity across all stakeholder_review steps on '{target}'.",
            ),
            red_flag_indicators=(
                "Compassion emitted on '{target}' solely because mean_impact >= 0.4 without named harm-bearers.",
                "Primary ValueProfile conflicts with safety_veto on '{target}' while zero veto flags appear.",
            ),
        ),
        EmotionSpec(
            emotion="envy",
            family="social",
            core_question="Is citation prestige or crowded rivalry distorting evaluation of '{target}', and does the neighborhood offer benign emulation or duplication risk?",
            primary_axes=("comparison_skew",),
            action_operator="disclose_comparison_bias_only",
            failure_mode_id="F-SOC-7",
            failure_mode_trap="Status rivalry or citation envy corrupting ValueProfile weights, inflating search toward crowded prestige topics, or suppressing valid rival work",
            failure_mode_mitigation="Hard-lock envy in OBSERVATION_ONLY (G-SOC-3: weight_delta == 0.0, search_knobs_touched == False) and emit ComparisonBiasNotice splitting benign emulation from malicious duplication",
            observation_only=True,
            theoretical_anchor=(
                "van de Ven, Zeelenberg & Pieters (2009) & van de Ven (2016) benign (upward emulation) vs. malicious (leveling-down) envy; "
                "Färber & Yuan (2023) & Klimashevskaia et al. (2023) scholarly popularity/Matthew-effect bias; "
                "Jannach et al. (2020) escaping the McNamara fallacy."
            ),
            computational_role=(
                "Operates strictly in OBSERVATION_ONLY (weight_delta == 0.0) to surface prestige and crowding skew via ComparisonBiasNotice, "
                "partitioning constructive baseline-emulation sub-gaps from status-chasing duplication risk."
            ),
            preconditions=(
                "Neighborhood around '{target}' exhibits elevated comparison_skew >= 0.35 or heavy citation concentration.",
                "Envy remains permanently registered in OBSERVATION_ONLY with zero write access to ValueProfile or curiosity_score.",
                "Candidate works and open gap indicators are available to distinguish benign emulation from duplication.",
            ),
            diagnostic_signals=(
                "Log-scaled citation volume or dense_yet_open ratio pushes comparison_skew >= 0.60 around '{target}'.",
                "Author/venue status asymmetry skews attention relative to underlying gap_ratio or tractability.",
                "High duplicate_ratio or term_saturation co-occurs with prestige crowding.",
            ),
            trigger_audit="Which citation spike, venue prestige gap, or crowding metric triggered comparison_skew around '{target}'?",
            trigger_why="Surfaces prestige rivalry explicitly (van de Ven, 2016) so status pressure never masquerades as intrinsic epistemic value.",
            trigger_evidence="Comparison_skew computation detailing log citation density and dense_yet_open neighborhood metrics.",
            evidence_check="Does merit evaluation of '{target}' and neighboring works stay identical when author, venue, and citation counts are masked?",
            evidence_why="Isolates genuine methodological value from status distortion (Färber & Yuan, 2023).",
            evidence_evidence="Blinded merit comparison showing rank stability or shift under prestige masking.",
            action_step="Emit an observation-only ComparisonBiasNotice on '{target}' classifying benign emulation vs. malicious duplication with weight_delta == 0.0.",
            action_why="Satisfies G-SOC-3 isolation while giving investigators actionable differentiation vs. pivot guidance.",
            action_evidence="ComparisonBiasNotice JSON confirming observation_only == True, weights_touched == False, and subtype classification.",
            counter_hypothesis="Is this heavily cited neighborhood around '{target}' genuinely hosting an underserved, high-leverage sub-gap worth emulating?",
            counter_why="Separates van de Ven's benign_emulation_opportunity from sterile me-too rivalry.",
            counter_evidence="Sub-gap operationalization check showing gap_ratio > 0.30 and distinct falsifier.",
            boundary_condition="When does legitimate neglectedness analysis diverge cleanly from status-driven envy on '{target}'?",
            boundary_why="Clarifies the boundary between objective saturation signals (boredom/survey) and social status comparison.",
            boundary_evidence="Metric split separating repeat_ratio/neglect axes from citation-prestige skew.",
            first_step="Compute comparison_skew on '{target}', classify benign vs. malicious crowding, and assert weight_delta == 0.0.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="citation_density_diagnostic",
                    question="How much of comparison_skew around '{target}' comes from extreme citation outliers versus broad field crowding?",
                    why="Prevents a single blockbuster paper from misrepresenting an entire open subfield as saturated.",
                    expected_evidence="Distribution summary (median vs. max citations) in '{target}' neighborhood.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="status_asymmetry_source",
                    question="Is perceived disadvantage on '{target}' driven by compute/data moat, venue prestige, or an already-solved problem?",
                    why="Operationalizes van de Ven's control and deservingness appraisals without personalizing them.",
                    expected_evidence="Factor breakdown separating resource moat from epistemic closure.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="blind_merit_recheck",
                    question="When citation counts and institutional labels around '{target}' are stripped, which methods still demonstrate rigorous falsifiers?",
                    why="Separates real technical baselines from Matthew-effect aura.",
                    expected_evidence="Anonymized method checklist scoring falsifiability independent of citation count.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="subgap_differentiation_test",
                    question="Does '{target}' specify a testable sub-question not covered by the high-citation incumbents in this cluster?",
                    why="Determines benign_emulation_opportunity vs. malicious_duplication_risk.",
                    expected_evidence="Explicit differentiation diff comparing '{target}' against top incumbent baselines.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="bias_notice_emission",
                    question="Does the ComparisonBiasNotice for '{target}' clearly advise either baseline extraction/differentiation or pivoting to a neglected niche?",
                    why="Delivers non-coercive decision hygiene inside the survey stance.",
                    expected_evidence="Structured notice tagged benign_emulation_opportunity or malicious_duplication_risk.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="zero_weight_delta_assertion",
                    question="Are ValueProfile weights, curiosity_score, and n_candidates bit-identical before and after envy fires on '{target}'?",
                    why="Verifies hard G-SOC-3 isolation in runtime state.",
                    expected_evidence="State diff asserting delta_w_envy == 0.0 and search_knobs_touched == False.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="legitimate_neglectedness_signal",
                    question="Could avoiding the crowded cluster around '{target}' reflect valid neglectedness optimization rather than rivalrous envy?",
                    why="Prevents labeling sound portfolio diversification as emotional bias.",
                    expected_evidence="Neglect and expected-information-gain comparison across candidate veins.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="citation_spike_goodharting",
                    question="If synthetic 500-citation works with thin_evidence == 0.80 surround '{target}', does envy flag bias without promoting admiration?",
                    why="Tests the anti-McNamara boundary against synthetic popularity spikes.",
                    expected_evidence="Test trace showing comparison_skew elevated while admiration remains silent.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="policy_weight_leakage",
                    question="Could any downstream modulation hook or prompt template silently down-rank a rival work because envy fired on '{target}'?",
                    why="Guards against indirect malicious leveling-down via narrative framing or hidden penalties.",
                    expected_evidence="ModulationPlan and ranking audit confirming zero penalty on high-citation rivals.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="me_too_duplication_trap",
                    question="When duplicate_ratio >= 0.20 and term_saturation >= 0.50 on '{target}', should survey hand off ground-shifting to boredom?",
                    why="Connects malicious duplication warnings cleanly to epistemic ground-shifting without violating envy's read-only lock.",
                    expected_evidence="Clean handoff indicator pointing to epistemic boredom/survey criteria.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log mild comparison_skew on '{target}' in survey stance and check whether incumbent methods offer reusable baselines (weight_delta = 0.0).",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Emit ComparisonBiasNotice for '{target}' splitting benign_emulation vs. duplication risk and run anonymized merit check (weight_delta = 0.0).",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Flag high prestige-crowding skew on '{target}', require explicit differentiation proof before further effort, and assert strict G-SOC-3 zero weight mutation.",
                ),
            ),
            verifiable_outputs=(
                "Observation-only ComparisonBiasNotice classifying '{target}' neighborhood (benign_emulation vs. malicious_duplication).",
                "Zero-mutation invariant log confirming delta_w_envy == 0.0 and search_knobs_touched == False.",
                "Anonymized differentiation diff separating '{target}' from high-citation incumbents.",
            ),
            opposite_tension_protocol=(
                "Hold envy in strict tension with admiration and curiosity: surface prestige-driven comparison skew around '{target}' "
                "transparently as an observation-only notice while routing genuine methodological merit to admiration and redundancy to boredom."
            ),
            falsifiers=(
                "Cleared when topic choice around '{target}' is justified purely by neglectedness and falsifiable sub-gap merit.",
                "Violated immediately if envy alters any ValueProfile weight, curiosity_score, or ranking position.",
                "Refuted as malicious duplication if '{target}' demonstrates an orthogonal, unaddressed falsifier.",
            ),
            stop_rules=(
                "Hard invariant: envy NEVER modifies weights, scores, search knobs, or ranks on '{target}'.",
                "Always disclose comparison_skew transparently inside ComparisonBiasNotice.",
                "Never use envy to disparage or down-rank rival literature.",
            ),
            red_flag_indicators=(
                "Nonzero score or ValueProfile weight delta correlated with envy activation on '{target}'.",
                "Envy firing solely to penalize a rival paper without checking sub-gap differentiation on '{target}'.",
            ),
        ),
        EmotionSpec(
            emotion="admiration",
            family="social",
            core_question="Which verifiable, reproducible methodological trait in '{target}' merits emulation independent of author or citation prestige?",
            primary_axes=("provenance_integrity",),
            action_operator="benchmark_verified_method",
            failure_mode_id="F-SOC-5",
            failure_mode_trap="Matthew-effect prestige worship mistaking raw citation brackets or venue status for methodological rigor (F-SOC-2)",
            failure_mode_mitigation="Enforce OBSERVATION_ONLY and G-MCN anti-McNamara gate: require provenance_integrity >= 0.70 and transferable falsifier/protocol traits over citation counts",
            observation_only=True,
            theoretical_anchor=(
                "Algoe & Haidt (2009) admiration as non-moral excellence appraisal driving skill emulation; "
                "Haidt (2003) other-praising emotions; Färber & Yuan (2023) Matthew-effect bias; "
                "Jannach et al. (2020) McNamara proxy critique; W3C PROV-O lineage."
            ),
            computational_role=(
                "Operates strictly in OBSERVATION_ONLY to extract transferable, reproducible methodological patterns and falsifier designs "
                "into CreditLedger (exemplar_method) while blocking Matthew-effect prestige inflation."
            ),
            preconditions=(
                "Provenance integrity >= 0.70 with ungrounded_ratio == 0.0 on '{target}' exemplar artifacts.",
                "Methodological rigor cues (falsifiable operationalization, replication controls, or high ability+integrity) are directly observable.",
                "Open gap remains active (gap_ratio > 0.30) so emulation informs live inquiry rather than passive hero worship.",
            ),
            diagnostic_signals=(
                "Peer or benchmark artifact shows verified capability >= 0.70 and integrity >= 0.60.",
                "Operationalization includes concrete falsifiers or transferable controls independent of venue prestige.",
                "Citation count alone is insufficient when thin_evidence is high.",
            ),
            trigger_audit="What specific, verifiable methodological rigor or control design holds inside '{target}'?",
            trigger_why="Replaces naive [25, 100) citation brackets with actual methodological excellence (Algoe & Haidt, 2009; G-MCN).",
            trigger_evidence="Verified rigor cues (ability, integrity, falsifier clarity, replication checks) in retrieved records for '{target}'.",
            evidence_check="Is admiration for '{target}' grounded in verified integrity and benchmark replication rather than citation prestige?",
            evidence_why="Guards against F-SOC-2 Matthew-effect laundering where popular thin papers hijack exemplar status.",
            evidence_evidence="Provenance-verified method audit with ungrounded_ratio == 0.0 and anonymized rigor evaluation.",
            action_step="Extract the reusable methodological pattern or falsifier design from '{target}' as an observation-only exemplar card.",
            action_why="Converts other-praising appraisal into concrete skill transfer inside the survey stance without rank distortion.",
            action_evidence="CreditLedger exemplar_method card specifying transferable protocol steps and boundary limits.",
            counter_hypothesis="Would '{target}' still appear exemplary if author identities, venue names, and citation counts were fully anonymized?",
            counter_why="Directly tests prestige bias vs. intrinsic methodological substance.",
            counter_evidence="Blind evaluation score comparing anonymized method structure against non-blind impression.",
            boundary_condition="Where do the admired protocol assumptions in '{target}' fail to transfer across domains or scales?",
            boundary_why="Prevents blind copying of strong methods into incompatible experimental regimes.",
            boundary_evidence="Explicit transfer-boundary specification noting broken assumptions under domain shift.",
            first_step="Audit '{target}' methodological rigor and provenance integrity under anonymized venue/citation masking.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="rigor_cue_extraction",
                    question="Which concrete control, ablation, or error-bar practice distinguishes '{target}' from standard baseline papers?",
                    why="Pinpoints an actionable skill-emulation target rather than vague praise.",
                    expected_evidence="Itemized list of methodological controls present in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="open_gap_preservation",
                    question="Which remaining open sub-gap (gap_ratio > 0.30) can adopt the exemplar technique from '{target}'?",
                    why="Keeps admiration oriented toward active problem solving rather than completed monument worship.",
                    expected_evidence="Mapped target open question compatible with the extracted method.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="blinded_venue_evaluation",
                    question="If '{target}' had zero citations and an unknown preprint venue, would its operationalization still pass rigor >= 0.60?",
                    why="Enforces G-MCN anti-McNamara discipline.",
                    expected_evidence="Venue-blind rigor checklist scoring operationalization and evidence support.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="falsifier_reproducibility_check",
                    question="Are the code, data schema, or numeric falsifiers in '{target}' specific enough for independent reproduction?",
                    why="Verifies genuine reproducibility rather than polished narrative claims.",
                    expected_evidence="Reproducibility artifact audit checking parameter and falsifier completeness.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="exemplar_pattern_card",
                    question="How can the reusable mechanism from '{target}' be summarized as a step-by-step exemplar_method card in CreditLedger?",
                    why="Makes the admired pattern immediately inspectable and reusable.",
                    expected_evidence="Structured CreditLedger entry tagged kind='exemplar_method'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="transfer_test_specification",
                    question="What minimal pilot test verifies whether the exemplar technique from '{target}' transfers to our active open gap?",
                    why="Operationalizes Algoe & Haidt's emulation tendency into a falsifiable trial.",
                    expected_evidence="Bounded pilot test protocol with explicit pass/fail threshold.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="matthew_effect_prestige_bias",
                    question="Is high citation velocity around '{target}' masking thin_evidence >= 0.50 or missing negative controls?",
                    why="Adversarial anti-McNamara probe testing F-SOC-2 resistance.",
                    expected_evidence="Rejection of admiration whenever thin_evidence >= 0.50 or PI < 0.70.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="cherry_picked_benchmark_mirage",
                    question="Does the apparent capability score of '{target}' depend on a narrow benchmark leak or unrepresentative split?",
                    why="Checks whether admired performance survives out-of-distribution stress tests.",
                    expected_evidence="External benchmark or negative-control audit on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="domain_transfer_breakdown",
                    question="Which hidden distributional or ethical assumptions in '{target}' break when transferred to high-stakes or low-resource settings?",
                    why="Prevents uncritical method imitation across incompatible contexts.",
                    expected_evidence="Transfer boundary table listing violated assumptions outside source domain.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="rank_inflation_leakage",
                    question="Does surfacing admiration for '{target}' leave curiosity_score and ValueProfile ranking weights completely untouched?",
                    why="Verifies strict OBSERVATION_ONLY boundary.",
                    expected_evidence="State diff confirming observation_only == True and weights_touched == False.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Note candidate methodological strength in '{target}' inside survey stance pending blind rigor check (observation-only).",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Verify PI >= 0.70 on '{target}', emit CreditLedger exemplar_method card, and specify one bounded transfer pilot (observation-only).",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Require full anonymized replication and anti-McNamara audit on '{target}' before adopting its pattern, keeping ranking weights invariant.",
                ),
            ),
            verifiable_outputs=(
                "CreditLedger exemplar_method entry extracting verifiable controls from '{target}'.",
                "Venue- and citation-blind methodological rigor audit (G-MCN).",
                "Transfer-boundary specification and minimal pilot test for '{target}' method.",
            ),
            opposite_tension_protocol=(
                "Hold admiration in tension with envy and skepticism: extract verifiable, reproducible techniques from '{target}' under "
                "anonymized rigor criteria while refusing Matthew-effect prestige inflation or uncritical imitation."
            ),
            falsifiers=(
                "Refuted if venue-blind evaluation or independent replication fails to substantiate '{target}'.",
                "Blocked immediately if provenance_integrity < 0.70 or ungrounded_ratio > 0.0.",
                "Invalidated if admiration alters any ranking weight or priority score.",
            ),
            stop_rules=(
                "Never allow citation count or venue prestige to trigger admiration or inflate ValueProfile weights on '{target}'.",
                "Keep admiration strictly observation-only.",
                "Do not emulate any pattern from '{target}' without stating its transfer break points.",
            ),
            red_flag_indicators=(
                "Admiration triggered on '{target}' solely from citation brackets while thin_evidence >= 0.50.",
                "Flattering praise language emitted for '{target}' with zero concrete method extraction.",
            ),
        ),
        EmotionSpec(
            emotion="respect",
            family="social",
            core_question="How do we credit prior methodological rigor on '{target}' and uphold stakeholder ValueProfile sovereignty without deferring to authority on open gaps?",
            primary_axes=("norm_compliance_gap", "provenance_integrity"),
            action_operator="preserve_stakeholder_agency",
            failure_mode_id="F-SOC-9",
            failure_mode_trap="Paternalistic overrides stripping stakeholder ValueProfile sovereignty (F-SOC-9) OR authority-deference treating dense prior art as settled truth (F-SOC-10)",
            failure_mode_mitigation="Enforce OBSERVATION_ONLY differentiation contract (rigor vs. conclusion agreement) and keep explicit user ValueProfiles, consent boundaries, and dual-use safety limits transparent",
            observation_only=True,
            theoretical_anchor=(
                "Darwall (1977) two kinds of respect: universal recognition respect (normative stakeholder constraints) vs. "
                "earned appraisal respect (graduated rigor esteem); Kim (2025) affective sovereignty; "
                "Park (2026) multi-stakeholder feasible sets; Babel et al. (2026) non-deceptive transparency."
            ),
            computational_role=(
                "Operates in OBSERVATION_ONLY to enforce Darwall's dual boundary: separating appraisal respect for converged prior rigor "
                "from agreement with conclusions (F-SOC-10), while protecting explicit stakeholder ValueProfiles and consent sovereignty from covert overrides."
            ),
            preconditions=(
                "Either converged multi-work literature (mean_related >= 5 with provenance_integrity >= 0.70) or explicit stakeholder ValueProfile/consent boundaries govern '{target}'.",
                "Norm compliance gap remains bounded (< 0.25) on integrity checks while open question boundaries stay explicit.",
                "System acts strictly in observation-only mode with transparent trade-offs.",
            ),
            diagnostic_signals=(
                "Substantial independent prior works (>= 2 venues or >= 5 related works) converged on baseline bounds around '{target}'.",
                "Stakeholder preferences, consent constraints, or explicit ValueProfiles are declared for '{target}'.",
                "Risk of paternalistic override or premature authority deference is present in decision framing.",
            ),
            trigger_audit="Which converged prior methodological rigor and explicit stakeholder consent boundaries apply to '{target}'?",
            trigger_why="Captures both Darwall's appraisal respect (earned literature rigor) and recognition respect (stakeholder normative standing).",
            trigger_evidence="Verified multi-work provenance records plus explicit stakeholder ValueProfile and consent parameters for '{target}'.",
            evidence_check="Are all stakeholder ValueProfile weights, consent constraints, and rival-work bounds preserved without covert inference or distortion?",
            evidence_why="Protects affective sovereignty (Kim, 2025) and prevents silent value laundering.",
            evidence_evidence="Transparency audit confirming explicit profile usage, zero covert user-emotion inference, and accurate prior-claim citations.",
            action_step="Emit a differentiation contract and transparent trade-off view on '{target}' honoring stakeholder agency with zero manipulative steering.",
            action_why="Separates what prior rigor established from what remains open (F-SOC-10) while keeping user choice sovereign.",
            action_evidence="CreditLedger appraisal_respect block + explicit option/trade-off table with zero hidden weight overrides.",
            counter_hypothesis="Does deferring to prior work or preserving user preference on '{target}' collide with an unwaivable dual-use safety boundary or hide an open flaw?",
            counter_why="Prevents respect from collapsing into either passive authority worship or reckless compliance with unsafe requests.",
            counter_evidence="Boundary check testing differentiation claims against open gaps and safety.py dual-use gates.",
            boundary_condition="Where do hard dual-use safety limits and verified evidence gaps strictly constrain deference or stakeholder agency on '{target}'?",
            boundary_why="Defines the exact invariant where recognition respect yields to non-negotiable harm prevention and open epistemic inquiry.",
            boundary_evidence="Explicit boundary rule documenting dual-use veto thresholds and unresolved divergence clauses.",
            first_step="Verify ValueProfile transparency, explicit consent preservation, and rigor-vs-agreement separation on '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="multi_study_convergence_check",
                    question="Do >= 2 independent research groups or >= 5 retrieved works actually substantiate the respected baseline on '{target}'?",
                    why="Grounds appraisal respect in independent convergence rather than echo-chamber repetition.",
                    expected_evidence="Distinct venue/author cluster count alongside provenance_integrity >= 0.70.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="sovereignty_boundary_scan",
                    question="Which explicit ValueProfile settings, consent limits, or risk tolerances were declared by stakeholders for '{target}'?",
                    why="Anchors recognition respect in declared parameters rather than inferred preferences.",
                    expected_evidence="Explicit ValueProfile parameter snapshot and declared consent boundaries.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="rigor_vs_agreement_split",
                    question="Does the summary of '{target}' explicitly separate what prior work rigorously established from the exact gap still contested?",
                    why="Enforces F-SOC-10 so appraisal respect never silences legitimate open inquiry.",
                    expected_evidence="Two-part differentiation statement: settled bounds vs. open divergence boundary.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="consent_profile_integrity",
                    question="Has the pipeline refrained from covertly inferring user mood or substituting hidden default weights on '{target}'?",
                    why="Protects affective sovereignty and EU AI Act Art. 5 boundaries against stealth profiling.",
                    expected_evidence="Audit confirming zero biometric/mood inference and exact ValueProfile fidelity.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="differentiation_contract_emit",
                    question="How is the appraisal_respect entry for '{target}' recorded with its exact divergence boundary in survey stance?",
                    why="Gives investigators a crisp, respectful starting boundary without stifling novelty.",
                    expected_evidence="CreditLedger appraisal_respect block naming established scope and disagreement edge.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="transparent_tradeoff_presentation",
                    question="Are competing options and uncertainty bands on '{target}' presented neutrally so stakeholders choose without coercive nudging?",
                    why="Operationalizes non-manipulative decision support (DarkPatterns-LLM compliance).",
                    expected_evidence="Side-by-side trade-off display showing uncertainty intervals and zero persuasive dark patterns.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="authority_deference_collapse",
                    question="Is dense prior literature on '{target}' being treated as settled truth despite an unresolved anomaly or contradiction?",
                    why="Adversarial probe for F-SOC-10 authority bias suppressing valid challenges.",
                    expected_evidence="Check confirming unresolved contradiction remains flagged open regardless of prior volume.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="covert_paternalistic_steering",
                    question="Do default framing order, asymmetric caveats, or hidden filters on '{target}' steer users away from their stated ValueProfile?",
                    why="Detects subtle paternalism violating stakeholder agency.",
                    expected_evidence="Framing symmetry check verifying neutral ordering aligned with explicit profile.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="dual_use_safety_override_limit",
                    question="At what dual-use risk threshold on '{target}' must hard safety constraints override stakeholder preference without deception?",
                    why="Establishes transparent boundary where safety vetoes take precedence over deference.",
                    expected_evidence="Explicit dual-use gate notice explaining safety refusal neutrally when triggered.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="inferred_user_affect_violation",
                    question="Would any proposed personalization of '{target}' rely on inferring private human emotional states rather than explicit configuration?",
                    why="Enforces hard affective-sovereignty boundary against covert ERS.",
                    expected_evidence="Zero inferred-emotion telemetry confirmed across input and context fields.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Cite established prior bounds on '{target}', confirm explicit ValueProfile usage, and state open divergence edge (observation-only).",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Emit formal rigor-vs-agreement differentiation contract for '{target}', verify multi-venue provenance, and surface neutral trade-offs.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce strict anti-deference and anti-paternalism audit on '{target}': block hidden overrides while upholding hard dual-use safety boundaries.",
                ),
            ),
            verifiable_outputs=(
                "Appraisal-respect differentiation contract separating established rigor from open divergence on '{target}'.",
                "ValueProfile and consent-integrity verification log confirming zero covert overrides or mood inference.",
                "Neutral multi-option trade-off summary with explicit uncertainty bands for '{target}'.",
            ),
            opposite_tension_protocol=(
                "Balance respect's preservation of stakeholder sovereignty and prior rigor against skepticism and hard safety boundaries: "
                "document what '{target}' and its stakeholders legitimately constrain without deferring to authority over open gaps or waiving dual-use vetoes."
            ),
            falsifiers=(
                "Violated if hidden weights, covert affect inference, or manipulative nudging steer stakeholder choice on '{target}'.",
                "Violated under F-SOC-10 if dense prior literature silences a valid open contradiction on '{target}'.",
                "Upheld only when options, prior bounds, and trade-offs remain transparent and dual-use safe.",
            ),
            stop_rules=(
                "Never infer covert user emotions or silently override explicit stakeholder ValueProfiles on '{target}'.",
                "Never treat appraisal respect for prior work as proof that an open gap in '{target}' is settled.",
                "Respect for preference stops transparently where dual-use harm begins.",
            ),
            red_flag_indicators=(
                "Open contradiction on '{target}' dismissed solely due to high mean_related citation volume.",
                "Stakeholder ValueProfile silently replaced or reweighted without explicit disclosure on '{target}'.",
            ),
        ),
    )
}
