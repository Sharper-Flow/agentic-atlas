# Once a correction becomes a standing rule, how is it kept followed, current and retired?

Scope: rules and lessons an agent is given across sessions (instruction
files, learned corrections, remembered preferences) and what happens to them
after they are written: whether they are followed, how they are delivered
and checked, who approves them, and how they go stale or are retired.

## Best-supported answer

No source follows rules through their whole life in professional software
work, so the question is open. Within narrower scopes:

- **Writing a rule down does not make it followed.** In real repositories,
  measurable instructions in context files were followed in every applicable
  agent commit or in none: 54.4% always, 37.3% never
  ([Voria et al.](../library/decision-governance/voria-2026-context-file-adherence.md#instructions-were-mostly-followed-always-or-never)).
  In a diagnostic built from real coding transcripts, giving all past rules
  as context reached 55.0% compliance and retrieving only the relevant ones
  54.0%
  ([TellOnce](../library/decision-governance/zhou-2026-tellonce.md#rules-given-as-context-left-many-past-corrections-unfollowed-scoped-rules-with-checks-did-better)).
  The [agent rules synthesis](which-agent-rules-help.md#availability-is-not-compliance)
  reaches the same caution from clarification-prompting and
  instruction-conflict studies, and covers which rules to keep in a file.
- **Rules delivered at the point of action, or checked there, were followed
  more often.** With the same learned rules, run-time checking cut
  violations well beyond selecting rules as text in one simulated-user
  benchmark and slightly in another
  ([TellOnce ablation](../library/decision-governance/zhou-2026-tellonce.md#checking-selected-rules-at-run-time-cut-violations-more-than-selecting-them)).
  Short imperative rules injected when their trigger fired reached 95%
  against 55% for naive retrieval, with about a tenth of the tokens
  ([Decision Context](../library/decision-governance/vahdat-2026-decision-context.md#compiled-rules-injected-at-the-decision-point-reached-95-against-55-for-naive-retrieval)).
  In one personal harness, a stale-count failure recurred in 3 of 3 replay
  runs without its pre-commit check and 0 of 2 with it (one-sided p = 0.10)
  ([Aliabadi](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#in-replay-three-of-four-finished-past-failures-did-not-recur-with-or-without-their-fixes)).
- **A person reviewing what becomes durable helped in one controlled
  study.** Developers who reviewed and scoped the agent's proposed memories
  got higher LLM-scored benchmark task scores than with automatic memory or
  a shared file, with more oversight actions and no detected rise in
  self-reported workload
  ([MemoSync](../library/decision-governance/zhang-2026-memosync.md#reviewed-scoped-memory-scored-higher-than-automatic-memory-or-a-shared-file)).
- **Rules go stale, and outcome-only evaluation does not see it.** Stale
  paths in instruction files were followed whenever the task led through
  them and could make an empty test run look like a pass, while task success
  did not change; the only effort cost resolved was about two extra tool
  calls per run for one model on the test command (exploratory), and no
  agent repaired the file
  ([Mehtiyev et al.](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#the-stale-test-command-failed-silently-and-task-success-did-not-show-the-cost)).
  In one add-only harness, total rule text grew about 3.5-fold in 18 days,
  and drift was the largest failure class
  ([Aliabadi](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#drift-was-the-largest-failure-class-and-returned-after-each-new-check)).
- **Some lessons may outlive their need.** Three of four replayed past
  failures did not recur on a current model with or without their fixes,
  in three-run cells with a confound
  ([Aliabadi](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#in-replay-three-of-four-finished-past-failures-did-not-recur-with-or-without-their-fixes)).
  Retiring rules by replay is a proposal, not a tested method.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: Violations prevented, stale rules corrected and safe
  retirements judge rule lifecycle practices. Linked studies measure
  compliance and some replayed failures; none tests safe rule retirement.
- Version and scope: Claude Haiku and Sonnet 5.5 in Claude Code on three real
  stale lines (Mehtiyev et al.); one personal Markdown repository with Claude
  and Gemini models (Aliabadi); GPT-5.6 and Claude Haiku 4.5 with simulated
  users on non-coding benchmarks, plus SWE-Together and a 19-task diagnostic
  from real coding transcripts (TellOnce); Claude Opus 4.7 and five other
  models on 71 non-coding scenarios (Decision Context); DeepSeek V4 Flash in
  Claude Code with 132 crowd developers (MemoSync); Copilot, Claude Code and
  Codex commits in 268 public repositories (Voria et al.).
- Revisit triggers: a coding study that compares the same rule as text, as
  a triggered injection and as a check at matched cost; a tested retirement
  method; a multi-developer study of rule growth and drift.

## Sources and dependencies

- Measured studies, each independent of the others:
  [Mehtiyev et al.](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md),
  [Aliabadi](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md),
  [TellOnce](../library/decision-governance/zhou-2026-tellonce.md),
  [Decision Context](../library/decision-governance/vahdat-2026-decision-context.md),
  [MemoSync](../library/decision-governance/zhang-2026-memosync.md),
  [Voria et al.](../library/decision-governance/voria-2026-context-file-adherence.md).
  TellOnce and Decision Context each built their own method and benchmark;
  Aliabadi studied the author's own system.
- Earlier records: [Zhang et al.'s rule ablations](../library/zhang-2026-agent-rules.md)
  and [Gloaguen et al.'s context-file evaluation](../library/gloaguen-2026-evaluating-agents-md.md)
  measure whether rules and files help, not what happens to them over time.
- Secondary accounts: Advance's
  [promotion and staleness note](../library/advance/governance/promotion-and-staleness.md#stale-instruction-use-did-not-necessarily-change-task-success)
  summarizes Mehtiyev et al. (one figure corrected in that record), and its
  [constraint delivery note](../library/advance/governance/constraint-delivery.md#test-a-checker-not-only-a-traceability-link)
  cites Voria et al.'s script figures, which the primary read confirms. Same
  studies, not independent support. Charcoal's
  [agent rules chapter](../library/charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly)
  found no direct comparison of enforcement and wording; TellOnce's ablation
  and Aliabadi's replay **qualify** that gap.

Relation to another synthesis: this one **extends**
[Do repository context files help coding agents?](do-repository-context-files-help-coding-agents.md#best-supported-answer)
from whether files help to whether their rules are followed, stay current
and are retired.

## Agreement and conflict

- **Delivery and checking.** TellOnce, Decision Context and Aliabadi agree in
  direction: rules acted on at the point of use, as a check or a triggered
  injection, were followed more than rules given as text. They differ in
  mechanism and none isolates it: TellOnce's checks add computation the text
  conditions lack and its checker model also scores violations, Decision
  Context's last step bundles compilation, conflict handling and triggering,
  and Aliabadi compares different rules in cells of two or three runs.
  [Mehtiyev et al.](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#a-stale-line-was-followed-when-the-task-led-through-it-and-never-when-it-did-not)
  qualify the contrast: a plain text line was followed in 78 of 80 runs when
  the task led through it, so text rules can be followed reliably when the
  task itself meets them.
  Selecting only relevant rules helped little in both TellOnce comparisons
  (54.0% against 55.0% in the diagnostic; 1.0 to 4.8 points in the ablation).
- **Rationale.** Decision Context reports that attaching a reason to each
  rule did not help and sometimes hurt compliance, without numbers. No
  source tests whether reasons matter to the people who keep the rules.
- **Human approval.** MemoSync found higher LLM-scored benchmark task scores
  with reviewed memory in two-hour sessions; its deployment participants asked
  for fewer confirmations,
  and Aliabadi's harness required approval for every rule change yet still
  grew rule text steadily. Approval is not the same as curation.
- **Staleness.** Mehtiyev et al. show stale lines cost behaviour, not
  success; Aliabadi shows drift recurring after each narrow check and a
  single LLM audit finding about half of it. Mehtiyev et al. note that a
  script can find missing paths; Aliabadi's audits found structural errors
  far more often than semantic ones (planted cron schedules 27 of 27, script
  descriptions 6 of 18). Neither tested how agents behave when an
  instruction's meaning, rather than a path, has gone stale.
- **Measurement.** Voria et al.'s model-written compliance checks passed by
  default when nothing applied and were wrong about three times in ten.
  Atlas inference: the same risk may apply to checks an agent or harness
  generates from rules.

## Interpretation and limits

Atlas inference, from six small or narrow studies: a rule's life has at
least four separable failure points (it is not followed, it is followed but
wrong, it is followed but no longer needed, it is never repaired), and
writing more rules addresses none of them. The evidence leans towards
delivering or checking rules where they apply, measuring behaviour rather
than only outcomes, and detecting structural staleness mechanically. It does
not show how to retire rules safely, whether checks generated from rules
are reliable enough to trust, or that any of these results transfer to team
repositories. What would change this answer: a coding study that tracks the
same rules over months across model upgrades, with matched-cost comparisons
of text, injection and checks, and a tested retirement step.

## Open questions

[Once a correction becomes a standing rule, how is it kept followed, current and retired?](../questions/questions.md#once-a-correction-becomes-a-standing-rule-how-is-it-kept-followed-current-and-retired)
and [When do repository context files improve accepted results per unit cost?](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: created from the first decision governance batch.
- 2026-12-15: linked the agent rules synthesis, which main added while this
  batch was open.
