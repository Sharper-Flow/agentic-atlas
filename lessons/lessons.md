# Lessons

A [lesson](../concepts/glossary.md#lesson) is one transferable insight, scoped to the conditions its evidence
supports. Create one when cases or research warrant an insight worth applying
beyond a single attempt; update it when evidence changes its scope or
confidence. A lone failure can support a scoped caution, not a general rejection
of an idea. Follow the [retrospective workflow](../docs/retrospectives.md).

Use a descriptive, stable filename in `lessons/`. Index each note here under
relevant topic headings and link it to the corresponding
[subject map](../TOPICS.md) headings. Cite specific headings in real example
notes with relative Markdown links. Include only public, cleared material and
public evidence locators; no private links or material. Use ordinary Markdown,
not the source-record metadata reserved for `library/`. Use
[patterns](../patterns/patterns.md) for positive proposals and
[anti-patterns](../anti-patterns/anti-patterns.md) for evidenced recurring
harmful mechanisms. A lesson is not an owner-approved decision.

## Index

### Context

- [Instructions lose executable steps](preserve-executable-instructions.md)
- [Resume restores status but not working context](restore-working-state.md)
- [Task recovery does not correct stale instructions](recovery-does-not-correct-instructions.md)
- [Judge prompt-cache savings by the meter that limits you](judge-prompt-cache-savings-by-the-binding-meter.md)
- [Write each handoff from the record, not from the last handoff](write-handoffs-from-the-record.md)
- [Controls accumulate unless removal is as easy to justify as addition](controls-accumulate.md)

### Intent

- [A replacement must address the actual boundary](replace-the-boundary.md)

### Decision governance

- [Check what a control protects before retiring it](retire-duplicate-controls.md)
- [Controls accumulate unless removal is as easy to justify as addition](controls-accumulate.md)
- [Task recovery does not correct stale instructions](recovery-does-not-correct-instructions.md)
- [Approval fails both with no checkpoint and with too many](keep-autonomy-between-checkpoints.md)

### Human supervision

- [Approval fails both with no checkpoint and with too many](keep-autonomy-between-checkpoints.md)

### Verification

- [A grader passes the wrong thing](check-the-grader.md)
- [Evidence loses its subject or producer](transport-evidence-identity.md)

### State, concurrency and recovery

- [One writer does not guarantee durable success](one-writer-per-fact.md)
- [A necessary refusal leaves work stuck](recover-after-refusal.md)
- [Write each handoff from the record, not from the last handoff](write-handoffs-from-the-record.md)

### Cost and models

- [Human cleanup hides the cost](count-operator-work.md)
- [Judge prompt-cache savings by the meter that limits you](judge-prompt-cache-savings-by-the-binding-meter.md)
- [Recheck harness tuning after a major upgrade](recheck-harness-tuning-after-a-major-upgrade.md)

### The landscape

- [Recheck harness tuning after a major upgrade](recheck-harness-tuning-after-a-major-upgrade.md)

### Verification

- [Old dependencies can miss changes in scope](advance-scope-changes.md#old-dependencies-can-miss-changes-in-scope)

### State, concurrency and recovery

- [Old dependencies can miss changes in scope](advance-scope-changes.md#old-dependencies-can-miss-changes-in-scope)

### Cost and models

- [Old dependencies can miss changes in scope](advance-scope-changes.md#old-dependencies-can-miss-changes-in-scope)

## Template

Copy into a new note; replace prompts with supported claims or mark unknown.

```markdown
# [Transferable insight]

Topics: [link to relevant subject map headings]

## Insight and context

State the insight, its applicable conditions and the original rationale for
the choices or assumptions involved.

## Observations and explanation

Link specific examples and counterexamples with public evidence locators and
conditions. Give comparable measures and baselines when known. Separate what
was observed from any proposed mechanism; do not infer that an idea is invalid
from one implementation or generalize beyond the evidence.

## Applying the lesson

Name warning signs, alternatives and their trade-offs. Embed cautions and
exceptions: when might the lesson not apply, or an alternative be worse?

## Evidence and confidence

Assess each material claim using the [claim rubric](../docs/evidence.md#claim-rubric):
source quality, independent reproduction, applicability and limitations.
Explain confidence without a combined score; mark unknowns.

## Related research and revision

Link relevant research claims and explain the relationship. What evidence or
change in conditions would change this lesson?
```
