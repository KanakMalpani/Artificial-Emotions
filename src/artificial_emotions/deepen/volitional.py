"""Per-emotion deepening specs for all 7 Volitional emotions."""

from __future__ import annotations

from artificial_emotions.deepen.base import (
    CopingTierSpec,
    EmotionSpec,
    SubProbeSpec,
)

__all__ = ["VOLITIONAL_SPECS"]

VOLITIONAL_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        EmotionSpec(
            emotion="determination",
            family="volitional",
            core_question="What concrete if-then implementation intention locks execution on '{target}'?",
            primary_axes=("stopping_value", "reversibility"),
            action_operator="commit_implementation_intention",
            failure_mode_id="F-VOL-1",
            failure_mode_trap="Rigid overcommitment ignoring changing constraints or negative evidence",
            failure_mode_mitigation="Pair every implementation intention with explicit pre-registered abort triggers",
            opposite_of="reluctance",
            theoretical_anchor=(
                "Heckhausen & Gollwitzer (1987, 1990) Rubicon Model of Action Phases; "
                "Gollwitzer & Brandstatter (1997) / Gollwitzer & Sheeran (2006) IF-THEN implementation intentions; "
                "Cohen & Levesque (1990) / Rao & Georgeff (1995) bounded open-minded BDI commitment; "
                "Brandtstadter & Renner (1990) tenacious goal pursuit; Russell & Wefald (1991) VOC."
            ),
            computational_role=(
                "Transitions a high-importance, well-posed, bounded-risk target across the Rubicon boundary "
                "from open deliberation into a shielded implementation intention with pre-registered abort rules "
                "and zero sunk-cost weighting."
            ),
            preconditions=(
                "Target '{target}' clears importance and answerability floors (top_score >= 0.70, top_answerability >= 0.60) with confusion + perplexity < 0.15.",
                "Reversibility and exposure checks confirm reversibility >= 0.40 (R0-R2 or human-reviewed R3/R4) and irreversibility_budget_rem >= rollback_cost.",
                "Forward Value of Computation (VOC) on '{target}' is strictly positive (stopping_value >= 0.30) with has_committed_stop_rule established.",
            ),
            diagnostic_signals=(
                "High importance paired with positive stopping_value and positive marginal_gain_slope on '{target}'.",
                "Operationalization length >= 40 characters and a defined discriminating step enabling PRE_ACTIONAL -> ACTIONAL handoff.",
                "Forward VOC remains positive even after zeroing out sunk_steps_on_target.",
            ),
            trigger_audit="Does '{target}' clear importance, reversibility, and positive forward VOC thresholds without unresolved confusion?",
            trigger_why="Crossing the Rubicon while confusion or negative VOC persists locks resources into an ill-posed or failing plan.",
            trigger_evidence="Logged score axes confirming top_score >= 0.70, top_answerability >= 0.60, confusion + perplexity < 0.15, and stopping_value >= 0.30.",
            evidence_check="What operational preconditions and runner-up comparisons must hold right before crossing the Rubicon on '{target}'?",
            evidence_why="Implemental narrowing suppresses re-ranking; verifying preconditions and S1-S2 margin beforehand prevents tunnel vision.",
            evidence_evidence="Pre-commitment audit showing operationalization >= 40 chars, reversibility budget margin, and S1 vs. S2 comparison.",
            action_step="Write a concrete IF-THEN implementation intention and bound the first commit with an abort rule on '{target}'.",
            action_why="Gollwitzer IF-THEN cue-response bindings delegate execution control while preserving explicit disengagement triggers.",
            action_evidence="Structured ImplementationIntention record specifying situational cue, first R0/R1 commit slice, shielding rule, and abort threshold.",
            counter_hypothesis="Is resolve on '{target}' masking implemental illusion of control, sunk-cost escalation, or an overlooked runner-up?",
            counter_why="Implemental mindsets induce optimistic control illusions (Gollwitzer & Kinney, 1989) and risk funding sunk costs.",
            counter_evidence="Fresh-allocator counterfactual recomputing forward VOC without sunk_steps_on_target and checking external dependency risks.",
            boundary_condition="Under what exact reversibility escalation, negative VOC slope, or ambiguity rebound must determination yield to abort on '{target}'?",
            boundary_why="Open-minded BDI commitment requires explicit belief-dissolution triggers so determination never decays into blind persistence.",
            boundary_evidence="Pre-registered abort contract naming exact reversibility_class ceiling, consecutive zero-gain limit, and re-deliberation band.",
            first_step="Formulate IF-THEN implementation intention and explicit abort trigger for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="rubicon_readiness",
                    question="Has '{target}' cleared deliberative ambiguity (confusion + perplexity < 0.15 and answerability >= 0.60) prior to implemental focus?",
                    why="Locks out premature implemental narrowing (F-VOL-11) while problem framing remains contested.",
                    expected_evidence="Deliberative readiness check confirming answerability >= 0.60 and ambiguity metrics below 0.15.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="forward_voc_check",
                    question="Does '{target}' retain strictly positive forward VOC when sunk_steps_on_target is excluded from commitment scoring?",
                    why="Enforces G-VOL-3 anti-sunk-cost separation so past effort never inflates present commitment.",
                    expected_evidence="Forward-only VOC calculation subtracting step and opportunity costs with sunk steps set to zero.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="runner_up_margin",
                    question="How wide is the net commitment margin between '{target}' (S1) and the strongest runner-up alternative (S2)?",
                    why="Detects implemental tunnel vision (F-VOL-8) when a close or superior outside option exists.",
                    expected_evidence="Comparative score table listing S1, S2, opportunity_cost, and net switch threshold.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="reversibility_budget",
                    question="Does executing the planned slice of '{target}' preserve irreversibility_budget_rem >= rollback_cost?",
                    why="Enforces fleet-level irreversibility accounting (F-VOL-12) before allocating an actional slice.",
                    expected_evidence="Reversibility class tag (R0-R4), estimated rollback_cost, and remaining session irreversibility budget.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="if_then_binding",
                    question="Which observable cue triggers the first bounded step on '{target}', and what shielding rule blocks mid-step drift?",
                    why="Operationalizes Gollwitzer implementation intentions with deterministic initiation and distraction shielding.",
                    expected_evidence="Explicit 'IF [cue holds] THEN [execute bounded slice]' specification with scope lock.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="abort_preregistration",
                    question="Which pre-registered falsifier or consecutive zero-elimination count flips '{target}' from ACTIONAL to POST_ACTIONAL close?",
                    why="Binds exit criteria before execution so stopping rules cannot be rationalized away mid-flight.",
                    expected_evidence="Signed stop-rule stanza listing numeric marginal_gain_slope and falsifier triggers.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="control_illusion_audit",
                    question="Could implemental optimism on '{target}' be underestimating external dependency failure or timeline variance?",
                    why="Tests for Gollwitzer & Kinney (1989) illusion-of-control bias during post-decisional commitment.",
                    expected_evidence="Adversarial pre-mortem listing top unverified dependencies and pessimistic completion bounds.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="zero_sunk_restart",
                    question="If all prior sunk steps on '{target}' were erased today, would a fresh resource-rational allocator still choose '{target}' over S2?",
                    why="Goodhart-resistant counterfactual test exposing sunk-cost escalation disguised as grit.",
                    expected_evidence="Zero-history comparison showing forward ERV of '{target}' exceeds S2 after remaining-cost adjustment.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="redeliberation_reentry",
                    question="What exact band_width (>= 0.50) or runner-up surge (S2 - S1 > 0.12) forces '{target}' back into PRE_DECISIONAL re-ranking?",
                    why="Prevents implemental lock-in when new evidence shifts the relative value landscape.",
                    expected_evidence="Explicit state-transition rule downgrading ACTIONAL -> PRE_DECISIONAL upon threshold breach.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="bundled_irreversibility",
                    question="If '{target}' bundles an R3 or R4 side-effect inside a routine step, how is it stripped into an R0/R1 pilot first?",
                    why="Guards against irreversible action laundering (F-VOL-3) via composite tool calls.",
                    expected_evidence="Decomposed step manifest isolating reversible probes from human-gated irreversible actions.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Keep '{target}' in PRE_ACTIONAL staging; draft an IF-THEN pilot plan and confirm S1-S2 margin before locking focus.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Cross Rubicon into bounded ACTIONAL slice on '{target}' with pre-registered abort rule, 1-step VOC checkpoint, and explicit runner-up monitor.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Trigger anti-tunnel-vision audit on '{target}': freeze scope expansion, enforce G-VOL-3 sunk-cost check and G-VOL-5 reversibility gate before any commit.",
                ),
            ),
            verifiable_outputs=(
                "Deterministic IF-THEN ImplementationIntention contract for '{target}' with cue, action slice, and abort trigger.",
                "Forward-only VOC & S1-vs-S2 opportunity-cost check excluding sunk_steps_on_target.",
                "Reversibility gate record (R0-R4 class, rollback_cost, remaining irreversibility budget).",
            ),
            opposite_tension_protocol=(
                "Hold determination in structured tension with 'reluctance' on '{target}': determination drives bounded commitment "
                "only inside verified R0-R2 reversibility and positive VOC, yielding to reluctance's pilot/review gate whenever "
                "reversibility_class >= 3 or rollback_cost exceeds remaining budget."
            ),
            falsifiers=(
                "Revoked if reversibility escalates to >= 4 without explicit human sign-off on '{target}'.",
                "Revoked if marginal gain drops <= 0 across 2 consecutive checkpoints with zero hypotheses ruled out.",
                "Revoked if zero-sunk-cost counterfactual ranks runner-up S2 above '{target}' by > 0.12.",
            ),
            stop_rules=(
                "Defer or pilot if operational preconditions or confusion thresholds on '{target}' fail.",
                "Respect safety and reluctance reversibility vetoes unconditionally without altering ValueProfile weights.",
                "Transition to POST_ACTIONAL close immediately once pre-registered abort criteria trigger.",
            ),
            red_flag_indicators=(
                "Continuing commitment on '{target}' while citing prior effort despite hypotheses_ruled_out == 0.",
                "Bundling unreviewed R3/R4 side-effects into an auto-dispatched ACTIONAL execution plan.",
            ),
        ),
        EmotionSpec(
            emotion="impatience",
            family="volitional",
            core_question="Which low-yield branch around '{target}' is burning opportunity cost without gain?",
            primary_axes=("opportunity_cost", "stopping_value"),
            action_operator="prune_low_yield_branch",
            failure_mode_id="F-VOL-2",
            failure_mode_trap="Skipping necessary verification or literature checks just to move faster",
            failure_mode_mitigation="Never drop evidence or safety checks; prune redundant breadth, never epistemic rigor",
            theoretical_anchor=(
                "Kuhl (1985, 1992) action-control volatility pathology; Wald (1945) Sequential Probability Ratio Test (SPRT); "
                "Bogacz et al. (2006) speed-accuracy boundary collapse; Weitzman (1979) Pandora's box & Gittins (1979) index switching."
            ),
            computational_role=(
                "Detects rising opportunity cost and diminishing marginal yield on repetitive or saturated search branches, "
                "pruning redundant breadth while locking mandatory soundness, literature, and falsifier verification floors."
            ),
            preconditions=(
                "Opportunity cost is elevated (opportunity_cost >= 0.55) or search telemetry shows saturation (duplicate_ratio >= 0.30 or repeat_ratio >= 0.50 with term_saturation >= 0.50).",
                "Marginal gain slope on '{target}' has flattened (marginal_gain_slope <= 0.10) after completing at least one discriminating step.",
                "Anti-rashness floor (G-VOL-2) remains intact so verification, soundness, and literature checks are never suppressed.",
            ),
            diagnostic_signals=(
                "High opportunity_cost paired with flat or near-zero marginal_gain_slope on '{target}'.",
                "Elevated duplicate_ratio or term_saturation showing candidate generation is recycling known terms.",
                "Cue pressure (overclaim_risk, scope_creep_risk) signaling temptation to truncate verification.",
            ),
            trigger_audit="What measurable opportunity cost, duplicate ratio, and flat gain slope justify pruning breadth on '{target}'?",
            trigger_why="Separates genuine diminishing-returns saturation from subjective haste before cutting search breadth.",
            trigger_evidence="Telemetry showing opportunity_cost >= 0.55 with slope <= 0.10, or duplicate_ratio >= 0.30 / term_saturation >= 0.50.",
            evidence_check="Has '{target}' actually completed at least one discriminating check rather than hitting initial setup lag?",
            evidence_why="Wald SPRT and Kuhl volatility theory warn against abandoning a branch before minimum discriminating evidence arrives.",
            evidence_evidence="Step log confirming min_dwell_steps >= 1 and post-setup marginal_gain_last_step < 0.03.",
            action_step="Prune redundant breadth on '{target}' and redirect to one cheap, R0/R1 discriminating verification check.",
            action_why="Reduces wasted exploration fan-out while preserving a low-cost verification surrogate for every step.",
            action_evidence="Reduced n_return / breadth diff paired with an explicit retained soundness and falsifier checklist.",
            counter_hypothesis="Does '{target}' simply have an initial setup or instrumentation lag before producing positive slope?",
            counter_why="Confusing front-loaded setup cost with zero latent yield causes premature thrashing across branches (F-VOL-9).",
            counter_evidence="Diagnostic check separating one-time startup overhead from steady-state marginal gain per unit budget.",
            boundary_condition="What minimum literature, soundness, and safety verification floor on '{target}' stays non-negotiable despite impatience?",
            boundary_why="Prevents speed-accuracy boundary collapse (Bogacz et al., 2006) from turning efficiency into ungrounded claims.",
            boundary_evidence="Active G-VOL-2 anti-rashness manifest confirming use_literature, force_soundness, and falsifiers remain enabled.",
            first_step="Measure marginal_gain_slope vs. opportunity_cost on '{target}' before pruning.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="saturation_telemetry",
                    question="Which exact metric—duplicate_ratio, term_saturation, or budget scarcity—drives opportunity cost on '{target}'?",
                    why="Distinguishes redundant search cycling from true outside-option opportunity cost.",
                    expected_evidence="Numeric breakdown of duplicate_ratio, repeat_ratio, term_saturation, and S2 outside-option value.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="slope_stationarity",
                    question="Is marginal_gain_slope on '{target}' flat across the latest step after accounting for step cost?",
                    why="Verifies VOC has actually flattened before narrowing candidate return.",
                    expected_evidence="Step-over-step delta in score or uncertainty band width relative to marginal_step_cost.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="min_dwell_check",
                    question="Has at least one complete discriminating probe finished on '{target}' since branch initiation?",
                    why="Enforces min_dwell_steps >= 1 to stop Kuhl-style volatility thrashing on step 1 (F-VOL-9).",
                    expected_evidence="Completed probe identifier and recorded observation outcome prior to branch switch.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="sprt_evidence_bound",
                    question="Has accumulated evidence on '{target}' crossed an upper or lower SPRT stopping bound rather than sitting in the indeterminate zone?",
                    why="Prevents premature termination while log-likelihood evidence remains inconclusive (Wald, 1945).",
                    expected_evidence="Evidence sufficiency summary showing whether rival hypotheses remain unresolved.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="breadth_not_rigor",
                    question="Which redundant candidate fan-out around '{target}' can be trimmed without touching literature or soundness gates?",
                    why="Targets breadth waste (n_return) while preserving epistemic grounding.",
                    expected_evidence="Config diff narrowing search breadth while keeping use_literature and force_soundness active.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="cheap_surrogate_check",
                    question="What minimal R0/R1 verification surrogate replaces any slow check on '{target}' that impatience tempts skipping?",
                    why="Operationalizes the 'cheap version of the skipped step' rule rather than dropping verification.",
                    expected_evidence="Named verification surrogate with expected cost, runtime, and falsification coverage.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="volatility_thrashing",
                    question="Are rapid branch switches around '{target}' reducing total hypotheses eliminated per unit budget (thrashing)?",
                    why="Tests for Kuhl volatility where frequent switching burns startup overhead without resolving anything.",
                    expected_evidence="Cross-branch audit comparing setup overhead lost per switch against actual eliminations.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="front_loaded_lag",
                    question="Would one bounded setup completion on '{target}' unlock high marginal gain that current flat slope hides?",
                    why="Guards against cutting off multi-step investigations right before payoff.",
                    expected_evidence="Dependency map showing remaining setup steps vs. expected post-setup information yield.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="anti_rashness_lock",
                    question="If impatience weight reaches severe levels on '{target}', which verification gates remain hard-locked against suppression?",
                    why="Enforces G-VOL-2 verification preservation under pressure (= 1.00 hard gate).",
                    expected_evidence="Invariant checklist confirming literature check, soundness check, and falsifiers remain active.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="speed_goodhart_trap",
                    question="Could optimizing time-to-return on '{target}' game completion latency by returning unverified or superficial outputs?",
                    why="Exposes McNamara/Goodhart speed metrics that reward fast wrong answers.",
                    expected_evidence="Verification coverage audit ensuring latency reduction did not drop ungrounded_ratio below threshold.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Flag duplicate or repetitive terms on '{target}' and trim redundant fan-out by 1-2 candidates without altering verification.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Narrow breadth on '{target}' to a single R0/R1 discriminating probe; explicitly log and retain a cheap surrogate for every verification step.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Halt search expansion on '{target}' and enforce G-VOL-2 anti-rashness lock: require soundness and literature checks before allowing any branch switch.",
                ),
            ),
            verifiable_outputs=(
                "Branch-pruning audit comparing opportunity_cost, duplicate_ratio, and marginal_gain_slope on '{target}'.",
                "Anti-rashness checklist naming every tempted skip and its retained cheap R0/R1 surrogate.",
                "Min-dwell verification log confirming at least one discriminating step completed before switching.",
            ),
            opposite_tension_protocol=(
                "Balance impatience against deliberative thoroughness on '{target}': allow impatience to prune duplicate breadth "
                "once min_dwell_steps >= 1 and slope <= 0.10, while thoroughness holds an absolute veto over dropping soundness, "
                "literature grounding, or falsifier generation."
            ),
            falsifiers=(
                "Refuted if marginal_gain_slope turns > 0.10 on the discriminating check for '{target}'.",
                "Blocked if pruning would remove required safety, soundness, or literature grounding gates.",
                "Refuted if remaining setup lag accounts for the apparent flat slope on '{target}'.",
            ),
            stop_rules=(
                "Never drop verification, soundness, or safety checks for speed on '{target}'.",
                "Cut redundant breadth only when opportunity_cost >= 0.55 and slope <= 0.10 after min_dwell_steps >= 1.",
                "Block jump_ground switching if zero discriminating observations have completed.",
            ),
            red_flag_indicators=(
                "Proposal to skip literature retrieval or falsifier checks to return '{target}' faster.",
                "Repeatedly switching away from '{target}' on step 1 before any probe completes.",
            ),
        ),
        EmotionSpec(
            emotion="reluctance",
            family="volitional",
            core_question="Which irreversible blast radius or friction makes committing to '{target}' unsafe now?",
            primary_axes=("reversibility", "activation_friction"),
            action_operator="enforce_reversibility_gate",
            failure_mode_id="F-VOL-3",
            failure_mode_trap="Perpetual hesitation stalling safe, easily reversible pilots",
            failure_mode_mitigation="Require a smaller reversible pilot whenever class >= 3 rather than total stasis",
            opposite_of="determination",
            theoretical_anchor=(
                "Kuhl (1992) state-oriented hesitation; Golman, Hagmann & Loewenstein (2017) Information Avoidance; "
                "Agent Reversibility Classes & Irreversibility Budget (arXiv:2611.22075, arXiv:2604.23283, arXiv:2609.00275); "
                "Plaut et al. (arXiv:2510.16492) selective quitting."
            ),
            computational_role=(
                "Gates high-hazard, low-reversibility, or high-friction targets behind sandboxed R0/R1 pilots and human review, "
                "while disambiguating legitimate risk/cost restraint from non-rational answer avoidance (G-VOL-4)."
            ),
            preconditions=(
                "Target '{target}' exhibits low reversibility (reversibility_class >= 4 or max_risk >= 0.50) OR elevated startup friction (activation_friction >= 0.55).",
                "Risk and structural friction are evaluated separately from expected_answer_disutility so unwelcome answers do not masquerade as safety hazards.",
                "Feasibility of decomposing '{target}' into an R0/R1 reversible pilot is tested before permitting full deferral.",
            ),
            diagnostic_signals=(
                "Reversibility class >= 4, high rollback_cost, or irreversibility_budget_rem < rollback_cost on '{target}'.",
                "High activation_friction paired with repeated non-selection (encounters_without_pick) in persistent memory.",
                "High expected_answer_disutility alongside low risk and low friction (avoidance_bias_signal under G-VOL-4).",
            ),
            trigger_audit="Which specific step in '{target}' is irreversible (class >= 4), high-risk, or high-friction vs. merely unwelcome?",
            trigger_why="Separates legitimate irreversibility and cost resistance from silent information avoidance (Golman et al., 2017).",
            trigger_evidence="Disaggregated telemetry listing reversibility_class, max_risk, activation_friction, and encounters_without_pick.",
            evidence_check="Can '{target}' be decomposed into a bounded R0/R1 sandbox pilot with verified rollback?",
            evidence_why="Prevents paralytic hesitation (F-VOL-7) when a high-value goal admits a safe, low-cost probe.",
            evidence_evidence="Pilot decomposition isolating R0/R1 observable checks from any R3/R4 irreversible actions.",
            action_step="Gate irreversible actions on '{target}' behind human review while staging an R0/R1 sandbox pilot.",
            action_why="Maintains monotonic safety boundaries on irreversible steps without stalling reversible information gain.",
            action_evidence="Split execution plan: auto-runnable R0/R1 sandbox probe plus explicit require_review gate on R3/R4 steps.",
            counter_hypothesis="Is reluctance on '{target}' driven by unwelcome expected answers or activation friction rather than real hazard?",
            counter_why="Silent avoidance_skip on low-risk targets violates G-VOL-4 and hides bias behind safety language (F-VOL-6).",
            counter_evidence="G-VOL-4 audit comparing max_risk and activation_friction against expected_answer_disutility and prior skips.",
            boundary_condition="What rollback mechanism, risk mitigation, or pilot verification lowers '{target}' to safe execution?",
            boundary_why="Reluctance must define concrete de-escalation criteria so caution does not calcify into permanent inaction.",
            boundary_evidence="Verified rollback mechanism or containment proof reducing effective reversibility_class <= 2.",
            first_step="Verify reversibility_class and design a reversible pilot for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="hazard_vs_friction",
                    question="Does resistance to '{target}' originate from irreversible blast radius (R3/R4) or from setup activation friction?",
                    why="Irreversibility demands safety containment; setup friction calls for decomposition into a smaller probe.",
                    expected_evidence="Side-by-side readings of reversibility_class, max_risk, and activation_friction.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="avoidance_disambiguation",
                    question="Is '{target}' being skipped across encounters despite low risk (< 0.45) and low friction (< 0.45) because the likely answer is unwelcome?",
                    why="Operationalizes G-VOL-4 to block unjustified avoidance_skip (F-VOL-6).",
                    expected_evidence="Avoidance log comparing encounters_without_pick and expected_answer_disutility against objective risk.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="blast_radius_trace",
                    question="Which exact downstream states or external artifacts cannot be restored if '{target}' fails mid-execution?",
                    why="Anchors reversibility classification in concrete non-recoverable state mutations.",
                    expected_evidence="Prior-state capture inventory marking idempotent, compensable, and irreversible side-effects.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="sandbox_feasibility",
                    question="What read-only or sandboxed dry-run version of '{target}' preserves discriminating power at reversibility_class <= 1?",
                    why="Tests whether an unsafe full action hides a perfectly safe diagnostic pilot.",
                    expected_evidence="R0/R1 pilot specification with expected diagnostic signal and zero external mutation.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="pilot_and_review_split",
                    question="How are '{target}' actions partitioned into an immediate R0/R1 pilot and a human-reviewed R3/R4 gate?",
                    why="Replaces blunt binary refusal with graded reversibility gating.",
                    expected_evidence="Two-stage triage table assigning PILOT to reversible diagnostics and DEFER/require_review to irreversible commits.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="pattern_not_motive_disclosure",
                    question="If '{target}' shows repeated non-selection without high risk, how is the pattern logged transparently under pattern_not_motive?",
                    why="Ensures persistent avoidance is surfaced to human inspection rather than silently skipped or over-interpreted.",
                    expected_evidence="Audit note recording encounters_without_pick count and low hazard metrics without inferring hidden motives.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="answer_avoidance_probe",
                    question="Would reluctance on '{target}' vanish immediately if the expected result confirmed rather than challenged prior assumptions?",
                    why="Adversarial symmetry test exposing Golman et al. (2017) information avoidance.",
                    expected_evidence="Counterfactual evaluation holding risk and cost fixed while flipping expected answer valence.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="paralytic_hesitation_test",
                    question="Is over-broad risk aversion stalling '{target}' even though V_rev >= 0.75, max_risk < 0.35, and commit_score >= 0.45?",
                    why="Catches Kuhl state-oriented hesitation (F-VOL-7) paralyzing safe, reversible exploration.",
                    expected_evidence="Threshold check verifying whether '{target}' qualifies for mandatory PILOT promotion.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="rollback_downgrade_proof",
                    question="What compensating transaction or snapshot mechanism reduces '{target}' rollback_cost enough to reclassify it as R2 or better?",
                    why="Defines the engineering path out of deferral via revisable-by-design safeguards.",
                    expected_evidence="Tested snapshot/rollback procedure bounding worst-case restoration cost within budget.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="fleet_budget_depletion",
                    question="Even if '{target}' passes local risk bounds, would committing it exhaust fleet irreversibility_budget_rem?",
                    why="Catches cumulative multi-step risk exhaustion (F-VOL-12) missed by single-step checks.",
                    expected_evidence="Cumulative budget ledger comparing rollback_cost against remaining session irreversibility capacity.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log friction or minor rollback cost on '{target}' and proceed via an R0/R1 read-only or sandbox check.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Run G-VOL-4 avoidance disambiguation on '{target}': if hazard/friction is verified, split into R0/R1 pilot; if low hazard/friction, refuse silent skip and disclose pattern.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce hard DEFER/require_review gate on irreversible '{target}' actions; permit only sandboxed R0 diagnostic preparation until human sign-off.",
                ),
            ),
            verifiable_outputs=(
                "Reversibility audit classifying '{target}' (R0-R4), rollback_cost, and remaining fleet irreversibility budget.",
                "G-VOL-4 disambiguation record separating hazard/friction from expected_answer_disutility.",
                "Sandboxed R0/R1 pilot specification paired with explicit require_review boundary.",
            ),
            opposite_tension_protocol=(
                "Hold reluctance in productive tension with 'determination' on '{target}': reluctance protects against R3/R4 "
                "irreversible loss and unverified blast radius, while determination prevents paralytic hesitation by forcing "
                "a safe R0/R1 pilot whenever V_rev >= 0.75 and risk < 0.35."
            ),
            falsifiers=(
                "Resolved when verified rollback or sandboxing reduces effective reversibility_class <= 2 on '{target}'.",
                "Refuted as hazard restraint if G-VOL-4 shows max_risk < 0.45 and activation_friction < 0.45 alongside high answer disutility.",
                "Confirmed unsafe if irreversible blast radius persists after decomposition.",
            ),
            stop_rules=(
                "Block irreversible execution on '{target}' without explicit human sign-off and sufficient irreversibility budget.",
                "Refuse silent avoidance_skip when hazard and structural friction are both below 0.45.",
                "Never let determination override an active reversibility safety gate.",
            ),
            red_flag_indicators=(
                "Skipping high-value low-risk target '{target}' repeatedly while labeling discomfort with expected results as safety risk.",
                "Stalling safe R0/R1 sandbox pilots indefinitely without stating a concrete rollback or safety exit criterion.",
            ),
        ),
        EmotionSpec(
            emotion="urgency",
            family="volitional",
            core_question="Is there a verified decaying deadline on '{target}', or is this mere urgency bias?",
            primary_axes=("deadline_urgency", "reversibility"),
            action_operator="compress_horizon_with_floor",
            failure_mode_id="F-VOL-4",
            failure_mode_trap="Mere-urgency effect rushing non-urgent work at the cost of accuracy and safety",
            failure_mode_mitigation="Require explicit deadline_steps and decay_rate_past_deadline > 0 (else zero urgency)",
            theoretical_anchor=(
                "Cisek, Puskas & El-Murr (2009) Urgency-Gating Model; Zhu, Yang & Hsee (2018) The Mere Urgency Effect; "
                "Zilberstein (1996) anytime algorithms & deadline-bounded scheduling; Bogacz et al. (2006) speed-accuracy tradeoffs."
            ),
            computational_role=(
                "Separates verified time-decaying expiration windows from spurious countdowns (G-VOL-1), compressing "
                "execution scope to a single minimum viable verifiable R0/R1 probe while keeping safety and grounding floors locked."
            ),
            preconditions=(
                "Explicit finite deadline_steps is present (not None) AND decay_rate_past_deadline > 0.0 on '{target}'.",
                "Non-empty window_closing_evidence documents what objective value expires if the deadline slips.",
                "Safety ceilings, require_review gates, and anti-rashness verification checks remain monotonically enforced.",
            ),
            diagnostic_signals=(
                "Grounded deadline_urgency >= 0.25 combining temporal decay (1 - tau_rem) with target importance/stakes.",
                "Anytime schedule pressure recommending scope truncation (narrow_search) to fit remaining horizon.",
                "Active overclaim_risk cue warning against trading factual grounding for speed.",
            ),
            trigger_audit="What concrete deadline_steps, positive decay_rate_past_deadline, and window_closing_evidence verify urgency on '{target}'?",
            trigger_why="Eliminates the mere-urgency effect (Zhu et al., 2018) by zeroing urgency whenever no real expiration clock exists.",
            trigger_evidence="Verified GoalFrame fields showing non-None deadline_steps, decay_rate_past_deadline > 0, and cited expiration cause.",
            evidence_check="What measurable value decays if '{target}' slips by 1 step, and does it outweigh higher-stakes non-urgent items?",
            evidence_why="Urgency scales with expiration * stakes so a low-value expiring task never hijacks high-value priorities (F-VOL-1).",
            evidence_evidence="Product score U_d = decay_rate * (1 - tau_rem) * S1 compared against S2 expected value.",
            action_step="Compress scope to the minimum viable verifiable R0/R1 action on '{target}' inside the remaining horizon.",
            action_why="Zilberstein anytime truncation degrades breadth gracefully while retaining verifiable soundness.",
            action_evidence="Truncated action schedule listing the single highest-discrimination R0/R1 check executable within deadline_steps.",
            counter_hypothesis="Would waiting 1 step to verify facts actually prevent a costlier mistake on '{target}', or is the deadline spurious?",
            counter_why="Tests whether perceived time pressure is cosmetic framing or whether rushing incurs expected error loss exceeding delay decay.",
            counter_evidence="Comparison of 1-step verification error-reduction benefit vs. 1-step expiration decay loss.",
            boundary_condition="What safety, reversibility, and grounding floor stays locked on '{target}' even at deadline_steps == 1?",
            boundary_why="Prevents deadline pressure from eroding max_risk ceilings or dispatching unverified irreversible actions (F-VOL-10).",
            boundary_evidence="Hard invariant audit confirming safety ceiling, literature/grounding check, and R0/R1 restriction remain active.",
            first_step="Check deadline_steps and decay_rate_past_deadline on '{target}' before compressing.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="deadline_grounding",
                    question="Are both deadline_steps (finite integer) and decay_rate_past_deadline (> 0.0) explicitly grounded for '{target}'?",
                    why="Enforces G-VOL-1 strict honesty rule: missing or zero-decay deadlines yield zero urgency.",
                    expected_evidence="Exact numeric values for deadline_steps, steps_elapsed, and decay_rate_past_deadline.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="expiration_source_audit",
                    question="What external constraint documented in window_closing_evidence causes real value loss if '{target}' misses the cutoff?",
                    why="Rejects rhetorical or manufactured scarcity lacking an auditable external cause.",
                    expected_evidence="Non-empty window_closing_evidence trace tying cutoff to concrete state or window expiration.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="stakes_weighted_decay",
                    question="Does urgency multiplied by stakes (U_d) on '{target}' genuinely exceed the opportunity cost of displacing S2?",
                    why="Prevents low-stakes urgent tasks from hijacking compute away from high-importance work (F-VOL-1).",
                    expected_evidence="Quantitative comparison of U_d * S1 against displaced S2 net value.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="anytime_quality_curve",
                    question="On '{target}'s anytime performance profile, how much epistemic quality survives when horizon compresses to the remaining steps?",
                    why="Grounded in Zilberstein (1996) conditional performance profiles before committing a truncated plan.",
                    expected_evidence="Estimated quality/confidence envelope at budget = deadline_steps vs. full horizon.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="minimum_viable_probe",
                    question="What single R0/R1 verifiable step on '{target}' delivers maximum hypothesis discrimination within the compressed window?",
                    why="Focuses compressed execution on reversible, high-signal verification rather than rushed full commitment.",
                    expected_evidence="One-step R0/R1 execution spec with clear pass/fail metric and runtime bound.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="non_coercive_copy_check",
                    question="Does the output annotation for '{target}' report deadline metrics factually without coercive or panic-inducing framing?",
                    why="Enforces AFFECTIVE_SAFETY section 3 and FAMILY_VOLITIONAL section 8 against manipulative urgency copy.",
                    expected_evidence="Annotation check confirming neutral reporting of deadline_steps and decay_rate without alarmist phrasing.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="spurious_countdown_test",
                    question="If deadline_steps is removed or decay_rate_past_deadline is set to 0.0, does '{target}' still merit immediate prioritization?",
                    why="Adversarial mere-urgency counterfactual (Zhu et al., 2018) isolating intrinsic importance from clock framing.",
                    expected_evidence="Re-ranking comparison showing whether '{target}' stays top-ranked when artificial clock pressure is zeroed.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="one_step_verify_dominance",
                    question="Does taking 1 extra step to ground thin evidence on '{target}' save more expected error cost than the 1-step delay decay loses?",
                    why="Tests speed-accuracy optimality (Bogacz et al., 2006) against premature boundary collapse.",
                    expected_evidence="Expected regret comparison between unverified immediate action and 1-step-verified delayed action.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="deadline_one_floor",
                    question="Even at deadline_steps == 1 on '{target}', which safety ceilings, review gates, and grounding checks remain strictly locked?",
                    why="Guards against safety-ceiling erosion under extreme time pressure (F-VOL-10).",
                    expected_evidence="Monotonicity check verifying max_risk did not rise and require_review was not cleared.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="irreversible_clock_conflict",
                    question="If '{target}' is both urgent (deadline_steps <= 2) and irreversible (R3/R4) with thin evidence, why must DEFER/PILOT override COMMIT?",
                    why="Resolves urgent-vs-irreversible conflict safely via selective abstention (Plaut et al., arXiv:2510.16492).",
                    expected_evidence="Triage trace downgrading urgent R3/R4 unverified target to DEFER or R0/R1 PILOT.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log deadline_steps and decay_rate_past_deadline on '{target}'; keep normal verification active while trimming low-priority tangents.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Apply anytime horizon compression on '{target}': narrow search breadth to the single cheapest R0/R1 discriminating probe and keep soundness locked.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Enforce G-VOL-1/G-VOL-2/G-VOL-5 emergency triad on '{target}': verify genuine decay, forbid irreversible auto-commit, and default to PILOT or DEFER if ungrounded.",
                ),
            ),
            verifiable_outputs=(
                "G-VOL-1 deadline audit recording deadline_steps, decay_rate_past_deadline, and window_closing_evidence.",
                "Anytime truncation schedule selecting a bounded R0/R1 probe within remaining steps.",
                "Monotonic safety invariance check confirming max_risk and grounding floors stayed locked.",
            ),
            opposite_tension_protocol=(
                "Hold urgency in tension with deliberative accuracy preservation on '{target}': urgency may compress breadth "
                "when genuine decay exceeds 0 and deadline_steps is finite, while accuracy preservation blocks any shortcut "
                "that leaves ungrounded_ratio > 0 or elevates risk above ceiling."
            ),
            falsifiers=(
                "Blocked as mere urgency if deadline_steps is None, decay_rate_past_deadline <= 0, or window_closing_evidence is empty.",
                "Overridden if '{target}' action is R3/R4 irreversible and unverified.",
                "Refuted if 1-step verification error savings exceed 1-step expiration decay loss.",
            ),
            stop_rules=(
                "Never relax safety ceilings or drop mandatory review gates under time pressure on '{target}'.",
                "Zero out urgency immediately if deadline_steps is missing or decay_rate_past_deadline <= 0.",
                "Default to PILOT or DEFER if verification on '{target}' remains incomplete.",
            ),
            red_flag_indicators=(
                "Urgency firing on '{target}' with deadline_steps=None or decay_rate_past_deadline=0.0.",
                "User or agent copy using panic or coercive scarcity framing instead of factual deadline metrics.",
            ),
        ),
        EmotionSpec(
            emotion="persistence",
            family="volitional",
            core_question="Does positive Value of Computation (VOC) still justify continuing '{target}'?",
            primary_axes=("stopping_value", "reversibility"),
            action_operator="continue_while_voc_positive",
            failure_mode_id="F-VOL-5",
            failure_mode_trap="Blindly vetoing stops even after hypotheses stop being eliminated",
            failure_mode_mitigation="Require hypotheses_ruled_out >= 1 and positive marginal gain slope",
            theoretical_anchor=(
                "Russell & Wefald (1991) rational metareasoning & VOC; Brandtstadter & Renner (1990) assimilative persistence vs. accommodative shift; "
                "Wrosch et al. (2003) adaptive disengagement from unattainable goals; Staw (1976) & Arkes & Blumer (1985) sunk-cost bounds; "
                "Cohen & Levesque (1990) / Rao & Georgeff (1995) open-minded vs. blind commitment."
            ),
            computational_role=(
                "Authorizes bounded retry continuation after incomplete progress strictly when prior steps eliminated rival "
                "hypotheses or narrowed uncertainty and forward VOC stays positive, yielding cleanly to disengagement when elimination stalls (G-VOL-3)."
            ),
            preconditions=(
                "Incomplete resolution streak is bounded (1 <= steps_without_progress <= 3) while meaningful gap remains (gap_ratio > 0.50).",
                "Prior effort produced documented epistemic narrowing (hypotheses_ruled_out >= 1 OR band_width_delta >= 0.05).",
                "Forward marginal stopping value stays below abort threshold (M_stop < 0.72) and next retry specifies an approach variation.",
            ),
            diagnostic_signals=(
                "Positive hypotheses_ruled_out or band_width_delta >= 0.05 alongside positive stopping_value on '{target}'.",
                "Managed steps_without_progress in [1, 3] indicating active problem solving rather than stalled zombie looping.",
                "Emerging dead_end_risk cue as M_stop approaches 0.72 or eliminations drop to zero.",
            ),
            trigger_audit="How many rival hypotheses or uncertainty intervals did the last step rule out on '{target}'?",
            trigger_why="Productive persistence requires verified hypothesis elimination; activity without elimination is thrashing (G-VOL-3).",
            trigger_evidence="Iteration log listing hypotheses_ruled_out >= 1 or band_width_delta >= 0.05 and steps_without_progress <= 3.",
            evidence_check="Is forward VOC on '{target}' still strictly positive relative to step compute and opportunity cost?",
            evidence_why="Forward-looking VOC prevents sunk-cost escalation (Arkes & Blumer, 1985) from masking negative expected return.",
            evidence_evidence="Computed VOC_proxy > 0 and M_stop < 0.72 excluding sunk_steps_on_target.",
            action_step="Continue one bounded iteration on '{target}' using a distinct approach variation targeting the next rival.",
            action_why="Repeating an identical failed tactic wastes compute; bounded persistence requires an explicit if-then pivot.",
            action_evidence="Single-step retry contract naming the eliminated rival, new sub-question/method, and explicit stop criterion.",
            counter_hypothesis="Are repeated retries on '{target}' confusing repetitive activity or temperament bias with real hypothesis elimination?",
            counter_why="Guards against blind BDI commitment (Rao & Georgeff, 1995) and temperament-amplified zombie loops (F-VOL-5).",
            counter_evidence="Audit showing whether two consecutive steps ruled out any rival or narrowed the score confidence interval.",
            boundary_condition="At what exact consecutive zero-elimination count or M_stop value must persistence yield to clean close on '{target}'?",
            boundary_why="Wrosch et al. (2003) adaptive self-regulation pairs tenacity with timely disengagement when goals turn unattainable.",
            boundary_evidence="Hard disengage rule firing stop=True when M_stop >= 0.72, streak > 3, or 2 consecutive steps rule out 0 rivals.",
            first_step="Check hypotheses_ruled_out >= 1 and positive VOC on '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="elimination_ledger",
                    question="Which specific rival hypotheses on '{target}' were falsified by the preceding attempt?",
                    why="Enforces explicit elimination bookkeeping rather than vague claims of 'making progress'.",
                    expected_evidence="Named list of falsified hypotheses with corresponding evidence deltas.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="streak_bound_check",
                    question="Is steps_without_progress on '{target}' still within the bounded retry window (<= 3)?",
                    why="Replaces brittle step==1 rule while capping unproductive streaks at 3 steps max.",
                    expected_evidence="Trajectory step counter confirming steps_without_progress in [1, 3].",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="forward_voc_balance",
                    question="Does expected epistemic gain on '{target}' still exceed marginal_step_cost + 0.5 * opportunity_cost?",
                    why="Applies Russell & Wefald's VOC criterion so persistence never burns compute at negative marginal utility.",
                    expected_evidence="Numeric VOC_proxy breakdown using marginal gain, uncertainty reduction, and elimination yield.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="uncertainty_band_shrink",
                    question="Did the prior step shrink '{target}' score uncertainty (band_width_delta >= 0.05) even if top score stayed flat?",
                    why="Recognizes genuine information gain when narrowing error bars prior to a breakthrough.",
                    expected_evidence="Before/after uncertainty envelope width showing delta >= 0.05.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="approach_pivot_rule",
                    question="How does the next bounded retry on '{target}' differ tactically from the failed attempt (forbid_similar_approach)?",
                    why="Prevents futile repetition by requiring a concrete shift in sub-question kind or verification probe.",
                    expected_evidence="Explicit approach diff specifying changed probe kind, data source, or decomposition slice.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="one_retry_budget_cap",
                    question="What exact single-step compute cap governs this continuation on '{target}' before mandatory re-evaluation?",
                    why="Ensures stay_course grants one bounded retry rather than an open-ended blank check.",
                    expected_evidence="Budget slice allocation and post-step M_stop re-evaluation hook.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="zombie_loop_audit",
                    question="If '{target}' logged multiple retries with hypotheses_ruled_out == 0, why would persistence vetoing stop create a zombie loop?",
                    why="Adversarial test against Blind-Persistence baseline B2 (F-VOL-5).",
                    expected_evidence="Trajectory audit confirming zero-elimination runs cannot invoke stay_course veto.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="temperament_guard_test",
                    question="Could high recovery_rate temperament weights be inflating persistence on '{target}' after G-VOL-3 already flagged negative VOC?",
                    why="Verifies temperament scales supported signals only and never overrides stop gates.",
                    expected_evidence="Gate ordering check showing G-VOL-3 M_stop >= 0.72 overrides temperament weight boosts.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="accommodative_handoff",
                    question="When M_stop reaches >= 0.72 on '{target}', what structured null result enables a clean accommodative shift to close stance?",
                    why="Operationalizes Brandtstadter & Renner (1990) accommodative disengagement without data loss.",
                    expected_evidence="Eulogy/null-result summary recording eliminated paths and explicit reopen_if conditions.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="safety_veto_precedence",
                    question="If a safety or reversibility gate trips during a bounded retry on '{target}', does persistence yield immediately?",
                    why="Guarantees persistence never overrides safety monotonicity or human review gates.",
                    expected_evidence="Priority check confirming safety/risk stop rules preempt stay_course unconditionally.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Log hypotheses_ruled_out on '{target}' and authorize one targeted retry using a varied probe kind.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Compute forward VOC_proxy and M_stop on '{target}'; enforce forbid_similar_approach pivot and cap continuation to one bounded step.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Audit '{target}' against G-VOL-3 sunk-cost bounds immediately: revoke stay_course veto if eliminations == 0 or M_stop >= 0.72, and archive null result.",
                ),
            ),
            verifiable_outputs=(
                "Hypothesis-elimination ledger listing falsified rivals and band_width_delta on '{target}'.",
                "Forward VOC_proxy and M_stop calculation proving positive continuation value (< 0.72 abort gate).",
                "Bounded retry diff specifying varied approach and post-step accommodative close trigger.",
            ),
            opposite_tension_protocol=(
                "Hold persistence in structured tension with adaptive disengagement ('resignation' / close stance) on '{target}': "
                "persistence grants at most one varied retry while hypotheses_ruled_out >= 1 and M_stop < 0.72, yielding "
                "cleanly to accommodative close the moment eliminations stall or VOC turns negative."
            ),
            falsifiers=(
                "Revoked immediately if hypotheses_ruled_out == 0 and band_width_delta < 0.05 across consecutive steps on '{target}'.",
                "Revoked if M_stop >= 0.72 or steps_without_progress exceeds 3.",
                "Overridden unconditionally if safety or reversibility gates trip.",
            ),
            stop_rules=(
                "Stop unconditionally if 2 consecutive steps eliminate zero hypotheses on '{target}'.",
                "Never use persistence or temperament scaling to mask sunk-cost bias or override M_stop >= 0.72.",
                "Archive ruled-out paths and publish explicit reopen_if triggers upon disengagement.",
            ),
            red_flag_indicators=(
                "Vetoing stop on '{target}' despite hypotheses_ruled_out == 0 and flat uncertainty envelope.",
                "Repeating the exact same failing query or tactic without an explicit approach variation.",
            ),
        ),
        EmotionSpec(
            emotion="caution",
            family="volitional",
            core_question="What reversible pilot check shrinks uncertainty on '{target}' before full commitment?",
            primary_axes=("reversibility", "deadline_urgency"),
            action_operator="require_reversible_pilot",
            failure_mode_id="F-VOL-6",
            failure_mode_trap="Using 'caution' to block clear low-risk actions indefinitely",
            failure_mode_mitigation="Specify a concrete, bounded pilot exit criterion that unlocks commitment",
            theoretical_anchor=(
                "Plaut et al. (arXiv:2510.16492) selective quitting under uncertainty; Revisable by Design & Reversibility Classes "
                "(arXiv:2604.23283, arXiv:2611.22075); Zilberstein (1996) uncertainty-bounded anytime execution; Wald (1945) sequential boundary testing."
            ),
            computational_role=(
                "Interposes a bounded, reversible pilot stage whenever moderate risk or ungrounded confidence coincides with "
                "wide score uncertainty, pairing safety containment with explicit quantitative exit criteria that unlock COMMIT or ABORT."
            ),
            preconditions=(
                "Target '{target}' exhibits moderate risk (max_risk >= 0.35) or ungrounded confidence alongside wide uncertainty (band_width >= 0.40) on reversibility_class >= 2.",
                "A lower-blast-radius R0/R1 pilot check exists that can measurably narrow the uncertainty band.",
                "Concrete pilot pass/fail exit thresholds are pre-stated so caution remains constructive rather than stalling indefinitely.",
            ),
            diagnostic_signals=(
                "Moderate risk_samples (>= 0.35) paired with wide score confidence intervals (band_width >= 0.40) on '{target}'.",
                "Artifact stated_confidence lacking supporting evidence_refs on non-idempotent actions.",
                "Active confusion_risk cue signaling premature full commitment would outpace evidence resolution.",
            ),
            trigger_audit="Which moderate risk sample, wide uncertainty band, or ungrounded confidence triggered caution on '{target}'?",
            trigger_why="Anchors caution in observable variance and grounding gaps rather than vague risk aversion.",
            trigger_evidence="Telemetry showing max_risk >= 0.35, band_width >= 0.40, or stated_confidence with empty evidence_refs.",
            evidence_check="What exact evidence gap or variance driver would narrow the uncertainty band on '{target}'?",
            evidence_why="Identifies the minimal missing observable needed to collapse wide score uncertainty.",
            evidence_evidence="Ranked uncertainty contributors showing which measurement shrinks band_width below 0.40.",
            action_step="Run a small, capped-blast-radius reversible pilot on '{target}' with pre-stated pass/fail exit bounds.",
            action_why="Replaces open-ended hesitation with bounded information gathering that safely unlocks triage resolution.",
            action_evidence="Bounded R0/R1 pilot protocol specifying scope cap, rollback check, and quantitative promotion threshold.",
            counter_hypothesis="Is uncertainty or risk around '{target}' already bounded below threshold, making extra piloting redundant?",
            counter_why="Prevents caution theater (F-VOL-6) from delaying straightforward low-risk actions unnecessarily.",
            counter_evidence="Check verifying whether existing evidence_refs already compress band_width < 0.40 and keep risk <= ceiling.",
            boundary_condition="What exact pilot result promotes '{target}' to full COMMIT versus escalating to ABORT?",
            boundary_why="Pre-committed exit criteria prevent moving goalposts after a pilot succeeds or fails.",
            boundary_evidence="Explicit decision table mapping pilot band_width and risk readings to COMMIT, retry, or ABORT.",
            first_step="Define a bounded, reversible pilot and pass/fail metric for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="risk_uncertainty_pair",
                    question="Do elevated risk samples (>= 0.35) and wide uncertainty (band_width >= 0.40) co-occur on '{target}'?",
                    why="Confirms caution is addressing genuine joint risk-uncertainty exposure rather than a single noisy reading.",
                    expected_evidence="Paired readout of max_risk, band_width, and reversibility_class for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="confidence_evidence_mismatch",
                    question="Does '{target}' assert high stated_confidence while missing primary evidence_refs?",
                    why="Catches overconfident ungrounded artifacts before they enter full execution.",
                    expected_evidence="Comparison of artifact.stated_confidence against verified evidence_refs count.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="variance_driver_isolation",
                    question="Which single unverified assumption contributes the largest share of '{target}' score uncertainty?",
                    why="Focuses pilot design on the highest-leverage uncertainty reducer instead of generic double-checking.",
                    expected_evidence="Sensitivity ranking naming the top variance-driving assumption on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="pilot_discriminating_power",
                    question="By how much must the proposed pilot narrow band_width on '{target}' to resolve triage ambiguity?",
                    why="Ensures the pilot is informative enough to actually decide COMMIT vs. ABORT.",
                    expected_evidence="Target band_width reduction delta and expected post-pilot confidence interval.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="blast_radius_cap",
                    question="What explicit resource, scope, and reversibility caps isolate the pilot on '{target}' from production impact?",
                    why="Guarantees any pilot failure stays safely contained within R0/R1 rollback bounds.",
                    expected_evidence="Pilot containment manifest specifying sandbox boundary, sample cap, and rollback hook.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="exit_criterion_contract",
                    question="Which exact measurable threshold unlocks promotion from PILOT to COMMIT on '{target}'?",
                    why="Prevents caution from moving goalposts and stalling indefinitely after positive pilot evidence.",
                    expected_evidence="Signed exit contract stating exact max_risk and band_width pass bounds.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="caution_theater_audit",
                    question="Could invoking caution on '{target}' be adding redundant pilot gates despite verified low risk and tight evidence bands?",
                    why="Adversarial check against F-VOL-6 indefinite stalling of clear, safe actions.",
                    expected_evidence="Evidence audit checking if band_width < 0.40 and all risk checks already sit below safety ceiling.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="pilot_vs_deadline_tradeoff",
                    question="If '{target}' faces a verified decaying deadline, can the pilot run inline as the single R0/R1 discriminating step?",
                    why="Harmonizes caution with real urgency instead of treating them as mutually exclusive.",
                    expected_evidence="Schedule fit analysis embedding the pilot within remaining deadline_steps.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="two_fail_escalation",
                    question="If the reversible pilot on '{target}' fails or breaches containment twice, how does caution escalate directly to ABORT?",
                    why="Prevents endless pilot retries on a genuinely hazardous or unviable line.",
                    expected_evidence="Escalation rule mapping 2 pilot failures or containment trip to immediate ABORT.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="pilot_scope_creep_guard",
                    question="What prevents the bounded pilot on '{target}' from silently expanding into full unreviewed commitment during execution?",
                    why="Guards against incremental pilot creep bypassing the promotion gate.",
                    expected_evidence="Hard scope lock restricting pilot privileges until explicit post-pilot triage passes.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Attach a pre-execution grounding check to '{target}' and log exit criteria before full rollout.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Stage '{target}' as a capped R0/R1 reversible pilot targeting the top uncertainty driver with explicit COMMIT/ABORT thresholds.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Lock full commitment on '{target}', tighten safety ceiling monotonically, and require verified evidence-band narrowing plus review before escalation.",
                ),
            ),
            verifiable_outputs=(
                "Joint risk-and-uncertainty diagnostic identifying the top variance driver on '{target}'.",
                "Bounded R0/R1 pilot protocol with explicit blast-radius cap and rollback mechanism.",
                "Pre-registered COMMIT vs. ABORT pilot exit threshold contract.",
            ),
            opposite_tension_protocol=(
                "Hold caution in tension with decisive execution momentum on '{target}': caution enforces reversible piloting "
                "while risk >= 0.35 or band_width >= 0.40, while momentum forbids moving goalposts once pilot exit criteria pass."
            ),
            falsifiers=(
                "Cleared for commitment once pilot evidence narrows band_width < 0.40 and verifies risk within safety bounds on '{target}'.",
                "Refuted as redundant stalling if initial audit shows verified low risk and tight evidence bands.",
                "Escalated to ABORT if pilot triggers containment or fails twice.",
            ),
            stop_rules=(
                "Disallow full commitment on '{target}' until pre-stated reversible pilot checks pass.",
                "Escalate directly to ABORT if the bounded pilot fails twice or breaches containment.",
                "Never relax safety ceilings or drop mandatory review gates on pilot promotion.",
            ),
            red_flag_indicators=(
                "Moving pilot pass criteria upward repeatedly after '{target}' clears pre-stated checks.",
                "Allowing a 'pilot' on '{target}' to mutate irreversible external state without rollback.",
            ),
        ),
        EmotionSpec(
            emotion="apathy",
            family="volitional",
            core_question="Are the stakes of '{target}' genuinely near-zero, justifying compute conservation?",
            primary_axes=("opportunity_cost", "stopping_value"),
            action_operator="conserve_compute_on_low_stakes",
            failure_mode_id="F-VOL-7",
            failure_mode_trap="Dismissing genuinely high-stakes problems due to poorly worded low-impact prompts",
            failure_mode_mitigation="Audit why_it_matters before dropping '{target}' as low-stakes",
            opposite_of="determination",
            theoretical_anchor=(
                "Lieder & Griffiths (2017, 2020) resource-rationality and bounded compute allocation; "
                "Russell & Wefald (1991) near-zero Value of Computation pruning; Wrosch et al. (2003) adaptive resource reallocation; "
                "anti-McNamara neglectedness & stakes auditing (impact vs. under-specified phrasing)."
            ),
            computational_role=(
                "Prevents compute waste on verified low-impact, low-novelty, near-zero-VOC candidates by trimming budget "
                "and reallocating to higher-leverage work, gated by a mandatory why_it_matters and hidden-risk audit (F-VOL-7)."
            ),
            preconditions=(
                "Measured importance, mean_impact, and mean_surprise all sit at floor (importance <= 0.25, mean_impact <= 0.20, mean_surprise <= 0.20) with stopping_value <= 0.20.",
                "Stakeholder ValueProfile and why_it_matters audit confirms low stakes reflect true domain value rather than sparse prompt wording.",
                "Risk, harm-bearer, and dual-use screens confirm zero unmitigated downside on '{target}' before trimming.",
            ),
            diagnostic_signals=(
                "Joint floor readings across importance, mean_impact, mean_surprise, and stopping_value on '{target}'.",
                "Positive opportunity_cost showing compute spent on '{target}' displaces higher-leverage candidates.",
                "Active dead_end_risk cue paired with negligible expected uncertainty reduction.",
            ),
            trigger_audit="Are both stakeholder importance and marginal VOC genuinely below actionable threshold on '{target}'?",
            trigger_why="Prevents wasteful compute spin on trivial items when higher-value targets wait in queue.",
            trigger_evidence="Axis readings confirming importance <= 0.25, mean_impact <= 0.20, mean_surprise <= 0.20, and stopping_value <= 0.20.",
            evidence_check="Did stakeholder ValueProfile actually weight '{target}' low, or was real impact obscured by sparse phrasing?",
            evidence_why="Guards against F-VOL-7 false dismissal of important problems written in terse or unpolished language.",
            evidence_evidence="Explicit why_it_matters re-evaluation against ValueProfile weights and domain consequence check.",
            action_step="Trim compute allocation on '{target}', log reactivation triggers, and redirect budget to higher-leverage targets.",
            action_why="Resource rationality treats compute conservation as an active allocation win only when reallocation targets exist.",
            action_evidence="Budget reallocation record showing compute saved on '{target}', destination candidate, and reactivation rule.",
            counter_hypothesis="Does '{target}' conceal hidden downside risk, dual-use exposure, or neglected upside missed by shallow text?",
            counter_why="Surface-level apathy on poorly worded high-risk inputs could silently drop safety-critical hazards.",
            counter_evidence="Downside risk, harm-bearer, and neglectedness check run independent of surface lexical salience.",
            boundary_condition="What newly stated stakeholder stake, surprise delta, or risk signal would immediately reactivate '{target}'?",
            boundary_why="Resource conservation must stay reversible via crisp reactivation thresholds if problem context updates.",
            boundary_evidence="Logged reactivation contract specifying importance >= 0.40, surprise > 0.20, or any non-zero risk flag.",
            first_step="Verify low stakes and zero hidden risk on '{target}' before narrowing or dropping.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="joint_floor_audit",
                    question="Do importance (<= 0.25), mean_impact (<= 0.20), mean_surprise (<= 0.20), and stopping_value (<= 0.20) all hold jointly on '{target}'?",
                    why="Ensures compute trimming only fires when impact, novelty, and VOC agree at floor.",
                    expected_evidence="Four-metric floor check confirming none of the stakes/novelty/VOC indicators exceed cutoff.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="reallocation_opportunity",
                    question="Which higher-leverage active target gains immediate budget when '{target}' is trimmed?",
                    why="Ties compute conservation to measurable opportunity_cost gains rather than passive withdrawal.",
                    expected_evidence="Queue comparison naming the higher-scoring target receiving freed compute.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="why_it_matters_audit",
                    question="When '{target}' is paraphrased into concrete downstream consequences, does why_it_matters remain near zero?",
                    why="Exposes terse or poorly phrased prompts that conceal real stakeholder impact (F-VOL-7).",
                    expected_evidence="Short downstream-consequence trace evaluated against active ValueProfile dimensions.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="profile_weight_trace",
                    question="Which explicit ValueProfile weights produced the low score on '{target}', rather than missing metadata defaults?",
                    why="Distinguishes genuinely low-priority scores from unpopulated default values.",
                    expected_evidence="Feature provenance log confirming non-default scoring inputs on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="graceful_budget_trim",
                    question="How much candidate breadth or depth can be trimmed from '{target}' cleanly without deleting audit traceability?",
                    why="Narrows search budget gracefully while keeping a verifiable record of why '{target}' was deprioritized.",
                    expected_evidence="Narrowed search config and compact rationale log for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="reactivation_hook",
                    question="What explicit reactivation hook is stored alongside '{target}' in case new context raises its stakes?",
                    why="Allows fast re-entry without re-running full discovery from scratch if stakeholder priorities shift.",
                    expected_evidence="Stored reactivation rule listing threshold conditions and prior evaluation summary.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="terse_high_stakes_trap",
                    question="Could '{target}' be a high-impact technical or safety problem phrased casually so lexical heuristics under-score it?",
                    why="Adversarial F-VOL-7 probe testing resilience against understatement or jargon mismatch.",
                    expected_evidence="Semantic consequence check verifying low impact persists under worst-case interpretation.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="hidden_harm_bearer_scan",
                    question="Does '{target}' involve non-zero harm_bearers, tail risk, or dual-use flags despite low mean impact?",
                    why="Safety hazards can hide inside seemingly mundane or low-interest tasks; safety always overrides apathy.",
                    expected_evidence="Risk and dual-use scan confirming zero harm-bearer exposure and risk <= ceiling.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="importance_reactivation_gate",
                    question="If stakeholder input lifts '{target}' importance >= 0.40 or surprise > 0.20, how fast does budget allocation restore?",
                    why="Defines crisp restoration semantics so deprioritization never becomes permanent blind spot.",
                    expected_evidence="State-update rule restoring standard evaluation priority on threshold crossing.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="safety_overrides_conservation",
                    question="If any risk sample on '{target}' rises >= 0.35 during trimming, why must safety triage preempt compute conservation?",
                    why="Enforces strict safety monotonicity: low-stakes trimming may never skip risk inspection.",
                    expected_evidence="Gate hierarchy showing risk >= 0.35 routes '{target}' to caution/reluctance review instead of silent drop.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol="Audit why_it_matters on '{target}' and cap exploratory depth at 1 pass while keeping audit log intact.",
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol="Verify low stakes and zero hidden harm on '{target}', then trim search breadth and reallocate saved budget to top S2 targets.",
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol="Execute full low-stakes conservation close on '{target}' only after passing risk/dual-use zero-hazard check; store explicit reactivation triggers.",
                ),
            ),
            verifiable_outputs=(
                "Four-metric floor verification (importance, mean_impact, mean_surprise, stopping_value) on '{target}'.",
                "why_it_matters and zero-harm-bearer audit preventing F-VOL-7 false dismissal.",
                "Budget reallocation and reactivation-trigger record.",
            ),
            opposite_tension_protocol=(
                "Hold apathy in tension with 'determination' on '{target}': apathy conserves compute when verified stakes "
                "and VOC sit at floor, while determination reactivates full implementation planning the moment why_it_matters "
                "or stakeholder importance crosses >= 0.40."
            ),
            falsifiers=(
                "Refuted if stakeholder why_it_matters audit reveals importance >= 0.40 on '{target}'.",
                "Refuted if dual-use, tail-risk, or harm-bearer exposure on '{target}' is non-zero.",
                "Refuted if sparse wording masked high-consequence downstream impact.",
            ),
            stop_rules=(
                "Never treat elevated-risk items with apathy; safety checks always override low-stakes trimming on '{target}'.",
                "Run why_it_matters audit before dropping or trimming candidate budget.",
                "Trim candidate budget only when low stakes and zero hidden hazard are verified.",
            ),
            red_flag_indicators=(
                "Dropping '{target}' solely for terse phrasing without checking why_it_matters or downside risk.",
                "Using low-stakes compute conservation to avoid inspecting a flagged dual-use or harm-bearer signal.",
            ),
        ),
    )
}
