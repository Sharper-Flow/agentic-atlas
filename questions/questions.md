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

- Topic: [Verification](../TOPICS.md#verification), [Decision governance](../TOPICS.md#decision-governance).
- Status: open.
- Evidence: the [Advance synthesis](../syntheses/advance-delegation-and-verification.md)
  compares a narrow seeded-fault study, model-judge errors and an untested
  escalation proposal. A separate checker can share the builder's mistaken
  requirements or stale evidence.
  [Feedback and acceptance](../syntheses/feedback-and-acceptance.md)
  compares checks that helped repair with checks that missed defects.
  [Protected acceptance tests](../library/charcoal/15-test-strategy.md#separate-ownership-of-acceptance-from-implementation)
  are a proposal, not a tested assignment of decision rights.
- Evidence needed: matched checker evaluations with known faults, ambiguous
  requirements, false acceptances and rejections, version changes and unavailable
  owners; include source claims, actual escalation outcomes and independent
  adjudication, with their scope and limitations.
- Reopen if: new evidence or changed conditions materially challenge a
  scoped answer.

## When does delegation or reduced peak context reduce cost per accepted change?

- Topic: [Cost and models](../TOPICS.md#cost-and-models),
  [Context](../TOPICS.md#context), [Orchestration](../TOPICS.md#orchestration).
- Status: open.
- Evidence: the [Advance synthesis](../syntheses/advance-delegation-and-verification.md#sources-dependencies-and-competing-evidence)
  contrasts a model-free prompt-size probe with mixed orchestration and serving
  results. None measures the complete accepted-change cost for Advance.
  The [human supervision comparison](../syntheses/human-supervision.md#best-supported-answer)
  examines the human-time component separately.
- Evidence needed: matched single-loop, parallel-reader and parallel-writer
  comparisons with equal acceptance criteria, actual request sizes and serving
  costs, all attempts, integration, verification, rework and human effort.
- Reopen if: a different model, serving regime, task mix or acceptance standard
  challenges a scoped answer.
