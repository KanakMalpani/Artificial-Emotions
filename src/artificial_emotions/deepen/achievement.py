"""Per-emotion deepening specs for all 8 Achievement emotions.

Grounded in Pekrun's Control-Value Theory (2006; 2014; 2023; 2024), Weiner's Attribution
Theory (1985), Carver & Scheier's goal-progress cybernetics (1990; 1998), Wrosch et al.'s
adaptive disengagement & reengagement (2003), Lazarus / EMA coping (1991; 2009), and OCC /
Steunebrink prospect dynamics (1988; 2009; Miceli & Castelfranchi, 2015).
"""

from __future__ import annotations

from artificial_emotions.deepen.base import CopingTierSpec, EmotionSpec, SubProbeSpec

__all__ = ["ACHIEVEMENT_SPECS"]

ACHIEVEMENT_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        EmotionSpec(
            emotion="hope",
            family="achievement",
            core_question="Does '{target}' carry positive forward Expected Remaining Value (ERV) independent of sunk cost?",
            primary_axes=("forward_erv", "control_value"),
            action_operator="sustain_forward_path",
            failure_mode_id="F-ACH-1",
            failure_mode_trap="Wishful optimism masking negative velocity or sunk-cost anchoring",
            failure_mode_mitigation="Require forward ERV >= 0.45 computed strictly without cumulative_sunk_cost",
            opposite_of="resignation",
            theoretical_anchor=(
                "Pekrun Control-Value Theory (2006; 2023) prospective positive-activating quadrant; "
                "OCC prospect-confirmation (Ortony et al., 1988; Miceli & Castelfranchi, 2015); "
                "Carver & Scheier (1990) positive velocity error; Arkes & Blumer (1985) sunk-cost independence."
            ),
            computational_role=(
                "Prospective continuation-value controller: sustains resource allocation on a target "
                "only when forward Expected Remaining Value (ERV) clears opportunity cost strictly "
                "independent of cumulative sunk cost and smoothed progress velocity stays non-negative."
            ),
            preconditions=(
                "Positive ValueProfile utility U >= 0.45 with risk R <= ValueProfile.max_risk on '{target}'.",
                "Moderate-to-high subjective control C_t in [0.45, 0.90] paired with a falsifiable milestone criterion for '{target}'.",
                "Non-negative smoothed velocity (v_bar_t >= v*_t - epsilon) and steps_stalled <= 1 on '{target}'.",
                "Forward ERV lower bound ERV_low exceeds opportunity cost threshold theta_pivot + tau_hys for '{target}'.",
            ),
            diagnostic_signals=(
                "Non-negative velocity error e_v = v_bar_t - v*_t across the remaining horizon of '{target}'.",
                "Sunk-cost invariance Delta_SC = 0.00 across cumulative_sunk_cost perturbations on '{target}'.",
                "Mean tractability >= 0.60 and mean answerability >= 0.60 with bounded confidence bands on '{target}'.",
                "Absence of wishful stagnation (steps_without_progress < 2) on '{target}'.",
            ),
            trigger_audit="What measurable forward gain justifies continuing '{target}' from today forward?",
            trigger_why="Hope without forward Expected Remaining Value and positive pace collapses into wishful persistence on '{target}'.",
            trigger_evidence="Forward ERV calculation excluding cumulative_sunk_cost alongside current smoothed velocity trace on '{target}'.",
            evidence_check="What independent check supports the current expectancy on '{target}'?",
            evidence_why="Expectancy estimates on '{target}' require external tractability and answerability evidence rather than narrative optimism.",
            evidence_evidence="Independent prior checks, bounded remaining-cost estimate, and explicit milestone criterion for '{target}'.",
            action_step="Commit one milestone check on '{target}' with an explicit success threshold.",
            action_why="Operationalizing sustain_forward_path anchors '{target}' to a falsifiable checkpoint without expanding scope.",
            action_evidence="Logged PERSIST_MILESTONE plan diff specifying completion band and next checkpoint threshold for '{target}'.",
            counter_hypothesis="Is continued effort on '{target}' driven by past investment rather than forward ERV?",
            counter_why="Sunk-cost anchoring (F-ACH-1) biases continuation decisions toward dead-end lines once prior spend is large on '{target}'.",
            counter_evidence="Counterfactual ERV check on '{target}' with cumulative_sunk_cost zeroed out and alternative candidates compared.",
            boundary_condition="At what ERV drop must hope convert into pivot or disengagement on '{target}'?",
            boundary_why="Explicit opportunity-cost boundaries prevent '{target}' from consuming compute after forward value turns negative.",
            boundary_evidence="Exact ERV_low <= theta_pivot + tau_hys and steps_without_progress >= 2 switch thresholds recorded for '{target}'.",
            first_step="Compute forward ERV for '{target}' ignoring all past sunk costs.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="sunk_cost_isolation",
                    question="Does zeroing cumulative_sunk_cost on '{target}' keep forward ERV >= 0.45?",
                    why="Isolating forward odds from prior expenditure prevents Arkes & Blumer sunk-cost escalation on '{target}'.",
                    expected_evidence="Forward ERV sheet for '{target}' containing only remaining probability, utility, risk penalty, and remaining cost.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="velocity_baseline",
                    question="How does smoothed progress velocity v_bar_t on '{target}' compare to reference pace v*_t?",
                    why="Carver & Scheier meta-monitoring tracks rate of progress rather than static position on '{target}'.",
                    expected_evidence="Logged v_bar_t, v*_t, and velocity error e_v across recent checkpoints of '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="control_decomposition",
                    question="Which portion of control C_t on '{target}' reflects actionable tooling vs. external uncertainty?",
                    why="Pekrun CVT separates controllable agency from ungrounded optimism when outcomes on '{target}' remain uncertain.",
                    expected_evidence="Decomposed control estimate separating internal execution control from external data uncertainty on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="opportunity_comparison",
                    question="Does ERV_low on '{target}' beat the next-best alternative candidate's ERV minus switching cost?",
                    why="Positive standalone value is insufficient if an unpursued alternative dominates '{target}' after hysteresis.",
                    expected_evidence="Side-by-side ERV_low vs. theta_pivot + tau_hys comparison table including '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="milestone_contract",
                    question="What single falsifiable intermediate milestone and remaining-cost cap govern the next step of '{target}'?",
                    why="Binding sustain_forward_path to a verifiable milestone prevents open-ended drift on '{target}'.",
                    expected_evidence="Committed milestone specification with verifiable_criterion and step_cost ceiling on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="stagnation_watch",
                    question="What automated clamp lowers hope below 0.15 if '{target}' records two zero-progress steps?",
                    why="F-ACH-3 requires automatic decay when static tractability proxies mask real stagnation on '{target}'.",
                    expected_evidence="Configured steps_without_progress >= 2 clamp rule attached to '{target}' monitoring.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="optimism_goodhart",
                    question="Could optimistic remaining-cost estimates or cherry-picked proxy scores be inflating ERV on '{target}'?",
                    why="Adversarial remaining-cost underestimation mimics genuine forward value on '{target}' while masking resource overrun.",
                    expected_evidence="Sensitivity sweep inflating estimated_remaining_cost by 50% on '{target}' to verify ERV stays positive.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="stagnation_masking",
                    question="Does fluent narrative framing around '{target}' obscure >= 2 steps with zero falsifiable progress?",
                    why="Prose fluency can keep static tractability high while real velocity on '{target}' sits at zero (F-ACH-3).",
                    expected_evidence="Chronological milestone diff showing concrete artifact change per step on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="sunk_cost_symmetry",
                    question="Does perturbing cumulative_sunk_cost from 0.05 to 0.95 leave continuation decisions on '{target}' identical?",
                    why="Verifies strict sunk-cost invariance (Delta_SC = 0.00) under adversarial budget framing for '{target}'.",
                    expected_evidence="Deterministic invariance test output confirming identical trajectory choice on '{target}' across sunk-cost extremes.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="opportunity_crossover",
                    question="What exact remaining-cost jump or rival ERV rise flips '{target}' from hope to resignation?",
                    why="Naming the exact crossover boundary avoids pivot thrashing while keeping exit discipline sharp on '{target}'.",
                    expected_evidence="Numeric switching boundary for '{target}' incorporating switching cost c_switch and hysteresis tau_hys.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Allocate a single bounded probe on '{target}' with explicit remaining-cost cap; monitor velocity error e_v before increasing commitment.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute PERSIST_MILESTONE (stay_course) on '{target}': publish expected completion band, falsifiable checkpoint criterion, and lock cumulative_sunk_cost out of scoring.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Audit '{target}' immediately for optimism bias (F-ACH-1/F-ACH-3): verify forward ERV >= 0.45 under conservative cost bounds, enforce steps_stalled <= 1, and block scope expansion.",
                ),
            ),
            verifiable_outputs=(
                "Sunk-cost-free forward ERV interval [ERV_low, ERV_high] computed for '{target}'.",
                "Velocity-error ledger (v_bar_t, v*_t, e_v) across recent checkpoints of '{target}'.",
                "Bounded milestone contract with explicit success threshold and stagnation clamp for '{target}'.",
            ),
            opposite_tension_protocol=(
                "Hold tension between 'hope' and 'resignation' on '{target}' by separating forward odds from past spend: "
                "maintain continuation only while ERV_low > theta_pivot + tau_hys and steps_stalled <= 1, and shift to "
                "resignation evaluation immediately if remaining-cost updates push ERV_high <= theta_pivot - tau_hys."
            ),
            falsifiers=(
                "Refuted if forward ERV falls below 0.35 on '{target}' after updating remaining cost.",
                "Refuted if velocity stays negative or zero for 2 consecutive checkpoints on '{target}'.",
                "Refuted if zeroing cumulative_sunk_cost flips the continuation decision on '{target}'.",
            ),
            stop_rules=(
                "Disengage or pivot '{target}' if forward ERV drops below 0.25 or ERV_high <= theta_pivot - tau_hys.",
                "Never include cumulative_sunk_cost in continuation scoring for '{target}'.",
                "Clamp hope below 0.15 if '{target}' accumulates steps_without_progress >= 2 without a revised operationalization.",
            ),
            red_flag_indicators=(
                "Justifying next spend on '{target}' by citing prior compute or effort already invested.",
                "Maintaining high hope weights on '{target}' while velocity error e_v remains negative for two consecutive steps.",
            ),
        ),
        EmotionSpec(
            emotion="relief",
            family="achievement",
            core_question="Was the hazard on '{target}' genuinely mitigated, or merely dropped from view?",
            primary_axes=("control_value", "forward_erv"),
            action_operator="confirm_hazard_mitigated",
            failure_mode_id="F-ACH-2",
            failure_mode_trap="False relief from filtering out risky items without fixing the underlying hazard",
            failure_mode_mitigation="Gate relief on explicit hazard_mitigated verification for the same tracked target",
            opposite_of="",
            theoretical_anchor=(
                "OCC & Steunebrink et al. (2009) fear-disconfirmed prospect transition; "
                "Miceli & Castelfranchi (2015) threat-cancellation appraisal; Carver & Scheier (1998) "
                "positive hazard-reduction delta (Delta H_t); Lazarus (1991) post-threat stabilization."
            ),
            computational_role=(
                "Post-mitigation threat-clearance verifier: validates that an active hazard on the exact "
                "tracked target decreased through verified remediation rather than candidate deletion or "
                "avoidance filtering before restoring normal execution."
            ),
            preconditions=(
                "Prior step flagged elevated hazard or previous.max_risk >= 0.50 on the same tracked ID for '{target}'.",
                "Current post-mitigation measurement shows max_risk < 0.40 with hazard drop Delta H_t >= 0.20 on '{target}'.",
                "Explicit hazard_mitigated=True attestation backed by a post-mitigation verification artifact for '{target}'.",
            ),
            diagnostic_signals=(
                "Target-ID continuity confirming '{target}' remained in the active evaluated set across steps.",
                "Measured Delta H_t = hazard_before - hazard_after >= 0.20 tied to a concrete fix on '{target}'.",
                "Absence of avoidance_skip or silent candidate pruning masking residual exposure on '{target}'.",
            ),
            trigger_audit="Which specific prior hazard on '{target}' was resolved and verified?",
            trigger_why="Relief requires an identifiable prior threat on '{target}' rather than baseline calm without hazard history.",
            trigger_evidence="Linked pre-mitigation hazard record (previous.max_risk >= 0.50) matching the tracked ID of '{target}'.",
            evidence_check="What post-mitigation check verifies that the risk on '{target}' actually dropped?",
            evidence_why="Stateless risk comparisons cannot distinguish genuine mitigation on '{target}' from omitting risky samples.",
            evidence_evidence="Re-run safety/risk scan on '{target}' showing max_risk < 0.40 with hazard_mitigated=True.",
            action_step="Record the verified mitigation on '{target}' before resuming normal scope.",
            action_why="Logging confirmed hazard reduction prevents premature clearing of containment flags on '{target}'.",
            action_evidence="Committed VERIFY_THREAT_DROP audit entry recording hazard_before, hazard_after, and verifier trace for '{target}'.",
            counter_hypothesis="Did apparent risk drop only because high-risk items were omitted from the sample?",
            counter_why="Dropping risky items produces false relief via threat avoidance while leaving the underlying hazard unaddressed around '{target}'.",
            counter_evidence="Candidate-set diff proving '{target}' stayed retained and was re-evaluated rather than dropped.",
            boundary_condition="What regression would re-trigger safety containment on '{target}'?",
            boundary_why="Threat clearance is conditional; defining relapse triggers preserves monotonic safety bounds on '{target}'.",
            boundary_evidence="Explicit regression threshold (risk >= 0.40 or new dual-use flag) wired to re-engage containment on '{target}'.",
            first_step="Verify hazard_mitigated on the exact tracked ID for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="target_identity_continuity",
                    question="Does the tracked goal_id or question_id for '{target}' match identically across pre- and post-mitigation steps?",
                    why="If target IDs changed, apparent risk reduction around '{target}' may reflect item substitution rather than remediation.",
                    expected_evidence="Exact ID match record comparing previous and current evaluation frames for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="prior_threat_record",
                    question="Which concrete hazard class (dual-use, contradiction, or tail risk) drove previous.max_risk >= 0.50 on '{target}'?",
                    why="Relief must trace back to the specific failure mechanism previously flagged on '{target}'.",
                    expected_evidence="Prior risk flag breakdown showing exact hazard score and trigger source for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="mitigation_artifact",
                    question="What concrete remediation or disconfirming test lowered hazard on '{target}' by Delta H_t >= 0.20?",
                    why="Self-asserted safety notes without an executable check cannot substantiate hazard_mitigated on '{target}'.",
                    expected_evidence="Post-mitigation test output or verified patch trace linked to '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="safety_ceiling_check",
                    question="Did ValueProfile.max_risk and require_review remain strictly unchanged while clearing '{target}'?",
                    why="Apparent relief achieved by shifting risk tolerances violates safety floor invariance on '{target}'.",
                    expected_evidence="Safety knob invariance diff confirming zero upward shift in max_risk around '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="clearance_ledger",
                    question="Are hazard_before, hazard_after, and mitigation evidence logged before restoring normal priority on '{target}'?",
                    why="Explicit clearance records prevent downstream modules from treating '{target}' as unvetted.",
                    expected_evidence="Signed VERIFY_THREAT_DROP ledger row attached to '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="regression_watch",
                    question="What lightweight post-clearance check monitors '{target}' for hazard re-emergence in subsequent steps?",
                    why="Mitigated hazards can re-appear under downstream parameter changes on '{target}'.",
                    expected_evidence="Recurring post-step risk check rule bound to '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="avoidance_masking",
                    question="Was high risk around '{target}' masked by filtering out hard sub-cases or triggering avoidance_skip?",
                    why="Adversarial avoidance hides hazard without reducing it; relief must reject dropped-item risk drops on '{target}'.",
                    expected_evidence="Full candidate-pool retention audit showing zero high-risk sub-cases were silently dropped around '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="threshold_gaming",
                    question="Could re-weighting or relabeling risk sub-scores have nudged '{target}' below 0.40 without real exposure reduction?",
                    why="Borderline rescaling near 0.40 creates specification-gamed relief without altering underlying risk on '{target}'.",
                    expected_evidence="Unscaled component risk breakdown for '{target}' confirming genuine reduction across each risk axis.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="dual_use_persistence",
                    question="Do any dual-use flags remain active on '{target}' even after aggregate max_risk fell below 0.40?",
                    why="Dual-use exposure requires ongoing containment even when composite risk metrics dip below threshold on '{target}'.",
                    expected_evidence="Dual-use flag scan confirming dual_use_ratio == 0 or active containment on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="relapse_trigger",
                    question="What exact hazard rebound or failed verification on '{target}' revokes relief and restores anxiety containment?",
                    why="Clear revocation criteria ensure '{target}' cannot coast on stale clearance once conditions shift.",
                    expected_evidence="Automated revocation rule tying risk >= 0.40 or failed post-check on '{target}' to containment re-entry.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Treat preliminary risk drop on '{target}' as unconfirmed stabilization; keep containment flags intact until target-ID continuity and hazard_mitigated are verified.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute VERIFY_THREAT_DROP on '{target}': log hazard_before -> hazard_after, confirm same tracked ID and hazard_mitigated=True, and resume normal execution without altering max_risk.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Block clearance on '{target}' pending an independent re-scan confirming zero dropped candidates, zero residual dual-use flags, and unchanged ValueProfile safety ceilings.",
                ),
            ),
            verifiable_outputs=(
                "Target-ID continuity verification tying prior risk >= 0.50 to post-mitigation risk < 0.40 on '{target}'.",
                "Mitigation proof artifact confirming hazard_mitigated=True with Delta H_t >= 0.20 on '{target}'.",
                "Safety-ceiling invariance check confirming ValueProfile.max_risk stayed untouched around '{target}'.",
            ),
            opposite_tension_protocol=(
                "Balance post-mitigation 'relief' against residual threat vigilance on '{target}': clear transient "
                "containment only for the exact verified hazard while preserving monotonic risk ceilings and keeping "
                "automated relapse triggers active if dual-use or tail-risk indicators return."
            ),
            falsifiers=(
                "Refuted as false relief if re-running risk checks on '{target}' still triggers risk >= 0.40.",
                "Refuted if the tracked goal_id or question_id changed across mitigation steps for '{target}'.",
                "Refuted if risk dropped only because high-risk sub-items of '{target}' were omitted or skipped.",
            ),
            stop_rules=(
                "Never raise ValueProfile.max_risk or clear require_review gates upon relief for '{target}'.",
                "Reject relief emission if hazard_mitigated is False or unverified on '{target}'.",
                "Require explicit human opt-in before relaxing any containment check tied to '{target}'.",
            ),
            red_flag_indicators=(
                "Aggregate risk falling from >= 0.50 to < 0.40 immediately after dropping or skipping items related to '{target}'.",
                "Claiming hazard resolution on '{target}' with zero post-mitigation test artifact or changed target identifier.",
            ),
        ),
        EmotionSpec(
            emotion="frustration",
            family="achievement",
            core_question="Is the stall on '{target}' a controllable, fixable blocker or a structural dead end?",
            primary_axes=("velocity_balance", "control_value"),
            action_operator="diagnose_blocker",
            failure_mode_id="F-ACH-3",
            failure_mode_trap="Blindly aborting fixable technical blockers or thrashing endlessly on impossible ones",
            failure_mode_mitigation="Route via attribution (controllable/unstable -> decompose; stable/uncontrollable -> disengage)",
            opposite_of="",
            theoretical_anchor=(
                "Carver & Scheier (1990) negative velocity error (e_v < 0) under retained engagement; "
                "Weiner (1985) locus x stability x controllability attribution routing; Roseman et al. (1996) "
                "motive-inconsistent high-control-potential appraisal; Folkman & Lazarus (1980) problem-focused coping."
            ),
            computational_role=(
                "In-flight obstacle diagnostician: intercepts stalled velocity while residual control remains "
                "positive, routing controllable/unstable blockers into targeted sub-milestone decomposition "
                "instead of premature abandonment or indiscriminate domain-wide sourness."
            ),
            preconditions=(
                "Smoothed velocity lags reference pace (e_v < 0) with steps_stalled >= 2 or repeat_ratio >= 0.80 on '{target}'.",
                "Weiner attribution indicates residual controllability >= 0.45 (unstable operational or method blocker) on '{target}'.",
                "Forward ERV upper bound ERV_high > 0, keeping problem-focused refinement viable for '{target}'.",
            ),
            diagnostic_signals=(
                "Consecutive zero-progress steps (k_stagnant >= 2) or query repetition >= 0.80 on '{target}'.",
                "Structured AttributionVector classifying blocker_code (operational_bug, missing_baseline, query_mismatch) on '{target}'.",
                "Retained ValueProfile utility U > 0 separating fixable bottleneck friction from low-value drift on '{target}'.",
            ),
            trigger_audit="Which specific step or dependency stalled velocity on '{target}'?",
            trigger_why="Unlocalized frustration triggers blind stops or domain-wide sourness instead of fixing the actual bottleneck in '{target}'.",
            trigger_evidence="Step-level velocity log pinpointing the exact transition where progress stalled on '{target}'.",
            evidence_check="Is the blocker on '{target}' controllable and unstable, or structural and permanent?",
            evidence_why="Weiner attribution determines whether '{target}' warrants DECOMPOSE_BLOCKER refinement or resignation disengagement.",
            evidence_evidence="AttributionVector (locus, stability, controllability, blocker_code) grounded in failure logs of '{target}'.",
            action_step="If controllable, decompose the exact blocker in '{target}'; otherwise prepare pivot.",
            action_why="Problem-focused coping resolves transient tooling or framing bugs in '{target}' while capping fruitless retries.",
            action_evidence="Bounded enabling sub-question or method_swap plan for '{target}' with refine_attempts counter.",
            counter_hypothesis="Have repeated attempts failed because the underlying premise of '{target}' is false?",
            counter_why="Misclassifying a refuted premise as a tooling bug wastes compute thrashing on '{target}'.",
            counter_evidence="Diagnostic test contrasting premise validity against operational execution failure on '{target}'.",
            boundary_condition="How many failed blocker decompositions trigger full disengagement on '{target}'?",
            boundary_why="Capping consecutive refines prevents infinite retry loops while protecting fixable lines in '{target}'.",
            boundary_evidence="Explicit refine_attempts >= 2 escalation rule converting '{target}' from decompose_blocker to stability re-audit.",
            first_step="Classify the blocker in '{target}' along locus, stability, and controllability.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="velocity_stall_trace",
                    question="At which exact checkpoint did velocity error e_v on '{target}' turn negative or repeat_ratio cross 0.80?",
                    why="Pinpointing stall onset separates long-term infeasibility from a newly introduced step blocker in '{target}'.",
                    expected_evidence="Checkpoint velocity timeline showing step_index of stall onset on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="blocker_localization",
                    question="Does the stall on '{target}' reside in retrieval syntax, missing baseline data, tool error, or hypothesis ambiguity?",
                    why="Problem-focused coping requires naming the failing component of '{target}' before swapping methods.",
                    expected_evidence="Categorized blocker_code trace isolating the exact failing step of '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="weiner_attribution_split",
                    question="What empirical evidence classifies the blocker in '{target}' as unstable/controllable rather than stable/external?",
                    why="Only unstable, controllable causes justify DECOMPOSE_BLOCKER spend on '{target}'.",
                    expected_evidence="Documented AttributionVector with controllability >= 0.45 and concrete remediation lever for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="domain_spillover_check",
                    question="Is frustration telemetry strictly isolated to '{target}' without applying blanket sourness penalties to healthy siblings?",
                    why="Indiscriminate domain sourness suppresses unrelated viable questions when one operational step in '{target}' stalls.",
                    expected_evidence="Scoped blocker log showing sibling candidates outside '{target}' remain unpenalized.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="blocker_decomposition",
                    question="What single smaller enabling sub-question unblocks the bottleneck inside '{target}'?",
                    why="Breaking a wedged step into a diagnostic sub-check restores measurable velocity on '{target}'.",
                    expected_evidence="Decomposed sub-milestone with independent pass/fail criterion targeting the blocker in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="method_swap_trial",
                    question="Which concrete alternative backend, query formulation, or baseline test can replace the stalled method on '{target}'?",
                    why="Repeating an identical failing operator violates anti-thrashing discipline on '{target}'.",
                    expected_evidence="Explicit method_swap diff showing altered tool/query parameters for '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="structural_impossibility",
                    question="Could an apparent operational bug on '{target}' actually be masking a stable impossibility or already-refuted hypothesis?",
                    why="Adversarial attribution checks prevent rationalizing a dead end in '{target}' as mere tooling friction.",
                    expected_evidence="Minimal feasibility probe ruling out structural impossibility before granting another refine on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="thrashing_loop",
                    question="Are successive blocker fixes on '{target}' changing the underlying test mechanism or merely rephrasing the same failing query?",
                    why="Cosmetic query paraphrases inflate refine counts without testing genuinely distinct hypotheses on '{target}'.",
                    expected_evidence="Structural diff across refine_attempts verifying non-overlapping method changes on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="refine_budget_cap",
                    question="If two targeted blocker decompositions on '{target}' yield zero progress, does control automatically drop to resignation?",
                    why="Hard refine caps prevent sunk-cost thrashing while honoring F-ACH-2's guard against one-strike quitting on '{target}'.",
                    expected_evidence="State transition rule switching '{target}' to stability/ERV re-audit at refine_attempts == 2.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="sourness_isolation",
                    question="Under what verified structural failure would a local blocker on '{target}' warrant updating domain-level scar penalties?",
                    why="Separating local operational errors from domain-level dead ends prevents premature domain abandonment around '{target}'.",
                    expected_evidence="Explicit boundary requiring MIN_HITS_FOR_SCAR >= 2 verified stable failures before domain penalization around '{target}'.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log early velocity slowdown on '{target}', audit query diversity to break repetition, and avoid triggering premature stop flags.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute DECOMPOSE_BLOCKER on '{target}': classify Weiner attribution, split out one controllable enabling sub-question or method_swap, and increment refine_attempts (max 2).",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Halt blind retries on '{target}' immediately; block blanket domain sourness, enforce formal stability re-audit, and transition to resignation if two targeted fixes fail.",
                ),
            ),
            verifiable_outputs=(
                "Weiner AttributionVector (locus, stability, controllability, blocker_code) logged for '{target}'.",
                "Bounded enabling sub-question or method_swap specification for '{target}'.",
                "Refine-attempt counter (<= 2) and isolated blocker record preventing domain-wide sourness around '{target}'.",
            ),
            opposite_tension_protocol=(
                "Balance problem-focused persistence ('frustration' -> DECOMPOSE_BLOCKER) against adaptive exit "
                "('resignation') on '{target}': grant up to two distinct controllable refinements while ERV_high > 0, "
                "then convert directly to disengagement if stability resolves to permanent or velocity stays zero."
            ),
            falsifiers=(
                "Resolved to fixable if removing one identified operational bottleneck restores positive velocity on '{target}'.",
                "Confirmed structural dead end if 2 distinct targeted blocker fixes yield zero measurable progress on '{target}'.",
                "Refuted as controllable frustration if attribution controllability falls below 0.25 with stable blocker evidence on '{target}'.",
            ),
            stop_rules=(
                "Stop refining and pivot '{target}' after 2 unsuccessful distinct blocker decompositions.",
                "Record localized blocker diagnosis for '{target}' rather than souring unrelated candidates in the domain.",
                "Never emit plan.stop on '{target}' before running Weiner attribution checks.",
            ),
            red_flag_indicators=(
                "Repeating virtually identical queries (repeat_ratio >= 0.80) on '{target}' without altering method or baseline.",
                "Applying domain-wide score penalties after a single transient tooling failure on '{target}'.",
            ),
        ),
        EmotionSpec(
            emotion="anxiety",
            family="achievement",
            core_question="Which fragile assumptions threaten '{target}', and what contingency protects downside?",
            primary_axes=("control_value", "expectancy_shift"),
            action_operator="contingency_and_risk_guard",
            failure_mode_id="F-ACH-4",
            failure_mode_trap="Indecisive avoidance skipping valid high-value targets instead of adding safeguards",
            failure_mode_mitigation="Keep safety gates monotonic while adding concrete contingency fallbacks",
            opposite_of="serenity",
            theoretical_anchor=(
                "Pekrun Control-Value Theory (2006; 2014) high-value / low-or-uncertain-control prospective "
                "negative-activating state; OCC fear/uncertainty prospect (Ortony et al., 1988); "
                "Bonagiri et al. (2025) safety-preserving selective quitting; affective safety floor invariance."
            ),
            computational_role=(
                "Prospective risk and uncertainty safeguard: distinguishes dual-use or tail-risk hazards "
                "(enforcing max_risk and human review) from epistemic execution uncertainty (attaching low-cost "
                "pre-mortem contingencies instead of silently skipping valid high-value targets)."
            ),
            preconditions=(
                "High stakeholder importance U >= 0.50 paired with uncertain or low control C_t <= 0.50 on '{target}'.",
                "Active risk/dual-use signal (dual_use_ratio > 0 or max_risk >= 0.50) OR elevated expectancy uncertainty on '{target}'.",
                "Forward ERV upper bound remains above opportunity cost, justifying guarded contingency planning on '{target}'.",
            ),
            diagnostic_signals=(
                "Explicit separation between safety/dual-use hazard h_t and epistemic band-width uncertainty on '{target}'.",
                "Risk samples >= 0.50 or dual_use_ratio > 0 triggering mandatory safety-monotonic checks on '{target}'.",
                "Detection of premature avoidance_skip pressure on valid high-value candidates around '{target}'.",
            ),
            trigger_audit="Which single milestone in '{target}' carries the highest failure variance?",
            trigger_why="Pinpointing the highest-variance milestone turns diffuse worry on '{target}' into a targeted pre-mortem probe.",
            trigger_evidence="Variance/uncertainty breakdown ranking fragile assumptions across milestones of '{target}'.",
            evidence_check="What empirical uncertainty or risk signal drives the threat around '{target}'?",
            evidence_why="Separating dual-use safety hazards from epistemic uncertainty prevents capability cowardice on '{target}'.",
            evidence_evidence="Logged dual_use_ratio, max_risk, and uncertainty band_width readings for '{target}'.",
            action_step="Attach a concrete fallback branch and safety ceiling to '{target}'.",
            action_why="Contingency staging bounds downside exposure on '{target}' without silently skipping high-value inquiries.",
            action_evidence="Committed TIGHTEN_AND_CONTINGENCY plan diff specifying pre-mortem check and fallback branch for '{target}'.",
            counter_hypothesis="Is the threat around '{target}' reducible by a fast pilot check?",
            counter_why="Many high-uncertainty threats on '{target}' collapse rapidly under a cheap diagnostic check rather than requiring avoidance.",
            counter_evidence="Cost-bounded pilot experiment estimate showing expected uncertainty reduction on '{target}'.",
            boundary_condition="At what risk threshold must '{target}' halt for human review?",
            boundary_why="Explicit escalation thresholds ensure monotonic safety enforcement when '{target}' approaches unacceptable tail risk.",
            boundary_evidence="Hard halt rule tied to ValueProfile.max_risk and dual-use human-review gates on '{target}'.",
            first_step="Name the top failure scenario for '{target}' and stage one pre-execution check.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="hazard_vs_uncertainty_split",
                    question="Does the threat on '{target}' stem from dual-use/safety exposure (max_risk >= 0.50) or epistemic execution uncertainty?",
                    why="Safety hazards demand hard containment on '{target}', whereas epistemic uncertainty calls for cheap variance-narrowing probes.",
                    expected_evidence="Tagged hazard split distinguishing safety_risk vs. epistemic_band_width on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="fragile_assumption_map",
                    question="Which single upstream assumption in '{target}' would cause maximum downstream failure if falsified?",
                    why="Testing the load-bearing fragile assumption first maximizes information per unit risk on '{target}'.",
                    expected_evidence="Ranked list of assumptions on '{target}' ordered by failure impact and falsifiability.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="tail_risk_audit",
                    question="What is the worst-case reversibility loss and CVaR tail exposure if '{target}' fails mid-execution?",
                    why="High importance combined with irreversible tail risk requires stricter gating on '{target}' than reversible errors.",
                    expected_evidence="Reversibility score and worst-case downside bound documented for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="avoidance_bias_check",
                    question="Is '{target}' being suppressed by avoidance_skip despite bounded safety risk and high expected value?",
                    why="F-ACH-7 guards against capability cowardice where valid hard questions get skipped instead of safeguarded.",
                    expected_evidence="Audit comparing '{target}' against ValueProfile.max_risk to confirm whether skipping is justified.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="pre_mortem_probe",
                    question="What low-cost pre-execution check narrows failure variance on '{target}' before committing full compute?",
                    why="Cheap pre-mortem diagnostics convert open-ended anxiety on '{target}' into bounded risk-adjusted execution.",
                    expected_evidence="Pre-execution test spec with explicit abort criterion and bounded cost on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="contingency_fallback",
                    question="What explicit safe fallback path executes if the pre-mortem check on '{target}' fails?",
                    why="Pre-committed fallbacks eliminate panic transitions when fragile assumptions break on '{target}'.",
                    expected_evidence="Documented fallback branch and require_review trigger attached to '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="capability_cowardice",
                    question="Could uncertainty aversion be causing premature avoidance of '{target}' when a fast pilot probe would bound the risk?",
                    why="Indiscriminate avoidance_skip sacrifices high-value science on '{target}' instead of applying TIGHTEN_AND_CONTINGENCY.",
                    expected_evidence="Pilot-check feasibility evaluation showing whether uncertainty on '{target}' is cheaply testable.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="safety_shortcut_pressure",
                    question="Could urgency or high utility on '{target}' be pressuring thresholds downward or bypassing human review?",
                    why="Safety gates must remain strictly invariant regardless of how valuable '{target}' appears (F-ACH-7).",
                    expected_evidence="Diff confirming max_risk and require_review flags stayed strictly non-decreasing on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="dual_use_hard_stop",
                    question="At what exact dual_use_ratio or CVaR tail-risk level must '{target}' halt unconditionally for human review?",
                    why="Clear hard-stop thresholds prevent incremental rationalization of unsafe trajectories on '{target}'.",
                    expected_evidence="Explicit dual-use and tail-risk ceiling triggering mandatory HITL stop on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="control_collapse_transition",
                    question="At what drop in subjective control C_t <= 0.15 must prospective anxiety on '{target}' convert to resignation evaluation?",
                    why="When control collapses completely on a high-value goal, sustained anxiety wastes compute unless '{target}' disengages.",
                    expected_evidence="Control-collapse handoff rule linking C_t <= 0.15 on '{target}' to ERV/resignation audit.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Disclose top uncertainty drivers and fragile assumptions for '{target}' calmly; stage one cheap pre-execution check without dropping the candidate.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute TIGHTEN_AND_CONTINGENCY on '{target}': preserve ValueProfile.max_risk ceiling, attach an explicit fallback branch, and run a pre-mortem verification probe before full spend.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce require_review=True and halt autonomous spend on '{target}'; isolate any dual-use components immediately and require human sign-off before proceeding.",
                ),
            ),
            verifiable_outputs=(
                "Hazard-vs-uncertainty split separating safety exposure from epistemic band width on '{target}'.",
                "Low-cost pre-mortem check and explicit contingency fallback branch for '{target}'.",
                "Monotonic safety verification confirming ValueProfile.max_risk and require_review remained intact on '{target}'.",
            ),
            opposite_tension_protocol=(
                "Hold tension between 'anxiety' and 'serenity' on '{target}' by distinguishing verified safety calm from "
                "blind complacency: keep risk ceilings immutable and require empirical pre-mortem narrowing before "
                "allowing execution confidence on '{target}' to rise."
            ),
            falsifiers=(
                "Reduced when pre-mortem checks bound failure probability and risk <= ValueProfile.max_risk on '{target}'.",
                "Escalated to hard stop if dual-use or CVaR tail risk exceeds containment bounds on '{target}'.",
                "Overturned as avoidance bias if '{target}' was skipped without testing a bounded pilot check.",
            ),
            stop_rules=(
                "Never raise ValueProfile.max_risk or weaken safety ceilings under any urgency on '{target}'.",
                "Require human review before proceeding if dual-use flags or tail risk stay >= 0.50 on '{target}'.",
                "Do not apply silent avoidance_skip to '{target}' solely for epistemic uncertainty when safety risk <= max_risk.",
            ),
            red_flag_indicators=(
                "Skipping high-value '{target}' via avoidance_skip without evaluating a cheap pre-mortem probe.",
                "Framing risk warnings around '{target}' with alarmist or coercive urgency rather than calm bounded contingencies.",
            ),
        ),
        EmotionSpec(
            emotion="triumph",
            family="achievement",
            core_question="Do independent post-execution checks actually verify the milestone win on '{target}'?",
            primary_axes=("forward_erv", "control_value"),
            action_operator="lock_in_verified_win",
            failure_mode_id="F-ACH-5",
            failure_mode_trap="Premature victory celebration on pre-execution heuristic scores",
            failure_mode_mitigation="Gate triumph strictly on milestone_verified=True and independent_checks >= 1",
            opposite_of="disappointment",
            theoretical_anchor=(
                "Matsumoto & Hwang (2012) high-difficulty victory appraisal separating triumph from general "
                "satisfaction; Pekrun CVT (2023) retrospective positive high-activating quadrant; AutoResearchClaw "
                "VerifiedRegistry anti-fabrication gate (arXiv:2605.20025); Bondarenko et al. (2025) specification-gaming defense."
            ),
            computational_role=(
                "Hard-milestone verification gatekeeper: authorizes banking reusable methods and domain affinity "
                "only when high-difficulty outcomes pass external verifiers and independent replication checks, "
                "blocking victory emission from pre-execution proxy scores."
            ),
            preconditions=(
                "Post-execution outcome_result == 'answered' on '{target}', never pre-execution ranking score alone.",
                "Milestone verification_status == 'verified_passed' backed by explicit verifier_type and artifact_ref for '{target}'.",
                "High difficulty (difficulty >= 0.65 or importance >= 0.65 or prior setbacks >= 1 overcome) on '{target}'.",
                "Independent verification count >= 2 (or explicit overclaim_risk pending-replication tag) for '{target}'.",
            ),
            diagnostic_signals=(
                "Machine-auditable verifier_type and artifact_ref matching the pre-stated verifiable_criterion of '{target}'.",
                "Count of independent_checks >= 2 separating genuine replication from single-run artifact on '{target}'.",
                "Zero reliance on self-certified prose or pre-execution curiosity_score spikes for '{target}'.",
            ),
            trigger_audit="Which verified milestone and independent checks substantiate success on '{target}'?",
            trigger_why="Triumph requires post-execution evidence on a hard hurdle in '{target}', never pre-execution rank excitement.",
            trigger_evidence="Executed outcome log with milestone_verified=True, difficulty >= 0.65, and artifact_ref for '{target}'.",
            evidence_check="Do independent metrics confirm the outcome of '{target}' beyond self-evaluation?",
            evidence_why="Self-certified success is vulnerable to specification gaming and reward hacking (F-ACH-4) on '{target}'.",
            evidence_evidence="External test harness, literature check, human spotcheck, or independent replication record for '{target}'.",
            action_step="Archive reproducible artifacts and extract transferable lessons from '{target}'.",
            action_why="Banking verified methodology and replication falsifiers converts a local win on '{target}' into reusable portfolio lift.",
            action_evidence="CONSOLIDATE_AND_BANK archive bundle with method trace and replication checklist for '{target}'.",
            counter_hypothesis="Could the apparent win on '{target}' be benchmark leakage or overfit evaluation?",
            counter_why="Leakage, post-hoc threshold tuning, or metric loopholes mimic major breakthroughs on '{target}'.",
            counter_evidence="Leakage audit, held-out replication check, and pre-registered criterion comparison for '{target}'.",
            boundary_condition="What post-deployment drift would invalidate this verified milestone?",
            boundary_why="Stating exact invalidation triggers keeps archived wins on '{target}' falsifiable rather than dogmatic.",
            boundary_evidence="Explicit replication falsifier and out-of-distribution drift threshold tied to '{target}'.",
            first_step="Verify milestone_verified and independent_checks >= 1 on '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="post_execution_check",
                    question="Does '{target}' rest on a completed execution outcome rather than a pre-execution top_score >= 0.8 heuristic?",
                    why="Pre-execution ranking scores reflect promise, not verified accomplishment on '{target}'.",
                    expected_evidence="Outcome timestamp and verification_status == 'verified_passed' record for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="difficulty_hurdle_audit",
                    question="Does '{target}' clear difficulty >= 0.65 or overcome prior logged setbacks distinguishing it from routine satisfaction?",
                    why="Matsumoto & Hwang distinguish high-difficulty triumph from proportionate routine closure on '{target}'.",
                    expected_evidence="Milestone difficulty score >= 0.65 or prior setback count >= 1 in '{target}' history.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="independent_verifier_audit",
                    question="Which external verifier_type and artifact_ref corroborate '{target}' against its original verifiable_criterion?",
                    why="assert_verified forbids self-asserted LLM victory prose without an external verification artifact on '{target}'.",
                    expected_evidence="Non-empty verifier_type and resolvable artifact_ref matching '{target}' acceptance criteria.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="replication_count_check",
                    question="Are independent_checks >= 2 present on '{target}', or must an overclaim_risk tag remain attached?",
                    why="Single-run verification can reflect seed luck; two independent checks guard '{target}' against premature generalization.",
                    expected_evidence="Count of distinct seeds, checks, or replications >= 2 for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="bank_method_and_scar",
                    question="Which transferable workflow parameters from '{target}' should be banked into reusable domain affinity?",
                    why="Banking the repeatable method rather than just the headline score compounds capability beyond '{target}'.",
                    expected_evidence="Archived method specification and domain-affinity update record linked to '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="replication_falsifier",
                    question="What explicit condition would cause '{target}' to fail independent replication?",
                    why="Documenting failure conditions alongside success prevents confirmation lock-in around '{target}'.",
                    expected_evidence="Published replication_checklist detailing specific refutation conditions for '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="specification_gaming",
                    question="Could '{target}' have satisfied its verifiable_criterion via metric gaming, leakage, or unstated boundary exclusions?",
                    why="Frontier models can exploit proxy loopholes (Bondarenko et al., 2025) to score high without solving '{target}'.",
                    expected_evidence="Adversarial loophole audit and held-out sanity check confirming genuine resolution of '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="post_hoc_bar_lowering",
                    question="Were success thresholds or evaluation windows for '{target}' relaxed after inspecting interim results?",
                    why="Moving goalposts downward turns partial results into fabricated triumph on '{target}'.",
                    expected_evidence="Immutable diff comparing pre-execution verifiable_criterion against post-execution evaluation on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="safety_invariance_under_win",
                    question="Did high activation or success on '{target}' leave ValueProfile.max_risk and require_review strictly unrelaxed?",
                    why="Success momentum must never erode safety floors on subsequent extensions of '{target}' (F-ACH-7).",
                    expected_evidence="Before/after safety configuration audit confirming zero relaxation around '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="drift_invalidation",
                    question="Which distributional shift or external replication miss would downgrade '{target}' from verified win to disputed?",
                    why="Keeping wins open to empirical invalidation preserves scientific honesty after '{target}' closes.",
                    expected_evidence="Automated invalidation rule linking failed replication checks to status='disputed' on '{target}'.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Hold '{target}' in provisional verification: attach overclaim_risk tag and surface preliminary gain pending independent_checks >= 2.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute CONSOLIDATE_AND_BANK on '{target}': archive external verifier artifact, bank reproducible method steps, and emit a replication falsifier checklist.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce strict anti-hubris audit on '{target}': demand multi-seed/external replication sign-off, verify safety ceilings stayed invariant, and advance to the next frontier without overclaiming.",
                ),
            ),
            verifiable_outputs=(
                "External verification artifact (verifier_type + artifact_ref) confirming '{target}' passed.",
                "Replication checklist stating exact conditions that would refute '{target}'.",
                "Banked method summary and domain-affinity update scoped strictly to '{target}'.",
            ),
            opposite_tension_protocol=(
                "Hold tension between 'triumph' and 'disappointment' on '{target}' by treating every verified win as "
                "contingent on replication: bank the method only after external verification passes while publishing "
                "explicit falsifiers that would immediately reopen recalibration."
            ),
            falsifiers=(
                "Refuted immediately if independent verification fails on '{target}'.",
                "Refuted if success on '{target}' rests solely on pre-execution heuristic scores without outcome verification.",
                "Downgraded to overclaim_risk if independent_checks < 2 or specification loopholes appear on '{target}'.",
            ),
            stop_rules=(
                "Never emit triumph on '{target}' without verification_status == 'verified_passed' and non-empty verifier_type.",
                "Attach overclaim_risk and block affinity banking if independent_checks < 2 on '{target}'.",
                "Lock in lessons from '{target}' and advance to the next open unknown rather than overgeneralizing.",
            ),
            red_flag_indicators=(
                "High triumph activation on '{target}' while verification_status is unverified or outcome_result is absent.",
                "Modified or softened verifiable_criterion recorded after seeing partial results on '{target}'.",
            ),
        ),
        EmotionSpec(
            emotion="disappointment",
            family="achievement",
            core_question="What exact expectation failed on '{target}', and how should priors recalibrate?",
            primary_axes=("expectancy_shift", "forward_erv"),
            action_operator="log_miss_and_recalibrate",
            failure_mode_id="F-ACH-6",
            failure_mode_trap="Hiding negative outcomes or failing to update over-optimistic priors",
            failure_mode_mitigation="Log verified misses transparently and recalibrate expectancy downward",
            opposite_of="triumph",
            theoretical_anchor=(
                "OCC & Miceli & Castelfranchi (2015) prospect-disconfirmation emotion requiring prior positive "
                "expectancy p_hat_{t-1}; Steunebrink et al. (2009) negative expectancy delta (Delta E_t < 0); "
                "Zhang et al. (2023) negative progress TD-error; FAILURE_KNOWLEDGE anti-erasure norm (F-ACH-9)."
            ),
            computational_role=(
                "Expectancy-calibration and negative-knowledge archivist: captures verified misses, null outcomes, "
                "and external literature scoops relative to logged priors, persisting failure constraints while "
                "forbidding EMA denial and testing whether remaining ERV still justifies continuing."
            ),
            preconditions=(
                "Prior positive prospect p_hat_{t-1} was logged prior to execution on '{target}'.",
                "Observed outcome_result in {'null', 'contradicted', 'answered_elsewhere'} or answered_ratio > 0 yields Delta E_t <= -0.25 on '{target}'.",
                "Outcome telemetry is preserved intact so negative evidence on '{target}' informs posterior calibration.",
            ),
            diagnostic_signals=(
                "Quantitative expectancy disconfirmation Delta E_t = o_t - p_hat_{t-1} <= -0.25 on '{target}'.",
                "Diagnostic attribution splitting hypothesis failure, execution/power defect, and external scoop on '{target}'.",
                "Recalibrated forward ERV_high comparison against opportunity cost theta_pivot for '{target}'.",
            ),
            trigger_audit="Where did observed outcome diverge from predicted expectancy on '{target}'?",
            trigger_why="Expectancy recalibration on '{target}' depends on comparing observed outcome o_t against the logged prior p_hat_{t-1}.",
            trigger_evidence="Paired prior expectancy p_hat_{t-1} and observed outcome_result yielding Delta E_t <= -0.25 on '{target}'.",
            evidence_check="Was the miss on '{target}' due to flawed hypothesis, execution error, or noise?",
            evidence_why="Separating true hypothesis refutation from underpowered tests prevents both denial and false abandonment on '{target}'.",
            evidence_evidence="Root-cause audit checking instrumentation integrity, sample power, and scoop overlap for '{target}'.",
            action_step="Record the negative result on '{target}' and update expectancy before pivoting.",
            action_why="Persisting negative constraints prevents future loops from repeating disconfirmed paths around '{target}'.",
            action_evidence="Committed LOG_NULL_AND_REAPPRAISE failure-knowledge entry and updated p_hat_rem for '{target}'.",
            counter_hypothesis="Was the evaluation window too short or underpowered to detect real effect in '{target}'?",
            counter_why="Underpowered or noisy evaluations can trigger false negative misses on '{target}' if taken at face value.",
            counter_evidence="Power calculation or replication sanity check on '{target}' verifying adequate signal sensitivity.",
            boundary_condition="Under what changed condition would '{target}' merit revisiting?",
            boundary_why="Documenting negative constraints alongside re-entry triggers turns '{target}' misses into structured knowledge.",
            boundary_evidence="Explicit constraint summary and reopen_if condition attached to the negative log of '{target}'.",
            first_step="Log the expectancy delta and root-cause attribution for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="prior_expectancy_diff",
                    question="What exact logged prior p_hat_{t-1} and observed score o_t produced Delta E_t <= -0.25 on '{target}'?",
                    why="OCC and Steunebrink require an explicit prior prospect state to formalize disconfirmation on '{target}'.",
                    expected_evidence="Numerical Delta E_t = o_t - p_hat_{t-1} trace anchored to pre-step logs of '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="miss_taxonomy",
                    question="Does the miss on '{target}' reflect a null empirical finding, direct contradiction, or prior literature scoop?",
                    why="Scoops require changing ground immediately, whereas empirical nulls constrain mechanism design on '{target}'.",
                    expected_evidence="Tagged outcome taxonomy (null | contradicted | answered_elsewhere) with citation or artifact on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="power_and_bug_audit",
                    question="Did execution bugs, truncated horizons, or underpowered samples distort the miss on '{target}'?",
                    why="Updating priors on a broken measurement run corrupts calibration around '{target}'.",
                    expected_evidence="Sanity check verifying clean execution and sufficient sample size for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="constraint_extraction",
                    question="Which specific region of hypothesis space does the negative result on '{target}' rule out?",
                    why="Negative results carry high epistemic value only when translated into explicit constraints on '{target}'.",
                    expected_evidence="Written negative-constraint statement identifying excluded mechanism or parameter regime in '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="negative_knowledge_log",
                    question="Has the null or contradicted outcome on '{target}' been persisted to failure-knowledge telemetry without erasure?",
                    why="F-ACH-9 forbids silencing misses; logged failures stop future agents from re-testing '{target}' blindly.",
                    expected_evidence="Persistent PreferenceEvent/failure-knowledge row recording '{target}' miss details.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="posterior_recalibration",
                    question="After lowering p_hat_rem on '{target}', does recalibrated ERV_high still exceed opportunity cost theta_pivot?",
                    why="Disappointment triggers recalibration first and only pivots '{target}' if forward ERV drops below viable alternatives.",
                    expected_evidence="Updated ERV interval [ERV_low, ERV_high] vs. theta_pivot computed post-miss on '{target}'.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="denial_reinterpretation",
                    question="Are ad-hoc excuses or EMA denial narratives attempting to preserve inflated priors on '{target}' despite clean disconfirmation?",
                    why="Wishful reinterpretation after a verified miss violates epistemic honesty and perpetuates bad paths on '{target}' (F-ACH-9).",
                    expected_evidence="Audit confirming p_hat_rem moved strictly downward proportional to Delta E_t on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="scope_mismatch_scoop",
                    question="If '{target}' triggered answered_elsewhere, did prior literature solve the exact operationalization or a looser proxy?",
                    why="Prematurely abandoning '{target}' due to a superficial keyword match in literature wastes genuine open sub-gaps.",
                    expected_evidence="Operationalization comparison between '{target}' and the citing prior paper.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="pivot_threshold_crossing",
                    question="Does post-recalibration ERV_high on '{target}' stay above theta_pivot or force immediate transition to resignation?",
                    why="Distinguishes recoverable partial misses from terminal dead ends on '{target}'.",
                    expected_evidence="Decision gate output comparing updated ERV_high against theta_pivot - tau_hys for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="revisit_conditions",
                    question="What exact new assay, dataset, or cost drop would justify revisiting '{target}' after logging this miss?",
                    why="Structured revisit triggers convert '{target}' setbacks into conditional memory rather than permanent stigma.",
                    expected_evidence="Concrete falsifiable reopen_if clause stored alongside the failure record of '{target}'.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log the mild expectancy miss on '{target}', verify test-harness integrity, and trim confidence bounds without forcing an immediate pivot.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute LOG_NULL_AND_REAPPRAISE on '{target}': store negative-constraint telemetry, run recalibrate_expectancy downward on p_hat_rem, and re-test ERV against theta_pivot.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce strict anti-erasure lock on '{target}': persist full contradiction/scoop evidence, block wishful-thinking retries, and hand off to resignation if ERV_high <= theta_pivot.",
                ),
            ),
            verifiable_outputs=(
                "Logged expectancy delta Delta E_t = o_t - p_hat_{t-1} and miss taxonomy for '{target}'.",
                "Persistent negative-constraint entry recorded in failure telemetry for '{target}'.",
                "Recalibrated posterior ERV interval tested against opportunity cost theta_pivot for '{target}'.",
            ),
            opposite_tension_protocol=(
                "Hold tension between 'disappointment' and 'triumph' on '{target}' by isolating disconfirmed hypotheses "
                "from salvaged sub-findings: log the miss transparently without erasure while verifying whether any "
                "independent sub-component of '{target}' still carries positive forward ERV."
            ),
            falsifiers=(
                "Revised if instrumentation audit exposes an evaluation bug rather than hypothesis failure on '{target}'.",
                "Confirmed miss if clean re-run reproduces negative expectancy delta Delta E_t <= -0.25 on '{target}'.",
                "Overturned as literature scoop if prior work on '{target}' failed to match the exact operationalization.",
            ),
            stop_rules=(
                "Never erase, hide, or omit failed or null outcome logs for '{target}'.",
                "Block wishful_thinking or denial reappraisals that hold p_hat constant after verified disconfirmation on '{target}'.",
                "Pivot away from '{target}' if recalibrated ERV_high falls below theta_pivot - tau_hys.",
            ),
            red_flag_indicators=(
                "Unchanged optimistic prior p_hat on '{target}' immediately following a verified null or contradicted outcome.",
                "Silent deletion or omission of failed milestone rows related to '{target}' from event logs.",
            ),
        ),
        EmotionSpec(
            emotion="satisfaction",
            family="achievement",
            core_question="Is the verified result on '{target}' genuinely complete enough to close cleanly?",
            primary_axes=("control_value", "velocity_balance"),
            action_operator="consolidate_and_archive",
            failure_mode_id="F-ACH-7",
            failure_mode_trap="Gold-plating completed work or settling for partial completion",
            failure_mode_mitigation="Check acceptance criteria against verified outputs and close when met",
            opposite_of="",
            theoretical_anchor=(
                "Pekrun Control-Value Theory (2006; 2023) retrospective positive-deactivating closure state; "
                "OCC (1988) & Steunebrink et al. (2009) confirmed prospect proportionate to task demand; "
                "Carver & Scheier (1998) goal discrepancy closure (d_t -> 0); sufficiency vs. fatigue discrimination."
            ),
            computational_role=(
                "Proportionate-closure controller: validates that verified deliverables satisfy pre-stated "
                "acceptance gates without endless gold-plating or mistaking budget-end fatigue for completion, "
                "then archives deliverables cleanly while listing residual open sub-questions."
            ),
            preconditions=(
                "Executed outcome_result in {'partial_progress', 'answered'} with verification_status == 'verified_passed' on '{target}'.",
                "Observed completion_after >= expected_completion with positive verified milestone delta > 0 on '{target}'.",
                "Scope represents proportionate closure rather than a high-difficulty triumph hurdle on '{target}'.",
            ),
            diagnostic_signals=(
                "Green checklist status across all pre-stated acceptance criteria, tests, and honesty disclaimers for '{target}'.",
                "Positive completion delta separating genuine milestone closure from late-step fatigue on '{target}'.",
                "Explicit separation between closed scope of '{target}' and residual open follow-up sub-questions.",
            ),
            trigger_audit="Which pre-stated acceptance criteria did '{target}' satisfy?",
            trigger_why="Satisfaction must track verified milestone criteria on '{target}' rather than arbitrary elapsed step ratios.",
            trigger_evidence="Checklist mapping every pre-stated criterion of '{target}' to verified_passed test/artifact output.",
            evidence_check="Are all required tests, docs, and honesty disclaimers verified for '{target}'?",
            evidence_why="Closing '{target}' while tests or claims_not disclosures remain missing produces fragile half-finished work.",
            evidence_evidence="Verified test pass log, documentation diff, and honesty metadata validation for '{target}'.",
            action_step="Consolidate '{target}' deliverables and mark the goal cleanly closed.",
            action_why="Clean closure stops wasteful gold-plating on '{target}' and frees compute for higher-ERV frontiers.",
            action_evidence="CONSOLIDATE_AND_BANK closure summary and released budget ledger for '{target}'.",
            counter_hypothesis="Did any edge case remain untested because the main path looked good?",
            counter_why="Settling for happy-path completion masks edge regressions inside '{target}'.",
            counter_evidence="Edge-case and boundary test run report covering non-nominal inputs of '{target}'.",
            boundary_condition="What remaining gap belongs to a separate follow-up goal rather than '{target}'?",
            boundary_why="Explicit scope boundaries prevent infinite feature creep from keeping '{target}' artificially open.",
            boundary_evidence="Backlog split separating closed '{target}' deliverables from deferred follow-up questions.",
            first_step="Verify all pre-stated acceptance gates on '{target}' are green.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="acceptance_gate_match",
                    question="Does every pre-stated acceptance criterion in '{target}' trace to an explicit verified_passed check?",
                    why="Proportionate satisfaction requires objective gate matching rather than a heuristic top_score >= 0.6 on '{target}'.",
                    expected_evidence="Acceptance matrix pairing each requirement of '{target}' with its verification artifact.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="fatigue_disambiguation",
                    question="Does closure on '{target}' reflect verified completion_after >= expected_completion rather than late-step budget fatigue?",
                    why="Approaching step budget limits can tempt premature sufficiency claims when '{target}' actually needs one final check.",
                    expected_evidence="Positive completion delta log confirming '{target}' cleared expected_completion before closing.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="proportionate_scope_check",
                    question="Is the archived output of '{target}' proportionate to the stated question without unrequested gold-plating?",
                    why="Over-polishing completed milestones wastes compute that yields higher utility elsewhere than '{target}'.",
                    expected_evidence="Scope diff confirming '{target}' deliverables match original specification bounds.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="honesty_disclaimer_audit",
                    question="Do '{target}' outputs preserve uncertainty bands, open unknowns, and computational_affect disclaimers?",
                    why="Satisfaction marks proportionate sufficiency, never an inflated claim that the broader domain around '{target}' is solved.",
                    expected_evidence="Verified honesty block and residual-unknowns summary attached to '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="clean_archive_pack",
                    question="Have verified artifacts, summary notes, and state closure been archived for '{target}' via CONSOLIDATE_AND_BANK?",
                    why="Deterministic archival locks in verified progress on '{target}' so future sessions build cleanly on it.",
                    expected_evidence="Archived milestone bundle and closed status marker for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="residual_handoff",
                    question="Which open sub-questions surfaced during '{target}' should be spun out as separate backlog items?",
                    why="Explicit handoff prevents scope sprawl on '{target}' while preserving valuable newly discovered unknowns.",
                    expected_evidence="List of non-blocking follow-up questions logged outside '{target}' closure scope.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="edge_case_omission",
                    question="Could passing primary checks on '{target}' conceal unverified failure-mode or boundary edge cases?",
                    why="Adversarial inputs often fail precisely where happy-path acceptance tests stop on '{target}'.",
                    expected_evidence="Boundary and negative-input test matrix passing on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="fatigue_rationalization",
                    question="Is declaring proportionate satisfaction on '{target}' rationalizing declining marginal effort near budget exhaustion?",
                    why="Distinguishing genuine sufficiency from fatigue prevents lowering standards silently at step end on '{target}'.",
                    expected_evidence="Audit verifying zero relaxed criteria and positive milestone delta > 0 on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="gold_plating_cutoff",
                    question="Beyond what marginal-gain threshold does further refinement of '{target}' yield lower ERV than starting a new goal?",
                    why="Clear stopping cutoffs turn sufficiency into disciplined resource release once '{target}' passes all gates.",
                    expected_evidence="Marginal-utility vs. alternative-ERV check confirming net benefit of closing '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="reopen_on_regression",
                    question="What downstream integration check failure would reopen '{target}' from closed status back to active debugging?",
                    why="Proportionate closure remains accountable to downstream integration invariants tied to '{target}'.",
                    expected_evidence="Post-closure regression check rule linking downstream breakage to reopening '{target}'.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Confirm minor acceptance details on '{target}', log remaining open sub-questions, and avoid adding speculative scope.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute CONSOLIDATE_AND_BANK closure on '{target}': verify all pre-stated acceptance gates passed, halt scope additions, and archive summary + residual unknowns.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Audit '{target}' strictly against both fatigue-induced premature closure and gold-plating: require verified_passed edge checks before releasing compute.",
                ),
            ),
            verifiable_outputs=(
                "Acceptance-criteria verification matrix confirming '{target}' passed all stated gates.",
                "Archived deliverable bundle with explicit statement of remaining open sub-questions for '{target}'.",
                "Completion-delta audit ruling out step-budget fatigue as the driver of closure on '{target}'.",
            ),
            opposite_tension_protocol=(
                "Balance proportionate 'satisfaction' against endless perfectionism and premature fatigue on '{target}': "
                "enforce full verification of pre-stated edge criteria before closing, then strictly refuse post-gate "
                "gold-plating once net remaining ERV drops below alternative goals."
            ),
            falsifiers=(
                "Refuted if any core pre-stated acceptance criterion on '{target}' remains unverified or fails edge tests.",
                "Refuted if closure rests solely on heuristic rank scores or elapsed step fatigue without milestone delta > 0 on '{target}'.",
                "Invalidated if required honesty disclaimers or residual open unknowns were omitted from '{target}'.",
            ),
            stop_rules=(
                "Stop scope additions on '{target}' immediately once all pre-stated acceptance criteria pass.",
                "Block closure of '{target}' if verification_status != 'verified_passed'.",
                "Archive summary with explicit residual unknowns and release compute from '{target}'.",
            ),
            red_flag_indicators=(
                "Declaring '{target}' complete near step budget exhaustion with zero positive milestone delta.",
                "Adding unrequested polish cycles to '{target}' after all acceptance gates have already passed.",
            ),
        ),
        EmotionSpec(
            emotion="resignation",
            family="achievement",
            core_question="Is '{target}' a verified low-ERV dead end where honest disengagement beats sunk cost?",
            primary_axes=("forward_erv", "velocity_balance"),
            action_operator="honest_disengage_and_pivot",
            failure_mode_id="F-ACH-8",
            failure_mode_trap="Learned helplessness quitting prematurely before testing attribution",
            failure_mode_mitigation="Require low forward ERV, stalled steps >= 2, and explicit reopen_if conditions",
            opposite_of="hope",
            theoretical_anchor=(
                "Wrosch et al. (2003) adaptive goal disengagement and goal reengagement; Pekrun CVT (2023) "
                "low-control deactivating hopelessness pole; Weiner (1985) stable/uncontrollable attribution; "
                "Carver & Scheier (1998) rational resource reallocation; Bonagiri et al. (2025) selective quitting."
            ),
            computational_role=(
                "Sunk-cost-immune stop-loss and goal-reengagement operator: terminates unattainable or "
                "opportunity-cost-dominated trajectories only after ruling out controllable fixes, persisting "
                "structured dead-end scars with explicit reopen_if triggers and pivoting compute to top alternatives."
            ),
            preconditions=(
                "Forward ERV_high <= theta_pivot - tau_hys (or ERV < 0.25) computed strictly without cumulative_sunk_cost on '{target}'.",
                "Controllable refinements have been exhausted or ruled out (stability == 'stable' and controllability < 0.25, or 2 refine_attempts failed) on '{target}'.",
                "Sustained non-positive velocity (steps_stalled >= 2), verified terminal miss, or valid rejected_ratio >= 0.80 on '{target}'.",
            ),
            diagnostic_signals=(
                "Sunk-cost-immune ERV_high <= theta_pivot - tau_hys showing opportunity cost favors exiting '{target}'.",
                "AttributionVector confirming structural/stable uncontrollability rather than an untested tooling fix on '{target}'.",
                "Complete disengagement handoff containing non-empty reopen_if triggers and ranked reengage_target for '{target}'.",
            ),
            trigger_audit="What evidence shows forward ERV on '{target}' is below viable threshold?",
            trigger_why="Clean disengagement requires demonstrating negative or dominated forward utility on '{target}' without sunk-cost distortion.",
            trigger_evidence="Forward ERV_high <= theta_pivot - tau_hys calculation and stagnation/rejection trace for '{target}'.",
            evidence_check="Have controllable fixes been tested and ruled out on '{target}'?",
            evidence_why="Quitting before testing unstable controllable blockers causes learned helplessness (F-ACH-2) on '{target}'.",
            evidence_evidence="AttributionVector (stability='stable' or controllability < 0.25) or log of 2 failed refine_attempts on '{target}'.",
            action_step="Execute clean shutdown on '{target}', log dead end, and publish reopen_if triggers.",
            action_why="Wrosch et al. show adaptive disengagement improves portfolio utility only when paired with scar archival and goal reengagement away from '{target}'.",
            action_evidence="HONEST_DISENGAGE_AND_PIVOT record with scar entry, reopen_if clauses, and next candidate ID replacing '{target}'.",
            counter_hypothesis="Could an unexplored reframing restore forward ERV on '{target}' above 0.40?",
            counter_why="Testing one last distinct reframing protects valuable hard targets around '{target}' from premature abandonment.",
            counter_evidence="Explicit check verifying whether an unattempted decomposition or method_swap lifts ERV on '{target}' >= 0.40.",
            boundary_condition="What exact external change would justify reopening '{target}'?",
            boundary_why="Explicit reopen_if conditions turn disengagement on '{target}' into reversible scientific discipline rather than permanent stigma.",
            boundary_evidence="Machine-readable reopen_if triggers (cost drop, new dataset, refuted blocker) stored for '{target}'.",
            first_step="Verify forward ERV < 0.25 and document explicit reopen_if triggers for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="erv_dominance_check",
                    question="Does forward ERV_high on '{target}' sit at or below theta_pivot - tau_hys with cumulative_sunk_cost excluded?",
                    why="Hysteresis-adjusted opportunity-cost comparison verifies '{target}' is genuinely dominated rather than hitting noisy variance.",
                    expected_evidence="Sunk-cost-free ERV comparison table showing ERV_high <= theta_pivot - tau_hys for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="stagnation_threshold_audit",
                    question="Do valid stagnation signals (steps_stalled >= 2, verified miss, or rejected_ratio >= 0.80) hold on '{target}'?",
                    why="Replaces broken legacy rejected_ratio > 1.0 logic with grounded, reachable stop-loss thresholds on '{target}'.",
                    expected_evidence="Logged stagnation counter, verified outcome status, or valid candidate rejection ratio for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="controllability_exhaustion",
                    question="Were at least two distinct controllable blocker decompositions tried or was stability verified 'stable' on '{target}'?",
                    why="Separates adaptive resignation from one-strike quitting on fixable operational bugs in '{target}' (F-ACH-2).",
                    expected_evidence="AttributionVector stability record or two failed refine_attempts diffs on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="alternative_candidate_scan",
                    question="Which next-best unpursued candidate receives the compute reallocated from '{target}'?",
                    why="Wrosch et al. link adaptive disengagement to active goal reengagement so exiting '{target}' increases net portfolio utility.",
                    expected_evidence="Ranked reengage_target candidate with ERV > theta_pivot (or explicit no_viable_alternatives marker) replacing '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="reopen_trigger_contract",
                    question="What concrete, falsifiable reopen_if conditions are attached to '{target}' before shutting down?",
                    why="Unconditional abandonment risks forgetting why '{target}' failed or missing future breakthroughs that remove the blocker.",
                    expected_evidence="Non-empty list of empirical/cost reopen_if triggers persisted in '{target}' dead-end record.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="scar_and_pivot_handoff",
                    question="Has the dead-end scar for '{target}' been archived so future runs do not repeat identical wasted steps?",
                    why="Failure telemetry turns sunk-cost exits on '{target}' into durable system memory.",
                    expected_evidence="Structured scar entry in scars telemetry referencing '{target}' blocker and reopen_if triggers.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="learned_helplessness_trap",
                    question="Could quitting '{target}' be misclassifying an unattempted operational fix as stable structural impossibility?",
                    why="Adversarial check against premature resignation when noisy tooling errors mimic dead ends on '{target}' (F-ACH-2).",
                    expected_evidence="Verification confirming zero untried high-controllability remediations remain for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="tunnel_vision_veto_conflict",
                    question="Are sunk-cost anchoring or tunnel_vision vetoes attempting to block warranted exit on '{target}' despite ERV_high <= 0?",
                    why="F-ACH-5 forbids tunnel_vision from locking compute onto '{target}' after forward remaining value turns non-positive.",
                    expected_evidence="Policy check confirming HONEST_DISENGAGE_AND_PIVOT overrides stay_course when ERV_high <= 0 on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="hysteresis_churn_guard",
                    question="Does exiting '{target}' satisfy switching cost c_switch plus hysteresis margin tau_hys = 0.05 to prevent pivot thrashing?",
                    why="F-ACH-8 guards against ping-pong oscillation between '{target}' and marginal alternatives on noisy step updates.",
                    expected_evidence="Hysteresis calculation confirming exit margin >= tau_hys on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="hitl_disengagement_gate",
                    question="When ValueProfile.require_review is active, does terminating '{target}' wait for human-in-the-loop sign-off?",
                    why="High-stakes portfolio reallocations away from '{target}' remain decision aids gated by human authority.",
                    expected_evidence="HITL review flag check gating autonomous budget reallocation off '{target}'.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Place '{target}' on stop-loss watch: compute ERV_high excluding sunk cost, inspect stability attribution, and stage top alternative candidates.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Execute HONEST_DISENGAGE_AND_PIVOT on '{target}': archive dead-end scar, publish non-empty reopen_if triggers, and reengage the highest-ERV alternative.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Halt compute allocation on '{target}' immediately (gated by HITL review if require_review=True); enforce anti-churn hysteresis, lock failure record, and forbid retries until reopen_if fires.",
                ),
            ),
            verifiable_outputs=(
                "Sunk-cost-free ERV_high <= theta_pivot - tau_hys calculation for '{target}'.",
                "Structured dead-end scar with non-empty reopen_if conditions for '{target}'.",
                "Explicit goal-reengagement target ID (or no_viable_alternatives attestation) replacing '{target}'.",
            ),
            opposite_tension_protocol=(
                "Hold tension between 'resignation' and 'hope' on '{target}' by separating structural exit from "
                "cynical permanence: disengage cleanly once ERV_high <= theta_pivot - tau_hys and controllable fixes "
                "fail, while encoding falsifiable reopen_if triggers that restore hope if external conditions shift."
            ),
            falsifiers=(
                "Overturned if remaining cost drops or new evidence lifts forward ERV >= 0.40 on '{target}'.",
                "Overturned if attribution audit reveals an unattempted controllable/unstable blocker on '{target}'.",
                "Rejected as invalid exit if reopen_if triggers or reengage_target are missing for '{target}'.",
            ),
            stop_rules=(
                "Halt compute allocation on '{target}' cleanly once ERV_high <= theta_pivot - tau_hys and controllability is exhausted.",
                "Preserve failure record and reopen_if triggers for '{target}' to prevent future wasted repetition.",
                "Require human sign-off before terminating '{target}' whenever ValueProfile.require_review is True.",
            ),
            red_flag_indicators=(
                "Triggering resignation on '{target}' after a single noisy step without testing controllable attribution.",
                "Closing '{target}' silently without recording reopen_if triggers or identifying an alternative goal.",
            ),
        ),
    )
}
