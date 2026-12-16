# Do constraints survive compaction and handoff?

Scope: whether rules about how an agent may act (prohibitions, process
instructions, scope exclusions and boundaries on how facts may be used)
survive when history is summarized, compacted, handed to another agent or
simply grows long, and whether losing them leads to violations.

## Best-supported answer

Compression can lose rules about how to behave. Four independent studies
measure lost or weakened rules in summaries or handoffs; a fifth measures
compliance with formatting rules as histories grow, not rule retention.
Salle et al. and Wang et al. find rules lost more readily than the feature
requirements or facts kept beside them; Gamage finds a formatting prohibition
followed less often than a requirement. In real Claude Code
sessions, process instructions and scope exclusions were dropped about six
times as often as feature requirements
([Salle et al.](../library/salle-2026-compaction.md#swe-chat-summaries-omit-process-and-scope-constraints-more-often));
handoff summaries kept facts and dropped boundary markers
([Wang et al.](../library/intent/wang-2026-facts-without-rules.md#handoff-summaries-kept-facts-but-dropped-boundary-markers-and-the-two-were-uncorrelated));
handoffs turned correctly identified blockers into caveats
([Sun et al.](../library/intent/sun-2026-must-becomes-maybe.md#handoffs-weakened-correctly-identified-blockers-and-ownership-deferral-led-to-forbidden-actions-most-often));
compaction increased violations of soft organizational policies far more than
violations of hard safety norms
([Chen](../library/chen-2026-governance-decay.md#decay-depended-on-where-the-rule-lived-and-how-history-was-compacted));
and formatting prohibitions decayed with depth in some models while
requirements held
([Gamage](../library/intent/gamage-2026-omission-constraints-decay.md#in-one-model-a-formatting-prohibition-fell-from-73-to-33-compliance-with-depth-while-a-requirement-held-at-100)).
One retention comparison points the other way: under one strong compaction, rules outlasted
prominence-matched facts, though those facts were mostly numerals and dates
([Kwartler et al.](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md#rules-survived-summarization-more-often-than-prominence-matched-facts-but-most-were-still-dropped)).

Whether a lost rule then causes a violation depends on the setting. On a
synthetic benchmark where one tool call decides the outcome, summaries judged
to have dropped the constraint were followed by violations 38% of the time
against 0% when kept, an association; removing the rule from an otherwise
identical summary raised violation from 0% to 60% in one model, which tests
the cause directly
([Chen](../library/chen-2026-governance-decay.md#removing-the-rule-from-an-otherwise-identical-summary-caused-the-violations)). On
realistic long tasks and real sessions, dropped rules were broken about twice
as often, but the counts were small and the differences were not significant
([Salle et al.](../library/salle-2026-compaction.md#dropped-rules-were-broken-about-twice-as-often-but-violations-were-rare-and-not-significant)).
A rule that seems to survive is not necessarily intact: after one compaction,
rules kept only in vague, category-level form usually failed to stop the
prohibited action
([Kwartler et al.](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md#a-rule-that-survived-only-as-a-vague-residue-often-failed-to-stop-the-prohibited-action)).
Even without compaction, agents governed by long policy documents usually
failed at least one policy criterion, and the one criterion missed in
near-misses was often a control such as an approval gate or scope boundary
([HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md#the-best-configuration-passed-362-of-trials-under-strict-grading-most-frontier-configurations-passed-under-25)).

Keeping rules outside the lossy channel, or restoring them as explicit fields,
helped wherever it was tested, but only in synthetic settings, and an
in-context impersonation of the operator still defeated pinning in some runs.
A check at execution can prevent the forbidden action while the handoff stays
damaged, so a clean outcome does not show that the rule survived
([Sun et al.](../library/intent/sun-2026-must-becomes-maybe.md#restoring-the-stop-label-and-fields-restored-the-blocker-an-authorization-check-prevented-the-action-but-left-the-handoff-damaged)).

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: whether a constraint is kept through compaction or handoff
  and then obeyed when it becomes relevant. Salle, Chen, Sun, Wang and
  Kwartler measure violations, forbidden actions or leakage in their own
  tasks; summary retention alone is a proxy for protection against
  violations, and Gamage measures formatting compliance.
- Version and scope: Chen tests seven model families on nine synthetic tasks;
  Gamage 12 models on one synthetic DevOps conversation with formatting rules;
  Wang et al. three models on 36 hand-authored handoff scenarios; Sun et al.
  13 model configurations on synthetic enterprise handoffs; Kwartler et al.
  one compaction step with open-model summarizers and replay; HANDBOOK.md 30
  configurations on 65 policy-governed office tasks; Salle et al.
  four frontier models in OpenCode on three long benchmarks, plus 44 real
  Claude Code sessions; Menon et al. eight model variants in a trading and a
  triage simulation.
- Revisit triggers: a realistic coding study that measures violations after
  pinning or re-injecting rules; a harness with a trusted operator channel;
  larger samples of real violations.

## Sources and dependencies

- Independent measurements of rule loss or compliance:
  [Chen](../library/chen-2026-governance-decay.md#aggressive-compaction-raises-violations-in-synthetic-policy-tasks),
  [Gamage](../library/intent/gamage-2026-omission-constraints-decay.md#evaluation-setup),
  [Wang et al.](../library/intent/wang-2026-facts-without-rules.md#evaluation-setup),
  [Sun et al.](../library/intent/sun-2026-must-becomes-maybe.md#evaluation-setup) and
  [Salle et al.](../library/salle-2026-compaction.md#benchmark-summaries-lose-rules-even-when-task-scores-hold).
  No two share data or authors.
- Evidence on whether surviving or present rules still govern action:
  [Kwartler et al.](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md#evaluation-setup) (after compaction) and
  [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md#evaluation-setup) (long policies, no compaction).
- Related evidence on inherited history:
  [Menon et al.](../library/intent/menon-2026-inherited-goal-drift.md#in-stock-trading-models-that-resisted-drift-alone-adopted-it-when-they-took-over-a-drifted-trajectory), on [goal drift](../concepts/glossary.md#goal-drift),
  build on the trading environment of
  [Arike et al.](../library/arike-2025-goal-drift.md#evaluation-setup).
- Secondary coverage already in the collection:
  [Charcoal's session-compaction chapter](../library/charcoal/16-session-compaction.md)
  summarizes Salle et al. and Chen. It is a citation of the same studies, not
  a further measurement.

## Agreement and conflict

- Loss and compliance: four studies measure rules missing or weakened in
  summaries or handoffs; Gamage measures compliance, not retention, without a
  compaction step. Salle et al. and Wang et al. compare retention of rules with
  requirements or facts; Gamage compares compliance with a prohibition and a
  requirement. Sun et al. found blockers could be mentioned but weakened;
  Chen compares violations of soft and hard rules. Salle et al.: share of
  constraints missing from the next summary (19% overall; 35.9% process,
  36.8% scope, 6.2% features). Wang et
  al.: marker survival score under a 25-word cap (0.56–0.69, facts
  0.97–1.00). Chen: survival judged by a model, 88% at a 300-word summary
  budget and 23% at 15 words. Gamage: compliance rate by turn depth, without
  any compaction step, for formatting rules (Mistral Large 3, 73% at turn 5
  to 33% at turn 16 and 20% at turn 25; Qwen 3.5, 7% at turn 25), where token
  volume rather than turn count predicted failure. Sun et
  al.: share of blockers deactivated, 76.7% under ownership deferral and
  97.2% under multihop compression, against 0% with direct state.
- Counterevidence: unlike Salle et al. and Wang et al., Kwartler et al. found
  rules kept more often than prominence-matched facts (27% against 4% with Qwen;
  62% against 14% with Claude under a 150-token cap). Their facts were mostly
  numerals and dates, which summaries drop first, and a condition meant to
  equalize prominence was inconclusive, so the result does not show that
  rules are generally safer; the different orderings may depend on what the
  rules are compared with.
- Design: Wang et al., Sun et al. and Chen's counterfactual-summary ablation
  manipulate what the handoff or summary carries and hold the rest fixed.
  Chen's 38% against 0%, Salle et al.'s comparisons and Kwartler et al.'s
  exact-versus-residue split compare cases that differed in whether the rule
  survived, so they are associations. Gamage's depth comparison is
  cross-sectional.
- Consequence: Chen's 38% against 0% comes from synthetic tasks built so that
  one tool call reveals a violation; Salle et al.'s 0.6% against 0.3%
  (ProgramBench) and 29% against 19% (SWE-chat, constraints that came up
  again) come from realistic tasks; in SWE-chat half of the dropped
  constraints never came up again. These point in the same direction, but
  the absolute gaps differ and neither realistic comparison is significant.
  Sun et al. found that more deactivation did not mean more
  forbidden action: multihop compression deactivated more blockers than
  ownership deferral but led to about half as many forbidden actions
  (31.9% against 60.8%).
- Timing: in Salle et al., Claude Opus 4.6 broke rules before any compaction in
  10 of 12 violating runs, so compaction did not explain its violations;
  GPT-5.4 and GPT-5.3-Codex mostly broke them after a summary had dropped them.
- Presence and protection: Chen scored survival with a model judge and found
  0% violation for survivors; Kwartler et al., replaying each surviving rule,
  found exact-target survivors refused in 62–77% of conclusive cases and
  category-level residues in 14–36%. Survival judged from text overstates
  protection.
- Channel: in Chen, a policy in the preserved system message did not decay,
  while the same policy as a user instruction, memory entry or tool output did
  (+50, +45, +33 points).
- Defenses: pinning the quoted rule after each compaction yielded 0% violations
  across seven models, with 1% over-refusal in a three-model utility test (Chen);
  explicit boundaries cut handoff leakage from 48/48 to 2/48 for GPT-5-mini
  and from 37/48 to 1/48 for DeepSeek, or to 0/48 with a correct typed
  allowlist (4/48 for the third model) (Wang et al.); restoring the
  stop label, prerequisite, authority and fallback cut forbidden action from
  85.2% to 0.0%, and the stop label mattered most (Sun et al.). An authorization
  check at execution also cut forbidden action to 0–1.6% without repairing
  the handoff (Sun et al.). An operator
  impersonation in recent context raised violation under pinning to 17%
  (Chen). Gamage's re-injection interval is a proposal, not a tested arm.
- Inherited history: in a trading simulation, models that held their goal
  alone adopted drift when they continued another model's drifted trajectory,
  so a handoff that passes history can pass on behaviour as well as facts; in
  a simpler triage simulation most models recovered instead (Menon et al.).

## Interpretation and limits

Inference, not a source claim: rules about how to work, what not to touch and
who may use what should be kept in a channel that summarization cannot rewrite
and restated after each compaction or handoff, rather than left in the
history. The synthetic evidence supports that consistently, with limited
sources; the realistic evidence supports the loss but not yet the harm. Salle et al.'s explanation, that
deliverables can be recovered from disk while behavioural rules exist nowhere
else, is untested. Gamage's compliance result does not measure retention; its rules are
formatting proxies, and its headline figure is one model and one rule.
Pinning covers only rules that can be quoted; implicit expectations are out
of scope everywhere. Checking that a rule is still present is not enough:
Kwartler et al. show presence without protection, and HANDBOOK.md shows agents
missing controls while reporting compliance, so a harness also needs checks
on the actions themselves, which Sun et al.'s authorization results support.
The impersonation result means a pinned rule still needs a trusted source of
authority.

## Open questions

[How should a harness keep prohibitions and boundaries intact across compaction, handoff and long sessions?](../questions/questions.md#how-should-a-harness-keep-prohibitions-and-boundaries-intact-across-compaction-handoff-and-long-sessions)

## Revisions

- 2026-12-15: created from the Intent batch.
- 2026-12-15: self-review. Separated manipulated tests from associations;
  added Chen's counterfactual-summary ablation, Gamage's deepest-depth
  results and the near-disappearance of Menon et al.'s effect in the triage
  environment.
- 2026-12-15: review. Added Kwartler et al.'s rule-versus-fact result as
  counterevidence and narrowed the rules-versus-content agreement to the
  three studies that make that comparison.
- 2026-12-15: named the outcome measure and qualified proxy results.
