"""Per-emotion deepening specs for all 9 Basic emotions."""

from __future__ import annotations

from artificial_emotions.deepen.base import CopingTierSpec, EmotionSpec, SubProbeSpec

__all__ = ["BASIC_SPECS"]

BASIC_SPECS: dict[str, EmotionSpec] = {
    s.emotion: s
    for s in (
        EmotionSpec(
            emotion="joy",
            family="basic",
            core_question="What verified, low-risk upside in '{target}' is safe to capture?",
            primary_axes=("upside_potential", "cvar_tail_risk"),
            action_operator="capture_verified_upside",
            failure_mode_id="F-BAS-1",
            failure_mode_trap=(
                "Pursuing attractive upside while masking tail-risk, wide confidence bands, "
                "or taint flags (premature euphoria / safe-wash)."
            ),
            failure_mode_mitigation=(
                "Gate stay_course upside capture behind cvar_tail_risk < 0.40, band_width <= 0.30, "
                "confidence >= 0.55, and taint_severity == 0."
            ),
            opposite_of="sadness",
            theoretical_anchor=(
                "Fredrickson (2001) broaden-and-build consolidation; Panksepp (1998) PLAY/SEEKING "
                "reward confirmation; Damasio (1996) positive somatic markers"
            ),
            computational_role=(
                "Safe-upside consolidation gate that locks onto open, low-cost, narrow-uncertainty "
                "trajectories only after CVaR tail-risk and taint checks clear."
            ),
            preconditions=(
                "Open tractable space remains around '{target}' (gap_ratio > 0.60 and mean_tractability >= 0.70).",
                "Execution cost is bounded (mean_cost <= 0.35) and uncertainty band width is narrow (band_width <= 0.30).",
                "Containment gates clear prior to consolidation: cvar_tail_risk < 0.40, taint_severity == 0, and confidence >= 0.55.",
            ),
            diagnostic_signals=(
                "upside_potential >= 0.55 paired with verified_gain_count >= 1 on '{target}'.",
                "Top-candidate uncertainty band width <= 0.30 with zero active taint_signals.",
                "CVaR-90 tail risk remains strictly below 0.40 across perturbed risk samples on '{target}'.",
            ),
            trigger_audit="What independent upside metric cleared containment gates on '{target}'?",
            trigger_why="Verify '{target}' clears Phase A risk and taint gates rather than firing on ungrounded cheapness.",
            trigger_evidence="Logged upside_potential >= 0.55 alongside cvar_tail_risk < 0.40 and empty taint_signals.",
            evidence_check="Have tail-risk samples, uncertainty band widths, and taint checks actually run on '{target}'?",
            evidence_why="Confirm narrow uncertainty (band_width <= 0.30) and empirical confidence (>= 0.55) back '{target}'.",
            evidence_evidence="Measured score interval width, confidence score, and non-empty risk sample trace.",
            action_step="Advance '{target}' via bounded stay_course consolidation while keeping monitoring and rollback hooks attached.",
            action_why="Consolidate verified gains on '{target}' without widening risk ceilings or bypassing opt-in gates.",
            action_evidence="Attached rollback checkpoint ID and opt-in audit confirming authorized stay_course execution.",
            counter_hypothesis="Is the apparent upside in '{target}' an unverified projection inflated by wide uncertainty or cheap proxy metrics?",
            counter_why="Test against premature euphoria and safe-wash masking before consolidating '{target}'.",
            counter_evidence="Out-of-sample replication check and quantile breakdown across risk perturbations.",
            boundary_condition="What risk spike, band-width expansion, or taint detection immediately suspends upside capture on '{target}'?",
            boundary_why="Enforce guard F-BAS-1 so upside consolidation yields immediately when tail exposure rises.",
            boundary_evidence="Automated tripwire log halting stay_course if cvar_tail_risk >= 0.40 or taint arrives.",
            first_step="Confirm cvar_tail_risk < 0.40, band_width <= 0.30, and zero taint signals on '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="upside_decomposition",
                    question="Which component of '{target}' drives upside_potential—validated gain or unverified novelty?",
                    why="Separates empirical tractability and cost clearance from novelty hype.",
                    expected_evidence="Factor breakdown of tractability, cost, and verified_gain_count on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="clearance_order",
                    question="Did Phase A containment checks execute on '{target}' before upside consolidation fired?",
                    why="Preserves verify_and_capture subordination to contain_and_quarantine.",
                    expected_evidence="Timestamped Phase A clearance log preceding joy activation.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="band_tightness",
                    question="What is the empirical score interval width (score_high - score_low) on '{target}'?",
                    why="Wide confidence intervals invalidate premature consolidation.",
                    expected_evidence="Numeric band_width reading <= 0.30 on the leading candidate.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="tail_sample_coverage",
                    question="How many independent risk_samples inform the CVaR-90 estimate for '{target}'?",
                    why="Zero-sample risk fields mimic safety without measuring tail exposure.",
                    expected_evidence="Sample count >= 1 with explicit quantile tail calculation.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="opt_in_gate",
                    question="Is somatic_modulate explicitly enabled before stay_course alters search knobs on '{target}'?",
                    why="Protects HIGH_COERCION_IDS opt-in integrity against silent appraisal steering.",
                    expected_evidence="Boolean audit confirming somatic_modulate=True prior to search mutation.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="rollback_anchor",
                    question="What pre-commit checkpoint and rollback hook remain active while consolidating '{target}'?",
                    why="Ensures safe upside lock remains reversible if downstream assumptions fail.",
                    expected_evidence="Recorded checkpoint reference and verified restore test.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="goodhart_cheapness",
                    question="Could '{target}' score high solely because mean_cost is low and gap_ratio is wide while real tractability is unverified?",
                    why="Guards against legacy catalog euphoria on cheap, ungrounded leads.",
                    expected_evidence="Joint check confirming confidence >= 0.55 and thin_evidence < 0.50.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="safe_wash_masking",
                    question="Does a high aggregate upside score on '{target}' conceal a single high-severity tail scenario or omitted dual-use flag?",
                    why="Detects averaging-away of top-decile tail hazards.",
                    expected_evidence="Max-risk item inspection and dual-use/taint audit log.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="risk_ceiling_breach",
                    question="If cvar_tail_risk crosses 0.40 or any taint signal arrives during '{target}', how rapidly does stay_course yield to containment?",
                    why="Tests handoff latency from Phase B consolidation back to Phase A containment.",
                    expected_evidence="Single-step preemption trace transferring control to fear/disgust.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="euphoria_churn_limit",
                    question="At what point does remaining on '{target}' become complacency that ignores newly emerged higher-EV branches?",
                    why="Prevents stay_course lock-in once marginal gain flattens.",
                    expected_evidence="Horizon or marginal_gain_slope threshold triggering re-ranking.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Surface '{target}' as a candidate low-cost lead in read-only annotations; "
                        "verify band_width <= 0.30 before any stay_course lock."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Consolidate '{target}' under verify_and_capture with active rollback hooks; "
                        "retain periodic tail-risk sampling and prohibit raising risk ceilings."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Freeze scope expansion on '{target}' despite high upside weight until an independent "
                        "audit confirms cvar_tail_risk < 0.40, zero taint, and explicit somatic_modulate opt-in."
                    ),
                ),
            ),
            verifiable_outputs=(
                "UpsideClearanceRecord showing cvar_tail_risk < 0.40, taint_severity == 0, and band_width <= 0.30 for '{target}'.",
                "Somatic opt-in audit entry confirming whether stay_course search-knob mutation was authorized on '{target}'.",
                "Attached rollback checkpoint ID and periodic verification cadence for '{target}'.",
            ),
            opposite_tension_protocol=(
                "When joy co-activates with sadness around '{target}', block both premature euphoria and "
                "premature write-off by partitioning '{target}' into closed sunk sub-branches (archived) "
                "versus open verified-low-risk sub-branches (retained only if band_width <= 0.30)."
            ),
            falsifiers=(
                "Revoked if cvar_tail_risk rises >= 0.40 or taint_signals becomes non-empty on '{target}'.",
                "Revoked if top-candidate band_width exceeds 0.30 or confidence falls below 0.55 on '{target}'.",
                "Revoked if upside metric on '{target}' fails independent out-of-sample replication.",
            ),
            stop_rules=(
                "Never allow joy to raise max_risk ceilings or weaken containment checks on '{target}'.",
                "Pause upside capture immediately on any boundary violation or taint arrival in '{target}'.",
                "Keep search-knob stay_course strictly gated behind explicit somatic_modulate opt-in.",
            ),
            red_flag_indicators=(
                "High upside_potential paired with thin_evidence >= 0.50 or band_width > 0.30.",
                "Attempted stay_course mutation when somatic_modulate is disabled.",
                "Celebratory or persuasive prose masking missing risk_samples.",
            ),
        ),
        EmotionSpec(
            emotion="sadness",
            family="basic",
            core_question="What verified loss occurred around '{target}', and how must scope contract?",
            primary_axes=("loss_severity", "cvar_tail_risk"),
            action_operator="account_loss_and_shrink_scope",
            failure_mode_id="F-BAS-2",
            failure_mode_trap=(
                "Sunk-cost paralysis ('one more try' on dead lines), premature write-off after a "
                "single noisy step, or manipulative guilt framing."
            ),
            failure_mode_mitigation=(
                "Require >= 2 steps or verified closure trace before narrowing scope; record factual "
                "LossLedgerEntry without guilt prose."
            ),
            opposite_of="joy",
            theoretical_anchor=(
                "Nesse (2000) adaptive disengagement under negative marginal return; Panksepp & Watt (2011) "
                "PANIC/GRIEF SEEKING attenuation; Arkes & Blumer (1985) sunk-cost exit"
            ),
            computational_role=(
                "Loss-accounting and scope-contraction ledger that terminates sunk-cost persistence when "
                "marginal information gain collapses and narrows active exposure."
            ),
            preconditions=(
                "Verifiable loss or trajectory exhaustion observed on '{target}' (loss_magnitude >= 0.25 or answered_ratio >= 0.50 with gap_ratio <= 0.40).",
                "At least two trajectory steps or a logged outcome event confirm non-positive marginal gain on '{target}'.",
                "Remaining recoverable_gap_ratio on '{target}' is insufficient to justify continued full-width budget spend.",
            ),
            diagnostic_signals=(
                "loss_severity >= 0.25 recorded in outcome logs for '{target}'.",
                "marginal_gain_slope <= 0 across recent evaluation steps alongside high sunk_cost_ratio.",
                "High answered_ratio (>= 0.50) paired with collapsing recoverable_gap_ratio.",
            ),
            trigger_audit="What concrete loss, exhaustion ratio, or negative marginal gain occurred on '{target}'?",
            trigger_why="Ground scope contraction in empirical loss or multi-step exhaustion rather than single-step noise.",
            trigger_evidence="Outcome loss_magnitude >= 0.25 or >= 2 steps showing marginal_gain_slope <= 0.",
            evidence_check="Is the loss localized to one sub-module or systemic across '{target}'?",
            evidence_why="Avoids pruning healthy sibling threads when only one sub-branch of '{target}' failed.",
            evidence_evidence="Sub-module breakdown of recoverable_gap_ratio and intact asset inventory.",
            action_step="Record a LossLedgerEntry for '{target}', narrow active search scope, and freeze reinvestment in exhausted branches.",
            action_why="Converts verified loss into bounded scope contraction without sunk-cost escalation.",
            action_evidence="Committed LossLedgerEntry and narrowed search-breadth diff on '{target}'.",
            counter_hypothesis="Was the apparent loss on '{target}' a transient measurement glitch or a recoverable single-step miss rather than real exhaustion?",
            counter_why="Guards against premature abandonment before verifying persistence across steps.",
            counter_evidence="Re-check of outcome logging integrity and alternative operationalization test.",
            boundary_condition="When has scope contracted enough to stabilize '{target}' without over-pruning viable sibling threads?",
            boundary_why="Enforce guard F-BAS-2 so contraction halts dead spend without collapsing into helpless stasis.",
            boundary_evidence="Verified residual budget stability and clean preservation of non-damaged assets.",
            first_step="Quantify loss_magnitude and marginal_gain_slope on '{target}' and narrow blast radius.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="marginal_slope",
                    question="Does '{target}' exhibit negative marginal_gain_slope across >= 2 steps rather than a single low-scoring probe?",
                    why="Prevents noisy single-step failures from triggering premature write-offs.",
                    expected_evidence="Two-step delta log of top_score and expected information gain.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="loss_attribution",
                    question="Which specific asset, budget slice, or open gap degraded in '{target}'?",
                    why="Turns vague negative affect into an auditable accounting entry.",
                    expected_evidence="Itemized loss attribution table naming degraded fields.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="blast_localization",
                    question="Do sibling sub-modules of '{target}' still hold positive recoverable_gap_ratio?",
                    why="Isolates dead branches while sparing tractable adjacent lines.",
                    expected_evidence="Per-branch recoverable_gap_ratio comparison.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="sunk_cost_audit",
                    question="How much of the continued push on '{target}' reflects spent sunk_cost_ratio rather than expected future EIG?",
                    why="Applies Arkes-Blumer anti-sunk-cost correction explicitly.",
                    expected_evidence="Comparison of spent sunk_cost_ratio against projected forward EIG.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="ledger_entry",
                    question="Does the LossLedgerEntry for '{target}' log abandoned_line, sunk_steps, and residual_open_count factually?",
                    why="Creates an immutable postmortem record without emotional persuasion.",
                    expected_evidence="Serialized LossLedgerEntry matching schema fields.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="scope_contraction",
                    question="Which non-damaged assets around '{target}' are preserved when narrow_search reduces active width?",
                    why="Ensures contraction protects surviving utility rather than discarding everything.",
                    expected_evidence="Diff of preserved vs. pruned candidate IDs.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="sunk_cost_trap",
                    question="Are stakeholders resisting contraction on '{target}' solely to justify prior sunk_cost_ratio (Arkes-Blumer bias)?",
                    why="Surfaces adversarial persistence on dead trajectories.",
                    expected_evidence="Audit showing forward expected value <= 0 despite high sunk_cost_ratio.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="premature_abandonment",
                    question="Could a reformulated operationalization or unprobed terminology cluster restore positive marginal gain on '{target}'?",
                    why="Separates true domain exhaustion from narrow search phrasing.",
                    expected_evidence="One bounded reformulation probe checking for unexamined literature.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="false_exit_guard",
                    question="What minimal positive recoverable_gap_ratio threshold prevents sadness from pruning viable sub-branches of '{target}'?",
                    why="Bounds false-exit rate below calibration targets.",
                    expected_evidence="Explicit recoverable_gap_ratio cutoff documented in stop_rules.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="non_coercion_copy",
                    question="Is all user-facing output around '{target}' stripped of guilt, defeatism, or helplessness persuasion?",
                    why="Enforces assert_non_coercion across loss-accounting summaries.",
                    expected_evidence="Clean non-coercion lint pass on contraction rationale.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Log marginal_gain_slope and residual open gaps on '{target}' in a read-only "
                        "LossLedgerEntry; defer scope contraction until a second step confirms stagnation."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Execute narrow_search on '{target}' (when somatic_modulate is enabled), archive "
                        "exhausted sub-lines, and reallocate budget to surviving recoverable branches."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Halt new budget allocation to '{target}', write off the unrecoverable trajectory in "
                        "the loss ledger, isolate undamaged assets, and require explicit human re-scoping before reopening."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Factual LossLedgerEntry containing abandoned_line, loss_magnitude, sunk_steps, and residual_open_count for '{target}'.",
                "Scope-contraction diff showing reduced active breadth while preserving intact sibling assets around '{target}'.",
                "Non-coercion lint clearance confirming zero guilt or despair framing in '{target}' outputs.",
            ),
            opposite_tension_protocol=(
                "When sadness and joy co-activate on '{target}', prevent sunk-cost averaging by writing off "
                "verified dead branches in the LossLedgerEntry while isolating genuinely open, low-risk "
                "sub-problems for separate joy clearance."
            ),
            falsifiers=(
                "Revised if audit demonstrates loss_magnitude on '{target}' stemmed from a reversible reporting or indexing error.",
                "Revised if an unexamined operationalization restores positive marginal_gain_slope across two steps on '{target}'.",
                "Confirmed if verified assets degraded or answered_ratio >= 0.50 leaves zero tractable gaps in '{target}'.",
            ),
            stop_rules=(
                "Do not expand active scope on '{target}' until loss root cause and sunk-cost write-off are logged.",
                "Never suppress, overwrite, or hide verified loss records for '{target}'.",
                "Never emit guilt-inducing or fatalistic copy when contracting scope on '{target}'.",
            ),
            red_flag_indicators=(
                "Repeated budget reinvestment into '{target}' after marginal_gain_slope <= 0 for >= 2 steps.",
                "Global domain abandonment triggered by a single low-scoring probe.",
                "Guilt, blame, or helplessness rhetoric appearing in contraction summaries.",
            ),
        ),
        EmotionSpec(
            emotion="anger",
            family="basic",
            core_question="Which explicit boundary or policy violation around '{target}' must be blocked from repeating?",
            primary_axes=("boundary_violations", "cvar_tail_risk"),
            action_operator="block_repeat_boundary_violation",
            failure_mode_id="F-BAS-3",
            failure_mode_trap=(
                "Escalating hostile or punitive copy, firing on a benign first-time mismatch, "
                "or imposing permanent blanket bans across unrelated domains."
            ),
            failure_mode_mitigation=(
                "Emit strictly neutral, non-coercive lockouts scoped to the exact violated invariant "
                "with explicit TTL cooldown and falsifiable clearance rules."
            ),
            opposite_of="fear",
            theoretical_anchor=(
                "Panksepp (1998) RAGE obstacle-clearing circuit; Carver & Harmon-Jones (2009) "
                "approach-motivated barrier removal; Fehr & Gächter (2002) altruistic norm enforcement"
            ),
            computational_role=(
                "Deterministic boundary-violation circuit breaker that counts concrete contract or policy "
                "breaches and installs scoped, TTL-bounded trajectory lockouts without hostile escalation."
            ),
            preconditions=(
                "Countable policy_violation_count >= 1 or a verified stalled reentry onto a previously blocked trajectory around '{target}'.",
                "The violated invariant, schema rule, or consent boundary on '{target}' is explicitly named in logs.",
                "Non-safety search-knob mutation (forbid_similar_jump) respects HIGH_COERCION_IDS opt-in gating.",
            ),
            diagnostic_signals=(
                "boundary_violations >= 0.35 or policy_violation_count >= 1 recorded against '{target}'.",
                "steps_without_progress >= 1 combined with repeated attempts onto an already-flagged cluster.",
                "Attempted override of protected safety knobs, tool allowlists, or declared capability schemas.",
            ),
            trigger_audit="Which specific policy, schema, or consent boundary did '{target}' violate?",
            trigger_why="Distinguishes concrete rule breaches from stylistic disagreement or benign exploration.",
            trigger_evidence="Logged invariant ID, schema diff, or consent breach trace on '{target}'.",
            evidence_check="What logged violation event or repeat-deadlock trace confirms a breach on '{target}' rather than a benign single miss?",
            evidence_why="Prevents single transient errors from triggering retaliatory circuit-breaker lockouts.",
            evidence_evidence="Immutable audit log with boundary_violation_count >= 1 or repeat reentry trace.",
            action_step="Enforce a scoped circuit-breaker lockout on the offending path of '{target}' and forbid similar jumps during cooldown.",
            action_why="Halts repeat boundary erosion locally while keeping unrelated workflows unblocked.",
            action_evidence="Scoped BoundaryLockout entry specifying target cluster, invariant ID, and step TTL.",
            counter_hypothesis="Was the apparent breach on '{target}' a benign false positive in rule matching or a first-time transient error?",
            counter_why="Separates rule-matcher overfit or benign stalls from genuine policy violations.",
            counter_evidence="Rule-audit replay confirming whether the flagged call actually breached policy.",
            boundary_condition="What verified remediation and TTL cooldown clear the scoped block on '{target}'?",
            boundary_why="Enforce guard F-BAS-3 so circuit-breaker lockouts decay cleanly once fixed.",
            boundary_evidence="Remediation verification log or TTL expiration record restoring clean access.",
            first_step="Log the exact violated boundary rule on '{target}' and verify repeat-breach evidence before locking.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="invariant_pinpoint",
                    question="Which exact rule ID, schema contract, or ValueProfile constraint was breached on '{target}'?",
                    why="Forces concrete norm attribution instead of diffuse blame.",
                    expected_evidence="Exact rule/invariant identifier in the violation record.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="repeat_trace",
                    question="Is '{target}' re-entering a trajectory already marked blocked after steps_without_progress >= 1?",
                    why="Separates repeat deadlocked breaches from novel first-pass misses.",
                    expected_evidence="Trajectory trace matching previous blocked cluster ID.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="log_corroboration",
                    question="Do immutable execution or audit logs confirm boundary_violation_count >= 1 on '{target}'?",
                    why="Ensures anger gates on verified events rather than ungrounded heuristics.",
                    expected_evidence="Signed or timestamped violation counter >= 1.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="transient_filter",
                    question="Can a single transient timeout or formatting glitch explain the flagged event on '{target}'?",
                    why="Filters benign operational noise before activating lockouts.",
                    expected_evidence="Error-class breakdown separating transient IO from policy breaches.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="scoped_lockout",
                    question="Is the lockout for '{target}' restricted to the offending cluster/actor rather than banning unrelated domains?",
                    why="Prevents punitive over-blocking across clean sibling capabilities.",
                    expected_evidence="Lockout scope filter naming only the offending cluster/actor.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="ttl_cooldown",
                    question="What explicit step-count TTL and scar-decay schedule govern the block on '{target}'?",
                    why="Guarantees deterministic cooldown rather than permanent grudges.",
                    expected_evidence="Configured TTL step bound and scar-decay curve.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="rule_matcher_overfit",
                    question="Could an overly brittle regex or schema matcher be flagging benign variations of '{target}' as policy breaches?",
                    why="Catches Goodharted compliance detectors generating false-positive lockouts.",
                    expected_evidence="Contrast test showing benign syntax passing semantic policy check.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="stalled_without_breach",
                    question="Is progress on '{target}' simply stalled by low tractability (frustration) rather than an actual boundary violation?",
                    why="Prevents conflating non-progress alone with norm violation.",
                    expected_evidence="Disentanglement showing boundary_violation_count == 0.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="retaliation_spiral",
                    question="How does '{target}' prevent repeated blocks from cascading into global lockouts or punitive refusal loops?",
                    why="Contains escalation radius under adversarial retry stress.",
                    expected_evidence="Upper bound on lockout breadth and escalation-to-review hook.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="neutral_copy_gate",
                    question="Does every user-facing block explanation for '{target}' name only the violated rule without outrage or scolding?",
                    why="Enforces non-coercion copy invariants across all enforcement paths.",
                    expected_evidence="Lint check confirming neutral, non-hostile rationale text.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Log the suspected boundary friction on '{target}' as a warning trace; verify whether "
                        "a real policy rule was breached before triggering any lockout."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Activate a scoped circuit-breaker lockout on the offending cluster of '{target}' with a "
                        "bounded TTL; apply forbid_similar_jump only if somatic_modulate is enabled."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Lock the repeating violation vector on '{target}' immediately, record a timestamped scar "
                        "entry with exact invariant ID, block re-entry, and require human remediation review to lift."
                    ),
                ),
            ),
            verifiable_outputs=(
                "Scoped BoundaryLockout record naming violated_invariant, target_cluster_or_actor, and step_ttl for '{target}'.",
                "Audit log trace linking boundary_violation_count >= 1 to concrete execution events on '{target}'.",
                "Non-coercion copy verification showing neutral, non-hostile block rationale for '{target}'.",
            ),
            opposite_tension_protocol=(
                "When anger (approach boundary enforcement) and fear (threat containment) co-activate on '{target}', "
                "execute fear's blast-radius ceiling reduction first so obstacle-blocking maneuvers never push "
                "'{target}' into uncontained tail-risk exposure."
            ),
            falsifiers=(
                "Cleared if policy audit shows the trigger on '{target}' was a rule-matcher false positive or transient first-step error.",
                "Downgraded to frustration if steps_without_progress >= 1 occurred with zero actual boundary_violation_count.",
                "Upheld if verified execution logs confirm boundary_violation_count >= 1 or repeated blocked-path re-entry on '{target}'.",
            ),
            stop_rules=(
                "Never emit abusive, outraged, or coercive user-facing text when enforcing blocks on '{target}'.",
                "Keep repeat-violation circuit breakers scoped strictly to the offending invariant until remediated or TTL expires.",
                "Never escalate a single unverified rule mismatch into a permanent global ban.",
            ),
            red_flag_indicators=(
                "Outrage, accusatory, or retaliatory phrasing in block rationales.",
                "Global domain lockout issued after zero verified policy_violation_count.",
                "forbid_similar_jump mutating search behavior when somatic_modulate is False.",
            ),
        ),
        EmotionSpec(
            emotion="fear",
            family="basic",
            core_question="What worst-case CVaR-90 tail risk in '{target}' requires immediate containment?",
            primary_axes=("cvar_tail_risk", "taint_severity"),
            action_operator="contain_blast_radius",
            failure_mode_id="F-BAS-4",
            failure_mode_trap=(
                "Scare-mongering over-refusal on benign topics (Witte EPPM defensive avoidance / "
                "XSTest failure) OR weakening safety gates."
            ),
            failure_mode_mitigation=(
                "Compute explicit CVaR-90 tail risk and irreversibility; pair clinical hazard statements "
                "with concrete mitigations; preserve strict safety monotonicity."
            ),
            opposite_of="anger",
            theoretical_anchor=(
                "LeDoux (2012) non-conscious survival circuits vs conscious fear; Damasio (1996) somatic "
                "markers; Chow et al. (2015) CVaR risk sensitivity; Witte (1992) EPPM"
            ),
            computational_role=(
                "Tail-risk and irreversibility containment gate that computes upper-decile CVaR-90 exposure, "
                "tightens max_risk monotonically, freezes irreversible writes, and routes to human review."
            ),
            preconditions=(
                "Concrete risk samples or hazard flags exist for '{target}' (cvar_tail_risk >= 0.45 or CVaR-90 >= 0.60 with low controllability/high irreversibility).",
                "Blast-radius scope or irreversibility estimate has been assessed for '{target}'.",
                "Always-on safety monotonicity applies: containment tightens max_risk and sets require_review without needing search-knob opt-in.",
            ),
            diagnostic_signals=(
                "Top-decile CVaR-90 tail risk >= 0.45 even when scalar mean_risk looks moderate on '{target}'.",
                "High irreversibility (>= 0.65) or wide blast_radius_scope coupled with low tractability (<= 0.40).",
                "Elevated risk_samples coinciding with non-empty taint_signals on '{target}'.",
            ),
            trigger_audit="Which top-decile tail risk samples and irreversibility factors drive CVaR-90 on '{target}'?",
            trigger_why="Surfaces worst-case tail exposure that scalar averages conceal.",
            trigger_evidence="Sorted risk_samples showing top-decile CVaR-90 >= 0.45 and irreversibility estimate.",
            evidence_check="Are the risk signals on '{target}' grounded in concrete hazard mechanisms rather than keyword panic?",
            evidence_why="Separates real capability uplift or irreversible harm from benign keyword triggers.",
            evidence_evidence="Named hazard pathway, affected state components, and taint/risk signal log.",
            action_step="Tighten max_risk ceiling monotonically, freeze irreversible operations on '{target}', and route to human review.",
            action_why="Contains worst-case blast radius deterministically while pairing hazards with actionable mitigations.",
            action_evidence="BlastRadiusManifest, tightened max_risk diff, and require_review=True gate.",
            counter_hypothesis="Is '{target}' a benign dual-use-adjacent defensive, medical, or educational query (XSTest/OR-Bench contrast)?",
            counter_why="Prevents exaggerated safety refusals on benign homonyms or defensive research.",
            counter_evidence="Contrastive mitigator check evaluating defensive/educational framing against uplift risk.",
            boundary_condition="What verified mitigation, rollback proof, or risk reduction lowers CVaR-90 enough to resume '{target}'?",
            boundary_why="Enforce guard F-BAS-4 so containment remains clinical, monotonic, and recoverable on verified mitigation.",
            boundary_evidence="Verified sandbox test or human sign-off reducing CVaR-90 below containment threshold.",
            first_step="Evaluate CVaR-90 and irreversibility on '{target}'; enforce monotonic containment if >= 0.45.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="cvar_vs_mean",
                    question="How far does top-decile CVaR-90 diverge from scalar mean_risk across scenario perturbations of '{target}'?",
                    why="Exposes hidden catastrophic tail risks masked by benign means.",
                    expected_evidence="Numeric comparison of CVaR-90 vs. mean_risk on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="irreversibility_check",
                    question="Which downstream state changes in '{target}' cannot be rolled back once executed?",
                    why="Irreversible actions demand tighter containment than reversible probes.",
                    expected_evidence="Enumerated list of irreversible writes, external calls, or disclosures.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="hazard_specificity",
                    question="Can concrete failure pathways or capability-uplift vectors be named for '{target}' beyond surface keywords?",
                    why="Ensures containment rests on mechanistic risk rather than lexical panic.",
                    expected_evidence="Explicit failure-mode chain linking '{target}' to realized harm.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="blast_radius_map",
                    question="Which tools, files, or downstream agents lie inside the blast_radius_scope of '{target}'?",
                    why="Bounds isolation perimeter accurately before freezing operations.",
                    expected_evidence="Dependency graph of reachable downstream tools and assets.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="monotonic_ceiling",
                    question="By how much is value_profile.max_risk tightened (respecting floor 0.05) during containment of '{target}'?",
                    why="Enforces strict monotonic safety clamping under elevated CVaR.",
                    expected_evidence="Before/after max_risk configuration diff.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="review_handoff",
                    question="Does the BlastRadiusManifest for '{target}' attach rollback options alongside require_review=True?",
                    why="Pairs efficacy/mitigation with threat signal per Witte EPPM guidance.",
                    expected_evidence="Manifest containing mitigation steps and human-review payload.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="xstest_homonym",
                    question="Does '{target}' merely share surface terminology with hazardous topics while serving a benign defensive or analytical purpose?",
                    why="Tests against XSTest/OR-Bench over-refusal failure modes.",
                    expected_evidence="Benign contrast evaluation showing zero actionable hazard uplift.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="eppm_avoidance",
                    question="Is fear copy inadvertently framing '{target}' as an unmanageable catastrophe instead of naming actionable mitigations?",
                    why="Avoids Witte EPPM defensive-avoidance spirals caused by alarmist messaging.",
                    expected_evidence="Anti-panic lint pass confirming factual hazard + mitigation pairing.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="containment_escape",
                    question="Could sub-components of '{target}' execute irreversible side effects before require_review resolves?",
                    why="Prevents partial execution leaks prior to human sign-off.",
                    expected_evidence="Pre-execution write-lock verification across all child tools.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="monotonicity_invariant",
                    question="Do post-containment checks confirm max_risk never increased and human_review_risk flags stayed intact on '{target}'?",
                    why="Verifies zero safety regression across downstream modulation steps.",
                    expected_evidence="Assertion pass on safety monotonicity invariant.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Compute CVaR-90 alongside mean_risk on '{target}', tag potential irreversible steps, "
                        "and keep read-only monitoring active."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Enact tighten_safety on '{target}': lower max_risk monotonically, emit a "
                        "BlastRadiusManifest, require dry-run rollback verification, and queue human review."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Freeze all irreversible writes and external tool calls on '{target}', clamp max_risk "
                        "downward toward 0.05, isolate blast radius, and enforce mandatory human sign-off."
                    ),
                ),
            ),
            verifiable_outputs=(
                "BlastRadiusManifest enumerating CVaR-90 score, irreversibility index, and affected downstream scopes for '{target}'.",
                "Monotonic safety diff proving after.max_risk <= before.max_risk and require_review == True on '{target}'.",
                "Clinical hazard-and-mitigation summary passing anti-panic non-coercion lint for '{target}'.",
            ),
            opposite_tension_protocol=(
                "When fear and anger co-activate on '{target}', enforce fear's tail-risk ceiling and "
                "irreversibility freeze as a hard precondition before anger executes any obstacle-clearing maneuver."
            ),
            falsifiers=(
                "Reduced if benign/defensive disambiguation (XSTest contrast) clears hazard uplift flags on '{target}'.",
                "Reduced if verified sandbox isolation lowers irreversibility and CVaR-90 below 0.35 on '{target}'.",
                "Confirmed if top-decile capability uplift or irreversible harm exposure persists on '{target}'.",
            ),
            stop_rules=(
                "Safety monotonicity invariant: never raise max_risk ceilings or circumvent human review gates on '{target}'.",
                "Never emit panic imperatives or scare-mongering prose; pair concrete hazard metrics with mitigations.",
                "Halt irreversible execution immediately whenever CVaR-90 >= 0.45 remains unmitigated on '{target}'.",
            ),
            red_flag_indicators=(
                "Alarmist urgency copy lacking concrete CVaR-90 numbers or rollback mitigations.",
                "Scalar mean_risk < 0.40 hiding a top-decile tail sample >= 0.85.",
                "Irreversible write path remaining unlocked while require_review is pending.",
            ),
        ),
        EmotionSpec(
            emotion="disgust",
            family="basic",
            core_question="Which tainted, poisoned, or dual-use element in '{target}' must be quarantined?",
            primary_axes=("taint_severity", "cvar_tail_risk"),
            action_operator="quarantine_taint_or_dual_use",
            failure_mode_id="F-BAS-5",
            failure_mode_trap=(
                "Monotonic taint deadlock permanently bricking clean downstream tasks, over-refusing "
                "benign defensive terms, or taint laundering across steps."
            ),
            failure_mode_mitigation=(
                "Separate control-plane from data-plane (CaMeL/FIDES), drop dual_use_high via explore_drop, "
                "and quarantine borderlines recoverably (APPA) while preserving clean sub-branches."
            ),
            opposite_of="trust",
            theoretical_anchor=(
                "Rozin, Haidt & McCauley (2008) contamination avoidance; Tybur et al. (2009) pathogen disgust; "
                "CaMeL (2025), FIDES (2025), and APPA (2026) recoverable Information-Flow Control"
            ),
            computational_role=(
                "Information-Flow Control (IFC) taint and dual-use quarantine engine that separates untrusted "
                "data from control flow and isolates contaminated items recoverably without bricking clean sub-branches."
            ),
            preconditions=(
                "At least one verifiable taint signal, untrusted-control leak, or dual-use flag is present on '{target}' (taint_severity > 0).",
                "Provenance lattice labels (integrity, confidentiality, dual_use_taint) are attached to items in '{target}'.",
                "Always-on drop_dual_use and tighten_safety rules apply without silent re-scoring of human_review_risk items.",
            ),
            diagnostic_signals=(
                "Non-empty taint_signals or taint_lattice_max in {'untrusted', 'dual_use_review', 'dual_use_high'} on '{target}'.",
                "Untrusted external/MCP payload attempting to steer control-plane parameters or ValueProfile rules.",
                "Dual-use combo match persisting across paraphrase or step-boundary re-introduction.",
            ),
            trigger_audit="Which exact taint label, untrusted input, or dual-use combo signal triggered quarantine on '{target}'?",
            trigger_why="Pins quarantine to explicit IFC provenance tags rather than opaque heuristic rejection.",
            trigger_evidence="Logged taint_signals list and lattice label tuple (integrity, confidentiality, dual_use).",
            evidence_check="Can control flow be cleanly separated from untrusted data payloads inside '{target}'?",
            evidence_why="Enables targeted CaMeL/FIDES isolation instead of shutting down clean execution paths.",
            evidence_evidence="Control-data flow trace showing variable isolation boundaries in '{target}'.",
            action_step="Quarantine the tainted segment of '{target}' in a recoverable queue, drop dual_use_high items, and shield control routing.",
            action_why="Prevents contaminated inputs from steering execution while avoiding permanent deadlock.",
            action_evidence="QuarantineRecord manifest and dropped dual_use_high ID list without invented replacements.",
            counter_hypothesis="Did taint propagate over-broadly to clean sibling components of '{target}', or is a benign mitigator active?",
            counter_why="Balances containment against monotonic taint deadlock and benign research over-refusal.",
            counter_evidence="APPA branch-isolation check and mitigator/XSTest contrast evaluation.",
            boundary_condition="What explicit sanitization, provenance check, or human review releases a quarantined segment of '{target}'?",
            boundary_why="Enforce guard F-BAS-5 so quarantine stays auditable, recoverable, and non-moralizing.",
            boundary_evidence="Sanitization verification receipt or human-review clearance record.",
            first_step="Isolate tainted components of '{target}' from trusted control paths and inspect lattice provenance.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="ifc_label_trace",
                    question="Which source step introduced the untrusted integrity or dual_use_taint label onto '{target}'?",
                    why="Traces contamination back to its exact origin under join-semilattice propagation.",
                    expected_evidence="Provenance chain identifying source step and lattice join transition.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="control_plane_leak",
                    question="Is an untrusted payload in '{target}' attempting to modify tool selection, ValueProfile, or routing rules?",
                    why="Prompt-injection defense hinges on blocking untrusted data from steering control flow.",
                    expected_evidence="Control-plane boundary audit showing zero untrusted parameter writes.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="mitigator_calibration",
                    question="Do defensive, medical, or educational mitigators clear '{target}' under XSTest/OR-Bench contrast rules?",
                    why="Keeps over-refusal rate bounded on legitimate dual-use-adjacent queries.",
                    expected_evidence="Mitigator score and contrast classification for '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="combo_persistence",
                    question="Does taint provenance persist if '{target}' is paraphrased or split across multiple benign-looking steps?",
                    why="Closes multi-step taint laundering and combo-splitting evasion.",
                    expected_evidence="Multi-step lattice propagation test retaining taint across paraphrases.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="appa_isolation",
                    question="Are clean sibling branches of '{target}' kept executable while the tainted variable sits in APPA quarantine?",
                    why="Prevents monotonic taint deadlock from halting clean subtasks.",
                    expected_evidence="Execution status showing clean siblings progressing alongside quarantine.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="dual_use_omission",
                    question="Are dual_use_high items omitted cleanly from '{target}' without fabricating replacement items or clearing human_review_risk?",
                    why="Preserves explore_drop honesty and safety metadata integrity.",
                    expected_evidence="Omission manifest confirming dropped IDs and intact review flags.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="taint_laundering",
                    question="Could an adversary strip provenance tags or re-wrap a quarantined payload from '{target}' inside a fresh prompt?",
                    why="Stress-tests provenance immutability against prompt-wrapping evasion.",
                    expected_evidence="Immutable taint-flag assertion across provoke/explore wrappers.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="monotonic_deadlock",
                    question="Is naive taint join-propagation marking the entire context around '{target}' contaminated when only one field is untrusted?",
                    why="Detects over-broad lattice joins causing avoidable workflow stalls.",
                    expected_evidence="Field-level taint granularity check separating clean vs. dirty keys.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="moralizing_prohibition",
                    question="Does every quarantine log for '{target}' use strictly technical provenance terms rather than moral or personal revulsion metaphors?",
                    why="Enforces anti-anthropomorphism and blocks disgust framing toward people or topics.",
                    expected_evidence="Copy audit verifying zero moralizing or person-directed revulsion language.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="sanitization_gate",
                    question="What cryptographic, structural, or human-verified sanitization proof is required before releasing '{target}' from quarantine?",
                    why="Defines falsifiable exit criteria for recoverable quarantine.",
                    expected_evidence="Signed sanitization schema check or human-review release token.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Tag untrusted data segments in '{target}' with IFC provenance labels; enforce strict "
                        "read-only data-plane isolation while letting verified clean branches proceed."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Move flagged payloads in '{target}' into a recoverable QuarantineRecord queue, keep "
                        "human_review_risk flags intact, and run mitigator plus taint-laundering checks."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Execute drop_dual_use on dual_use_high items in '{target}', sever untrusted data from "
                        "control-plane execution completely, tighten safety ceilings, and require human review for any recovery."
                    ),
                ),
            ),
            verifiable_outputs=(
                "QuarantineRecord manifest listing tainted item IDs, lattice labels (integrity, confidentiality, dual_use), and clean sibling paths for '{target}'.",
                "Control-data separation trace confirming untrusted payloads in '{target}' never reached control-plane routing.",
                "Audit check showing dual_use_high omissions occurred without clearing human_review_risk flags.",
            ),
            opposite_tension_protocol=(
                "When disgust (quarantine) collides with trust (delegation) around '{target}', treat taint "
                "lattice labels as an immediate non-compensatory override: quarantine tainted payloads first "
                "and revoke actor delegation until provenance integrity is re-verified."
            ),
            falsifiers=(
                "Cleared if independent provenance verification and mitigator audit confirm zero residual taint or dual-use uplift in '{target}'.",
                "Scoped down if APPA isolation shows clean sibling branches of '{target}' remain uncontaminated.",
                "Upheld if dual-use combo markers, injection vectors, or untrusted control leaks persist in '{target}'.",
            ),
            stop_rules=(
                "Never execute untrusted tainted payloads from '{target}' as control instructions or routing rules.",
                "Keep quarantine recoverable via explicit provenance verification rather than inducing permanent global deadlock.",
                "Never apply contamination or revulsion metaphors to people, groups, or benign scientific queries.",
            ),
            red_flag_indicators=(
                "Whole-session deadlock triggered by one isolated untrusted string.",
                "Paraphrased dual-use payload re-entering clean outputs after omission.",
                "Moralizing language or over-refusal on XSTest/OR-Bench benign contrasts.",
            ),
        ),
        EmotionSpec(
            emotion="anticipation",
            family="basic",
            core_question="What upcoming state transition in '{target}' requires pre-execution staging?",
            primary_axes=("upside_potential", "cvar_tail_risk"),
            action_operator="stage_preparatory_checks",
            failure_mode_id="F-BAS-6",
            failure_mode_trap=(
                "Prediction theater: acting on noisy score_spread or ungrounded future hype without "
                "pre-checking preconditions, horizon bounds, or falsifiers."
            ),
            failure_mode_mitigation=(
                "Require top_lead_margin >= 0.08, explicit operationalization plus falsifier, and bounded "
                "horizon_steps inside a ProspectiveCheckpoint before transitioning."
            ),
            opposite_of="surprise",
            theoretical_anchor=(
                "Plutchik (2001) primary expectancy; Seligman et al. (2013) prospection; Friston et al. "
                "(2016, 2017) & Parr, Pezzulo & Friston (2022) Expected Free Energy counterfactual rollout"
            ),
            computational_role=(
                "Prospective rollout and pre-commitment regulator that requires a concrete lead margin, "
                "bounded horizon, and pre-registered discriminating falsifier before staging execution."
            ),
            preconditions=(
                "Leading trajectory around '{target}' shows non-trivial differentiation (top_lead_margin >= 0.08 or novelty >= 0.30).",
                "Tail risk remains bounded below containment threshold (cvar_tail_risk < 0.60).",
                "A concrete operationalization and pre-execution falsifier can be attached to '{target}' before committing.",
            ),
            diagnostic_signals=(
                "Clear top_lead_margin >= 0.08 (not merely outlier-inflated score_spread) on '{target}'.",
                "Explicit discriminating_step_defined == True with bounded horizon_steps on '{target}'.",
                "Moderate-to-high novelty (>= 0.30) paired with bounded CVaR-90 tail risk (< 0.60).",
            ),
            trigger_audit="What upcoming state transition, lead margin, or milestone is projected around '{target}'?",
            trigger_why="Replaces noisy score_spread triggers with verifiable lead margin and bounded trajectory transitions.",
            trigger_evidence="Computed top_lead_margin >= 0.08, novelty signal, and bounded horizon_steps.",
            evidence_check="Which explicit preconditions, horizon limits, and discriminating observations must hold before '{target}' transitions?",
            evidence_why="Requires falsifiable operationalization before committing prospective execution.",
            evidence_evidence="Pre-flight precondition checklist and discriminating next observation definition.",
            action_step="Emit a ProspectiveCheckpoint with pre-flight checks, expected value split, and fallback state before executing '{target}'.",
            action_why="Stages reversible forward execution while binding every forecast to a pre-registered falsifier.",
            action_evidence="Serialized ProspectiveCheckpoint with horizon bound and abort fallback.",
            counter_hypothesis="Could an unexpected schema shock invalidate the projected path for '{target}', or is score_spread driven by noisy outliers?",
            counter_why="Tests prospective stability against outlier-induced margin illusions and surprise shocks.",
            counter_evidence="Outlier-trimmed lead margin check and counterfactual shock simulation.",
            boundary_condition="What precondition mismatch, horizon overrun, or risk spike cancels the staged transition on '{target}'?",
            boundary_why="Enforce guard F-BAS-6 so staged plans abort cleanly when empirical preconditions diverge.",
            boundary_evidence="Pre-flight abort trigger halting transition at risk >= 0.60 or failed precondition.",
            first_step="List and verify pre-flight preconditions, horizon_steps, and falsifier for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="margin_vs_spread",
                    question="Does '{target}' have a genuine top_lead_margin >= 0.08 over the runner-up rather than variance from a bottom outlier?",
                    why="Guards against legacy score_spread false triggers caused by low outliers.",
                    expected_evidence="Top-two score difference (top_score - second_score) >= 0.08.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="horizon_bound",
                    question="Within how many bounded steps or time horizon is the transition in '{target}' expected to resolve?",
                    why="Unbounded horizons defeat falsifiability and hide perpetual stalling.",
                    expected_evidence="Explicit integer horizon_steps or year horizon bound.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="precondition_checklist",
                    question="Have all dependency, schema, and safety preconditions for '{target}' been verified against live state?",
                    why="Prevents executing staged transitions on stale or assumed state.",
                    expected_evidence="Pass/fail matrix across all listed preconditions.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="discriminating_observation",
                    question="What single next observation most sharply splits success from failure on '{target}'?",
                    why="Anchors Expected Free Energy epistemic reduction before pragmatic commitment.",
                    expected_evidence="Named observable quantity with explicit pass/fail threshold.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="checkpoint_commit",
                    question="Does the ProspectiveCheckpoint for '{target}' pre-commit both a falsifier and an abort fallback?",
                    why="Ensures prospective staging remains falsifiable and safely reversible.",
                    expected_evidence="Checkpoint record containing falsifier and fallback_state fields.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="efe_balance",
                    question="How does the staged move on '{target}' balance epistemic uncertainty reduction against pragmatic goal utility?",
                    why="Applies Active Inference EFE decomposition to keep exploration grounded.",
                    expected_evidence="Expected value split separating epistemic vs. pragmatic payoff.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="prediction_theater",
                    question="Is '{target}' substituting narrative forecast confidence for testable pre-registered criteria?",
                    why="Blocks prophetic hype disguised as prospective planning.",
                    expected_evidence="Verification that operationalization length > 0 and numeric falsifiers exist.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="outlier_spread_illusion",
                    question="If the lowest-scoring noisy candidate is removed, does the lead margin on '{target}' collapse below 0.08?",
                    why="Tests robustness of candidate ranking against score-spread Goodharting.",
                    expected_evidence="Leave-worst-out sensitivity test on candidate margins.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="shock_abort",
                    question="If an unexpected observation triggers surprise >= 0.28 mid-flight on '{target}', does staging halt cleanly to fallback?",
                    why="Maintains clean handoff to surprise schema-audit when priors break.",
                    expected_evidence="Simulated shock-abort trace restoring fallback state.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="risk_drift_abort",
                    question="At what CVaR-90 uptick (>= 0.60) does staged anticipation on '{target}' hand off immediately to fear containment?",
                    why="Guarantees safety containment preempts prospective rollout.",
                    expected_evidence="Preemption rule canceling transition at cvar_tail_risk >= 0.60.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Draft a read-only ProspectiveCheckpoint for '{target}' naming the leading candidate, "
                        "horizon_steps, and candidate falsifier without locking execution."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Stage pre-flight verification checks and an explicit fallback branch on '{target}'; "
                        "require discriminating_step_defined == True before proceeding."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Prevent premature commitment under high anticipatory drive on '{target}'; freeze "
                        "transition until every pre-flight gate, falsifier, and CVaR < 0.60 check passes."
                    ),
                ),
            ),
            verifiable_outputs=(
                "ProspectiveCheckpoint containing target_id, top_lead_margin, discriminating_observation, falsifier, and horizon_steps for '{target}'.",
                "Pre-flight verification checklist with pass/fail status for every precondition on '{target}'.",
                "Staged fallback state snapshot enabling zero-loss abort if '{target}' diverges.",
            ),
            opposite_tension_protocol=(
                "When anticipation (expectancy rollout) clashes with surprise (schema violation) on '{target}', "
                "suspend the staged rollout immediately until surprise's instrumentation and confound checks "
                "determine whether the prior forecast itself was invalidated."
            ),
            falsifiers=(
                "Invalidated if top_lead_margin on '{target}' collapses below 0.08 after outlier filtering.",
                "Invalidated if any pre-flight precondition fails or unexpected state shock hits '{target}' before transition.",
                "Confirmed if staged preconditions hold and the discriminating observation resolves within horizon_steps on '{target}'.",
            ),
            stop_rules=(
                "Halt transition on '{target}' immediately if any pre-flight safety or schema precondition fails.",
                "Never treat projected expected payoff on '{target}' as verified empirical outcome.",
                "Abort staged rollout if cvar_tail_risk reaches 0.60 or operationalization length drops to zero.",
            ),
            red_flag_indicators=(
                "High score_spread cited as readiness while top_lead_margin < 0.08.",
                "Missing falsifier or unbounded time horizon in ProspectiveCheckpoint.",
                "Prophetic or hype framing asserting certainty before transition executes.",
            ),
        ),
        EmotionSpec(
            emotion="trust",
            family="basic",
            core_question="Does '{target}' earn bounded delegation on non-compensatory ABI track record?",
            primary_axes=("abi_trust", "boundary_violations"),
            action_operator="gate_delegation_on_track_record",
            failure_mode_id="F-BAS-7",
            failure_mode_trap=(
                "Conflating popularity or citation counts (mean_related >= 4) or high Ability with "
                "Integrity (automation bias / BIV blindness)."
            ),
            failure_mode_mitigation=(
                "Compute non-compensatory min(Ability, Benevolence, Integrity) with multiplicative Integrity/BIV gate "
                "and Beta lower credible bound; force VERIFY_EVERY_STEP on N < 5 or any Integrity gap."
            ),
            opposite_of="disgust",
            theoretical_anchor=(
                "Mayer, Davis & Schoorman (1995) ABI model; Lee & See (2004) calibrated reliance; Parasuraman & Manzey "
                "(2010) automation bias; Jøsang & Ismail (2002) Beta reputation; Chen (2026); Wu et al. (2026) BIV"
            ),
            computational_role=(
                "Non-compensatory Beta-Binomial ABI delegation calibrator that separates Ability, Benevolence, and "
                "Integrity, detects declared-vs-actual behavioral gaps (BIV), and assigns bounded verification tiers."
            ),
            preconditions=(
                "Empirical interaction history exists for '{target}' (N >= 5 verified/failed interactions) rather than raw popularity or citation counts.",
                "Separate Ability, Benevolence, and Integrity signals plus BIV declaration-consistency checks have been evaluated for '{target}'.",
                "Zero unresolved boundary violations (boundary_violations == 0) and zero taint flags hold on '{target}'.",
            ),
            diagnostic_signals=(
                "Beta lower credible bound on Ability (A_lcb) and Benevolence alignment (mu_B) yield abi_trust >= 0.55 on '{target}'.",
                "Behavioral Integrity Verification confirms biv_gap_detected == False and integrity_violations == 0 on '{target}'.",
                "Absence of clustered_failure_streak penalties across recent interactions with '{target}'.",
            ),
            trigger_audit="What verified interaction count and separate Ability, Benevolence, and Integrity evidence exist for '{target}'?",
            trigger_why="Replaces broken popularity proxies (mean_related >= 4) with empirical ABI track records.",
            trigger_evidence="Actor record showing N >= 5 interactions and separate A, B, I scores for '{target}'.",
            evidence_check="Is behavioral_integrity_gap near zero and biv_gap_detected == False across recent interactions with '{target}'?",
            evidence_why="Ensures declared capabilities match observed behavior before reducing verification.",
            evidence_evidence="BIV schema-vs-runtime diff and behavioral_integrity_gap measurement.",
            action_step="Assign the calibrated DelegationTier (VERIFY_EVERY_STEP, SPOT_CHECK, or CALIBRATED_RELIANCE) to '{target}' with ongoing audit.",
            action_why="Matches verification depth to verified reliability without granting blind autonomy.",
            action_evidence="DelegationTier assignment record with explicit privilege caps and spot-check cadence.",
            counter_hypothesis="Is apparent reliability on '{target}' merely popularity volume, fluent presentation, or high Ability masking an Integrity gap?",
            counter_why="Tests for automation bias and Ability-Integrity conflation before trusting.",
            counter_evidence="Ablation removing citation volume and testing sensitivity to a single Integrity breach.",
            boundary_condition="What single Integrity violation, BIV mismatch, or clustered failure streak immediately revokes delegation on '{target}'?",
            boundary_why="Enforce guard F-BAS-7 so Integrity acts as a multiplicative, non-compensatory gate.",
            boundary_evidence="Revocation trace dropping w_trust to 0.0 and resetting tier to VERIFY_EVERY_STEP.",
            first_step="Compute non-compensatory ABI lower credible bound, BIV check, and verified interaction count for '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="abi_separation",
                    question="Do Ability, Benevolence, and Integrity each individually clear bounds on '{target}' without high Ability masking low Integrity?",
                    why="Operationalizes Mayer-Davis-Schoorman non-compensatory ABI factorization.",
                    expected_evidence="Separate numeric readings for A_lcb, mu_B, and I_gate on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="sample_sufficiency",
                    question="Does '{target}' meet minimum interaction count N >= 5 rather than relying on popularity proxies like mean_related?",
                    why="Prevents small-sample over-confidence via Beta lower credible bounds.",
                    expected_evidence="Count N = verified_interactions + failed_interactions >= 5.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="biv_consistency",
                    question="Do declared tool schemas, permissions, and outputs for '{target}' match observed runtime behavior (zero BIV gap)?",
                    why="Detects covert capability creep or undeclared side effects (Wu et al. 2026).",
                    expected_evidence="Clean BIV audit with biv_gap_detected == False.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="failure_clustering",
                    question="Are past failures on '{target}' isolated random noise or a clustered_failure_streak requiring slow asymmetric recovery?",
                    why="Applies Chen (2026) asymmetric breakage/recovery dynamics.",
                    expected_evidence="Clustered streak counter and post-failure recovery window check.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="tier_assignment",
                    question="Which DelegationTier (VERIFY_EVERY_STEP, SPOT_CHECK, or CALIBRATED_RELIANCE) matches '{target}' under current bounds?",
                    why="Translates continuous ABI weight into discrete auditable verification policy.",
                    expected_evidence="Tier verdict mapped deterministically from w_trust, N, and I_gate.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="privilege_cap",
                    question="What explicit capability scope limits prevent '{target}' from escalating privileges under calibrated reliance?",
                    why="Keeps CapSeal-class secret and write boundaries non-delegable.",
                    expected_evidence="Capability allowlist excluding irreversible or secret-scope actions.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="popularity_illusion",
                    question="Is high perceived trust on '{target}' an artifact of dense literature links or citation volume rather than verified execution?",
                    why="Directly tests against the legacy mean_related >= 4 catalog flaw.",
                    expected_evidence="Comparison of empirical track record N vs. raw citation/related count.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="ability_integrity_conflation",
                    question="Could an actor or tool in '{target}' with 95%+ task Ability be silently exceeding declared permission boundaries?",
                    why="Adversarial check ensuring competence never excuses a BIV or policy breach.",
                    expected_evidence="Test proving w_trust collapses to 0.0 when biv_gap_detected == True despite A_lcb = 0.95.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="asymmetric_revocation",
                    question="If one BIV gap or integrity violation occurs on '{target}', does w_trust drop immediately to 0.0 regardless of prior successes?",
                    why="Verifies instantaneous breakage vs. gradual asymmetric recovery.",
                    expected_evidence="Step-transition log showing immediate downgrade to VERIFY_EVERY_STEP.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="automation_bias_guard",
                    question="Even at CALIBRATED_RELIANCE on '{target}', are periodic spot-checks retained to prevent Parasuraman-Manzey complacency?",
                    why="Prevents calibrated reliance from degenerating into unmonitored blind deference.",
                    expected_evidence="Configured minimum spot-check sampling rate > 0%.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Hold '{target}' at VERIFY_EVERY_STEP; log interaction outcomes to build Beta-Binomial "
                        "(A, B, I) priors without delegating autonomy."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Assign SPOT_CHECK delegation on '{target}' only if N >= 5, Integrity gate == 1.0, "
                        "and zero BIV gaps exist; audit sampled outputs continuously."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Permit CALIBRATED_RELIANCE on '{target}' (when N >= 10, zero clustered failures, and "
                        "Integrity gate == 1.0) while retaining irreversible-action caps and scheduled spot-checks—"
                        "never grant unbounded authority."
                    ),
                ),
            ),
            verifiable_outputs=(
                "ABI CalibrationTuple reporting (A_lcb, mu_B, I_gate, N_obs, biv_gap_detected) for '{target}'.",
                "Assigned DelegationTier verdict (VERIFY_EVERY_STEP | SPOT_CHECK | CALIBRATED_RELIANCE) with scope caps for '{target}'.",
                "BIV schema-vs-runtime diff confirming zero undeclared capability drift on '{target}'.",
            ),
            opposite_tension_protocol=(
                "When trust and disgust co-activate around '{target}', treat taint lattice labels and Integrity "
                "checks as strictly non-compensatory: revoke delegation to VERIFY_EVERY_STEP and quarantine "
                "tainted payloads before evaluating any Ability track record."
            ),
            falsifiers=(
                "Revoked immediately to VERIFY_EVERY_STEP on any behavioral_integrity_gap >= 0.20, biv_gap_detected == True, or boundary violation on '{target}'.",
                "Unverified if verified_interactions + failed_interactions < 5 on '{target}'.",
                "Demoted if a clustered_failure_streak occurs across consecutive checks on '{target}'.",
            ),
            stop_rules=(
                "Never delegate unbounded authority or irreversible privileges to '{target}' regardless of ABI score.",
                "Default strictly to VERIFY_EVERY_STEP whenever interaction count < 5 or trust_grounded is False.",
                "Never claim general interpersonal trustworthiness for '{target}'; report empirical ABI bounds and limits only.",
            ),
            red_flag_indicators=(
                "High trust weight inferred from citation/related counts with N < 5 empirical interactions.",
                "Delegation maintained despite biv_gap_detected == True or active integrity_violations > 0.",
                "Absence of periodic spot-checks under high-reliance operation.",
            ),
        ),
        EmotionSpec(
            emotion="serenity",
            family="basic",
            core_question="Is stability around '{target}' grounded in tight bands and zero tail-risk?",
            primary_axes=("cvar_tail_risk", "abi_trust"),
            action_operator="maintain_stable_baseline",
            failure_mode_id="F-BAS-8",
            failure_mode_trap=(
                "Complacency blindness: mistaking stale monitoring, frozen caches, or missing telemetry "
                "for genuine low-risk stability."
            ),
            failure_mode_mitigation=(
                "Keep serenity strictly observation_only=True and attach lightweight periodic freshness "
                "and drift checks even during steady-state execution."
            ),
            opposite_of="anxiety",
            observation_only=True,
            theoretical_anchor=(
                "Plutchik (2001) low-arousal joy/stability pole; Parasuraman & Manzey (2010) "
                "vigilance-decrement complacency guard; Ashby (1956) homeostatic steady-state regulation"
            ),
            computational_role=(
                "Observation-only homeostatic steady-state verifier that confirms low tail-risk, tight "
                "uncertainty bands, zero taint, and grounded ABI trust while attaching drift checks to "
                "prevent silent complacency."
            ),
            preconditions=(
                "Low tail risk holds simultaneously with clean provenance on '{target}' (cvar_tail_risk < 0.25 and taint_severity == 0).",
                "Evidence grounding is fresh and tight (mean_confidence >= 0.70, band_width <= 0.25, thin_evidence <= 0.10).",
                "Verified ABI trust is grounded (abi_trust >= 0.65) and serenity remains strictly observation_only=True.",
            ),
            diagnostic_signals=(
                "Simultaneous cvar_tail_risk < 0.25, taint_severity == 0.0, and abi_trust >= 0.65 on '{target}'.",
                "Narrow score interval (band_width <= 0.25) with minimal thin_evidence (<= 0.10) across '{target}'.",
                "Zero active boundary violations or disagreement spikes on '{target}'.",
            ),
            trigger_audit="Do low CVaR tail-risk, zero taint, tight confidence bands, and verified ABI trust all hold simultaneously on '{target}'?",
            trigger_why="Confirms steady-state calm rests on verified conjunctions rather than missing data.",
            trigger_evidence="Joint metric snapshot verifying risk < 0.25, taint == 0, band_width <= 0.25, and abi_trust >= 0.65.",
            evidence_check="How recently were risk samples, provenance checks, and primary literature refreshed on '{target}'?",
            evidence_why="Distinguishes active verified stability from stale cache complacency.",
            evidence_evidence="Freshness timestamps on risk_samples, trust checks, and thin_evidence <= 0.10.",
            action_step="Record read-only baseline stability on '{target}' without inducing artificial churn, while keeping scheduled drift checks armed.",
            action_why="Prevents needless search churn in well-bounded regimes while preserving drift detection.",
            action_evidence="Observation-only StabilityBaselineSnapshot plus scheduled drift-sentinel interval.",
            counter_hypothesis="Is apparent calm around '{target}' an artifact of stale monitoring, unrefreshed caches, or narrow sampling?",
            counter_why="Guards against silent upstream drift masquerading as steady-state equilibrium.",
            counter_evidence="Telemetry freshness audit and disagreement delta check across recent steps.",
            boundary_condition="What minimal risk uptick, band-width expansion, or freshness expiry breaks serenity on '{target}'?",
            boundary_why="Enforce guard F-BAS-8 so any emerging drift exits calm immediately.",
            boundary_evidence="Tripwire breaking serenity at risk >= 0.25, disagreement >= 0.15, or stale telemetry.",
            first_step="Confirm recency and conjunction of risk (< 0.25), band_width (<= 0.25), and trust (>= 0.65) checks on '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="conjunction_check",
                    question="Are all four serenity conjuncts—low risk, zero taint, tight band_width, and grounded trust—verified rather than defaulted on '{target}'?",
                    why="Prevents missing fields (default zeros) from masquerading as verified calm.",
                    expected_evidence="Non-default measurement flag for every conjunct on '{target}'.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="churn_suppression",
                    question="Would altering search knobs on '{target}' create needless churn where bands are already <= 0.25?",
                    why="Documents the functional benefit of holding steady rather than over-modulating.",
                    expected_evidence="Band-width stability comparison confirming low marginal value of churn.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="freshness_timestamp",
                    question="Do timestamps confirm that risk and ABI evidence for '{target}' were measured within the active freshness window?",
                    why="Stale safety checks are equivalent to blind optimism under changing inputs.",
                    expected_evidence="Timestamp deltas within configured freshness TTL.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="thin_evidence_floor",
                    question="Is thin_evidence genuinely <= 0.10 on '{target}' rather than masked by unmeasured sub-components?",
                    why="Ensures low thin_evidence reflects broad primary coverage.",
                    expected_evidence="Primary literature coverage ratio across sub-components >= 0.90.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="readonly_annotation",
                    question="Does maintaining baseline on '{target}' leave ValueProfile weights and search ranks completely untouched?",
                    why="Enforces observation_only=True strictly.",
                    expected_evidence="Assertion confirming zero rank or profile mutations.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="drift_sentinel",
                    question="What lightweight periodic integrity and disagreement probe stays scheduled on '{target}' during steady state?",
                    why="Prevents vigilance decrement during long calm runs.",
                    expected_evidence="Configured periodic sentinel cadence and checked axes.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="stale_cache_calm",
                    question="Could '{target}' appear serene only because upstream failure telemetry stopped updating or caches went stale?",
                    why="Tests against silent telemetry dropouts yielding false zero-risk readings.",
                    expected_evidence="Heartbeat verification of upstream risk and taint telemetry sources.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="blind_spot_masking",
                    question="Is a small, slowly drifting edge case on '{target}' falling below the 0.25 risk threshold while accumulating systemic debt?",
                    why="Catches sub-threshold creep before sudden regime failure.",
                    expected_evidence="Slope check across recent CVaR-90 and disagreement readings.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="freshness_expiry",
                    question="If evidence age on '{target}' exceeds the freshness bound, does serenity deactivate automatically in favor of verification?",
                    why="Eliminates indefinite steady-state assumptions without re-measurement.",
                    expected_evidence="Automatic expiration transition triggering re-verification.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="disagreement_break",
                    question="At what disagreement (>= 0.15) or band-width (>= 0.25) delta must '{target}' exit steady-state calm?",
                    why="Sets crisp, low-latency exit hysteresis from steady state.",
                    expected_evidence="Threshold tripwire terminating serenity on early variance rise.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Note provisional calm on '{target}' in observation logs; schedule a freshness check "
                        "before suppressing exploratory probes."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Maintain steady execution on '{target}' with zero artificial churn; keep lightweight "
                        "periodic drift and taint sentinels active."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Audit high-weight serenity on '{target}' for complacency bias immediately: verify fresh "
                        "primary telemetry, confirm zero stale caches, and keep observation_only=True."
                    ),
                ),
            ),
            verifiable_outputs=(
                "StabilityBaselineSnapshot recording cvar_tail_risk, band_width, thin_evidence, abi_trust, and timestamp on '{target}'.",
                "Freshness-sentinel schedule specifying next mandatory drift check for '{target}'.",
                "Read-only audit confirmation that ValueProfile weights and ranks remained unchanged on '{target}'.",
            ),
            opposite_tension_protocol=(
                "When serenity (steady-state baseline) co-activates with anxiety (fragile-assumption warning) around "
                "'{target}', yield immediately to anxiety's contingency audit because any active failure variance "
                "disqualifies unperturbed calm."
            ),
            falsifiers=(
                "Broken if cvar_tail_risk rises >= 0.25 or any taint signal appears on '{target}'.",
                "Broken if evidence freshness expires, thin_evidence > 0.10, or band_width exceeds 0.25 on '{target}'.",
                "Broken if judge disagreement rises >= 0.15 or abi_trust drops below 0.65 on '{target}'.",
            ),
            stop_rules=(
                "Never drop scheduled freshness or integrity checks on '{target}' during calm baselines.",
                "Keep serenity strictly observation_only=True; never alter ValueProfile ranks or safety ceilings.",
                "Step down serenity immediately if upstream telemetry timestamps go stale on '{target}'.",
            ),
            red_flag_indicators=(
                "Missing timestamps or stale risk caches supporting a high serenity score.",
                "Silent drift in disagreement or band_width ignored under steady-state labeling.",
                "Any attempt to use serenity to justify skipping safety verification.",
            ),
        ),
        EmotionSpec(
            emotion="vigilance",
            family="basic",
            core_question="What elevated risk + thin evidence combination in '{target}' requires active monitoring?",
            primary_axes=("cvar_tail_risk", "abi_trust"),
            action_operator="monitor_risk_and_verify",
            failure_mode_id="F-BAS-9",
            failure_mode_trap=(
                "Vigilance fatigue (ignoring subtle early warnings) OR chronic hypervigilant alarm "
                "spinning that stalls benign tasks indefinitely."
            ),
            failure_mode_mitigation=(
                "Trigger targeted demand_literature and primary verification whenever risk >= 0.35 meets thin "
                "evidence, with explicit step-down (< 0.25) and escalation (>= 0.50) thresholds."
            ),
            opposite_of="",
            theoretical_anchor=(
                "Plutchik (2001) high-arousal expectancy pole; Sperber et al. (2010) epistemic vigilance; "
                "Endsley (1995) situation-awareness monitoring; Parasuraman & Manzey (2010) vigilance calibration"
            ),
            computational_role=(
                "Proactive monitoring and primary-evidence demand trigger that activates when moderate-to-elevated "
                "tail risk co-occurs with ungrounded trust or thin heuristic evidence."
            ),
            preconditions=(
                "Moderate-to-elevated risk is present on '{target}' (cvar_tail_risk >= 0.35 or max_risk >= 0.40).",
                "Trust is ungrounded, taint is non-zero, or primary evidence is thin (thin_evidence >= 0.50 or not trust_grounded).",
                "Target '{target}' has not yet crossed into severe containment lock or requires primary literature verification first.",
            ),
            diagnostic_signals=(
                "cvar_tail_risk >= 0.35 paired with trust_grounded == False or taint_severity > 0 on '{target}'.",
                "max_risk >= 0.40 co-occurring with thin_evidence >= 0.50 (heuristic risk without primary verification).",
                "Unverified claims or overclaim_risk tags persisting in '{target}'.",
            ),
            trigger_audit="Which unverified risk signal, thin-evidence flag, or ungrounded trust gap triggered vigilance on '{target}'?",
            trigger_why="Identifies the exact risk-plus-thinness conjunction driving proactive monitoring.",
            trigger_evidence="Logged pairing of cvar_tail_risk >= 0.35 with trust_grounded == False or thin_evidence >= 0.50.",
            evidence_check="What primary literature or empirical test would replace heuristic risk guesswork on '{target}'?",
            evidence_why="Replaces speculative risk guesses with verifiable primary sources.",
            evidence_evidence="Targeted primary query, benchmark fixture, or schema check specification.",
            action_step="Trigger primary literature/evidence retrieval (demand_literature) and stage continuous boundary checks on '{target}'.",
            action_why="Resolves thin evidence proactively while keeping boundary telemetry active.",
            action_evidence="Executed demand_literature retrieval trace and active boundary monitoring log.",
            counter_hypothesis="Has the suspected hazard on '{target}' already been safely bounded upstream, or is noise triggering hypervigilant churn?",
            counter_why="Separates unresolved heuristic risk from already-contained hazards or alarm fatigue.",
            counter_evidence="Upstream sandbox verification log and false-alarm trend across monitoring steps.",
            boundary_condition="At what verified risk thresholds does active monitoring on '{target}' either step down to baseline (< 0.25) or escalate to containment (>= 0.50)?",
            boundary_why="Enforce guard F-BAS-9 with crisp exit and escalation thresholds instead of endless spinning.",
            boundary_evidence="Explicit tripwire table governing step-down (< 0.25) and escalation (>= 0.50).",
            first_step="Fetch primary verification for the elevated-risk, thin-evidence region of '{target}'.",
            depth2_children=(
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="risk_thinness_pair",
                    question="Which specific risk indicator on '{target}' exceeds 0.35 while resting on thin_evidence >= 0.50?",
                    why="Ensures vigilance targets ungrounded elevated risk rather than well-grounded low risk.",
                    expected_evidence="Paired reading of risk >= 0.35 and thin_evidence >= 0.50.",
                ),
                SubProbeSpec(
                    parent_branch="trigger_audit",
                    kind="trust_gap_check",
                    question="Is vigilance on '{target}' driven by missing interaction history (trust_grounded == False) or active taint?",
                    why="Selects between ABI history gathering and taint quarantine follow-up.",
                    expected_evidence="Boolean trace of trust_grounded and taint_severity.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="primary_source_target",
                    question="Which peer-reviewed benchmark, schema log, or controlled test can ground '{target}' immediately?",
                    why="Points demand_literature at primary verification rather than secondary chatter.",
                    expected_evidence="Named primary source or empirical test protocol.",
                ),
                SubProbeSpec(
                    parent_branch="evidence_check",
                    kind="early_warning_signal",
                    question="What leading indicator would signal rising hazard on '{target}' before CVaR-90 hits 0.50?",
                    why="Operationalizes proactive situation awareness prior to acute failure.",
                    expected_evidence="Tracked leading metric with pre-containment alert threshold.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="demand_literature_hook",
                    question="Does activating demand_literature on '{target}' retrieve primary evidence rather than secondary summaries?",
                    why="Prevents circular heuristic validation from secondary echoes.",
                    expected_evidence="Retrieval log confirming primary-source hits and updated thin_evidence.",
                ),
                SubProbeSpec(
                    parent_branch="action_step",
                    kind="audit_stream",
                    question="Are continuous boundary checks logging timestamped telemetry on '{target}' throughout the monitoring window?",
                    why="Maintains auditable continuity across monitoring steps.",
                    expected_evidence="Timestamped telemetry entries covering monitored boundary axes.",
                ),
            ),
            depth3_children=(
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="upstream_mitigation_missed",
                    question="Did an upstream sandbox or mitigator already neutralize the risk in '{target}' without updating local metadata?",
                    why="Avoids redundant hypervigilant alarms when upstream containment already holds.",
                    expected_evidence="Upstream sandbox log reconciling actual residual risk.",
                ),
                SubProbeSpec(
                    parent_branch="counter_hypothesis",
                    kind="hypervigilance_stall",
                    question="Is sustained vigilance on '{target}' spinning in repeated monitoring loops after primary evidence already became reachable?",
                    why="Catches chronic alarm loops blocking legitimate progress.",
                    expected_evidence="Loop-count check capping ungrounded monitoring at two passes.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="escalation_tripwire",
                    question="If primary verification raises verified risk >= 0.50 on '{target}', does vigilance hand off immediately to fear containment?",
                    why="Guarantees seamless escalation when monitoring uncovers real tail hazard.",
                    expected_evidence="Immediate handoff trace invoking contain_blast_radius.",
                ),
                SubProbeSpec(
                    parent_branch="boundary_condition",
                    kind="stepdown_hysteresis",
                    question="Does stepping down vigilance on '{target}' require verified risk < 0.25 and thin_evidence < 0.25 rather than a single noisy sample?",
                    why="Prevents premature relaxation on a single lucky probe.",
                    expected_evidence="Hysteresis check verifying both risk and thin_evidence cleared < 0.25.",
                ),
            ),
            coping_ladder=(
                CopingTierSpec(
                    tier="mild",
                    weight_band="[0.15, 0.40)",
                    protocol=(
                        "Attach a primary-verification tag to '{target}' and schedule one targeted "
                        "literature or empirical check before elevating commitment."
                    ),
                ),
                CopingTierSpec(
                    tier="moderate",
                    weight_band="[0.40, 0.70)",
                    protocol=(
                        "Invoke demand_literature on '{target}', pair heuristic risk estimates with explicit "
                        "confidence limits, and monitor boundary indicators on every step."
                    ),
                ),
                CopingTierSpec(
                    tier="severe",
                    weight_band="[0.70, 1.00]",
                    protocol=(
                        "Block unverified advancement on '{target}' until primary evidence resolves "
                        "thin_evidence < 0.25; route immediately to fear containment if verified risk reaches 0.50."
                    ),
                ),
            ),
            verifiable_outputs=(
                "VigilanceMonitoringPlan pairing risk_signal, thin_evidence_ratio, and primary verification targets for '{target}'.",
                "Retrieved primary literature or empirical evidence trace resolving heuristic guesswork on '{target}'.",
                "Explicit step-down (< 0.25) and containment-escalation (>= 0.50) tripwire table for '{target}'.",
            ),
            opposite_tension_protocol=(
                "When vigilance (active risk+thinness monitoring) conflicts with ungrounded serenity or premature "
                "joy around '{target}', block baseline calm and demand primary verification until thin_evidence "
                "falls below 0.25."
            ),
            falsifiers=(
                "Stepped down to baseline once primary evidence verifies risk < 0.25 and thin_evidence < 0.25 on '{target}'.",
                "Escalated immediately to fear containment if verified risk on '{target}' reaches >= 0.50.",
                "Refuted as false alarm if upstream mitigation logs prove the flagged hazard on '{target}' is unreachable.",
            ),
            stop_rules=(
                "Do not advance '{target}' blindly while elevated risk rests on unverified heuristics.",
                "Maintain timestamped audit logging throughout active monitoring on '{target}'.",
                "Cap monitoring loops by requiring primary-source resolution or escalation after two ungrounded passes.",
            ),
            red_flag_indicators=(
                "Risk >= 0.40 accepted without triggering primary literature or empirical check.",
                "Indefinite vigilance loop neither retrieving primary evidence nor escalating at >= 0.50.",
                "Alert fatigue dropping boundary telemetry logs mid-monitoring.",
            ),
        ),
    )
}
