# Research questions

This register tracks questions, not findings or decisions. Link each question
to [subject map](../TOPICS.md) headings and relevant source claims or
[syntheses](../syntheses/syntheses.md) as evidence arrives.

Use **open** when unresolved, **investigating** when work is underway, and
**resolved** only with a linked, scoped answer and its evidence. Record what
evidence would resolve the question, and what new evidence or change in scope
would reopen it. Keep the earlier answer and evidence when reopening; a
resolved research question is not an approved decision.

## Question template

Copy this form into the register; replace prompts with supported details.

```markdown
## [Scoped research question?]

- Topic: [Subject map heading](../TOPICS.md#heading-anchor), one per relevant heading.
- Status: open, investigating or resolved.
- Evidence: link specific claim headings or syntheses, with their locators,
  conditions and limitations; distinguish an unresolved question from a
  negative result.
- Evidence needed: what would resolve the question?
- Scoped answer: when resolved, link its evidence and state remaining uncertainty.
- Reopen if: what evidence or scope change would challenge the answer?
- Earlier answers: retain prior answers and evidence when reopening.
```

## When does another concurrent coding agent stop saving human time per independently accepted change at equal quality?

- Topic: [Human supervision](../TOPICS.md#human-supervision)
- Status: open.
- Evidence: the [comparison](../syntheses/human-supervision.md) covers a
  bundled-tool experiment and a self-report survey, neither measuring this cost.
- Evidence needed: vary concurrency in the same harness; measure switching,
  intervention, review, rework and failures through independent acceptance and
  quality follow-up, including all human time.
- Reopen if: task, harness, model or quality standards materially change.

## How are results independently checked and escalated?

- Topic: [Verification](../TOPICS.md#verification)
- Status: open.
- Evidence: In Goost, [static code inspection](../experiences/goost-contract-checks.md#example-missing-exit-status-can-yield-a-green-inferred-result)
  found that missing exit status and empty output could yield green; runtime
  frequency is unknown. In Concord, a [review baseline](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation)
  paired historical runs with a different digest; the correction was not a new
  evaluation. The [instruction pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
  omitted a screenshot requirement from its rubric; the small, combined
  comparison establishes neither regression nor safety. [Feedback and acceptance](../syntheses/feedback-and-acceptance.md)
  compares checks that helped repair with checks that missed defects.
  [Protected acceptance tests](../library/charcoal/15-test-strategy.md#separate-ownership-of-acceptance-from-implementation)
  are a proposal, not a tested assignment of decision rights. The
  [review placement synthesis](../syntheses/review-placement.md) covers who
  reviews and where, for the narrower
  [review placement question](#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent).
- Evidence needed: source claims and practical evaluations of independent
  checking and escalation, including their scope and limitations.
- Reopen if: new evidence or changed conditions materially challenge a
  scoped answer.

## When do repository context files improve accepted results per unit cost?

- Topic: [Context](../TOPICS.md#context),
  [Information organization](../TOPICS.md#information-organization)
- Status: investigating.
- Evidence: [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md).
  With documentation in place on Python benchmarks, files did not
  significantly improve success and raised inference USD per instance
  ([Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison));
  with other documentation removed, generated files improved average success
  ([appendix B](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed)).
  Meta reports fewer tool calls and tokens per task on six tasks, with no
  success counts
  ([Ganeriwal et al.](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)).
- Evidence needed: matched tasks comparing no file, always-loaded and opt-in
  files while varying how much other documentation is available; count all
  attempts and their cost, and state what qualifies as an accepted result
  (passing tests, human review or merge).
- Reopen if: a new model, loading policy or level of existing documentation
  changes the success and cost trade-off.

## Where should review sit in an agentic development workflow, and what makes it independent?

- Topic: [Verification](../TOPICS.md#verification),
  [Orchestration](../TOPICS.md#orchestration)
- Status: open.
- Scope: compares review inside the development loop, after each step and
  before integration, with a separate review of the pull request. Covers
  human-authored and agent-authored changes, and reviews by humans, the same
  model or a different agent. Narrows
  [How are results independently checked and escalated?](#how-are-results-independently-checked-and-escalated)
- Evidence: the [review placement synthesis](../syntheses/review-placement.md)
  links 19 source records from a
  [2026-12-14 search batch](../inbox/review-placement.md). No curated source
  compares placements directly. That is missing evidence, not a negative
  result. Model evidence favours reviewers with external feedback, such as
  executed tests, over a model judging its own output, though one code-review
  preprint found that same-model review raised one model's pass rate. Two
  common arguments for small, early human reviews, a fixed line limit and
  100-fold late-fix cost, rest on contested evidence.
- Evidence needed: a matched comparison of the same reviewer inside the loop
  and at the pull request, measuring missed defects and total cost. Studies on
  real repository changes that vary the reviewer's model, context and tool
  access.
- Reopen if: new evidence or changed conditions materially challenge a
  scoped answer.

## When should an agent clear its context, and what must carry over?

- Topic: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)
- Status: investigating.
- Evidence: [synthesis](../syntheses/do-context-resets-help-long-running-agents.md).
  [Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-ahc014-state-forgetting-gained-more-than-continuing-at-lower-spend)
  compare forgetting with continuing from the same AHC014 plateau at equal
  proposal count but unequal cost; [Cai et al.](../library/cai-2026-fork-and-flush.md#fork-and-flush-ablations-both-improve-the-normalized-average)
  report a higher normalized mean for flush only than single runs over 11 tasks.
  [Cai's timing tests](../library/cai-2026-fork-and-flush.md#fixed-schedules-and-plateau-triggers-have-mixed-evidence)
  do not establish a general schedule. Neither study covers human-accepted
  engineering work. [Charcoal's secondary account](../library/charcoal/16-session-compaction.md#summaries-lost-process-constraints-more-often-than-feature-requirements)
  reports summaries omitting user process constraints and scope exclusions;
  omission is not observed violation.
- Evidence needed: equal-budget comparisons on software engineering tasks
  that vary reset timing and what is carried over (workspace, notes, best
  result, user constraints and exclusions), count all attempts and their cost,
  and define acceptance (passing tests, review or merge).
- Reopen if: a new model or harness changes whether resets help, or an
  adaptive trigger beats a fixed schedule.
