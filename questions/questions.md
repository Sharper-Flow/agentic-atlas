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
- Evidence: the [comparison](../syntheses/human-supervision.md) covers coding
  experiments, observation and review records, and simulated robot models;
  none measures this cost at equal quality.
- Evidence needed: vary concurrency in the same harness; measure switching,
  intervention, review, rework and failures through independent acceptance and
  quality follow-up, including all human time.
- Reopen if: task, harness, model or quality standards materially change.

## Which parts of agent work most need human judgment, and how should they be presented to avoid over-reliance?

- Topic: [Human supervision](../TOPICS.md#human-supervision)
- Status: investigating.
- Evidence: the [judgment synthesis](../syntheses/human-judgment-with-agents.md)
  compares mixed collaboration results, incorrect persuasive output and
  interventions that did not eliminate over-reliance.
- Evidence needed: matched studies of expert and novice judgment, presentation,
  verification, independent outcomes and all human effort in agent work.
- Reopen if: models, tasks, expertise or presentation change, or new evidence
  challenges a scoped answer.

## How are results independently checked and escalated?

- Topic: [Verification](../TOPICS.md#verification)
- Status: open.
- Evidence: [Feedback and acceptance](../syntheses/feedback-and-acceptance.md)
  compares checks that helped repair with checks that missed defects.
  [Protected acceptance tests](../library/charcoal/15-test-strategy.md#separate-ownership-of-acceptance-from-implementation)
  are a proposal, not a tested assignment of decision rights.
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
