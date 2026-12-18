# Anti-patterns

An [anti-pattern](../concepts/glossary.md#anti-pattern) describes a recurring, tempting mechanism and the harms it
causes in stated conditions. Create one when evidence links the mechanism and
harms across distinct cases; update it when new evidence changes its boundaries.
A lone failure is a scoped caution, not evidence of recurrence or proof that an
idea is invalid. Put such cautions in the relevant
[lesson](../lessons/lessons.md), not a separate caution directory. Follow the
[retrospective workflow](../docs/retrospectives.md).

Use a descriptive, stable filename in `anti-patterns/`. Index each note here
under relevant topic headings and link it to the corresponding
[subject map](../TOPICS.md) headings. Cite specific headings in real cases with
relative Markdown links. Include only public, cleared material and public
evidence locators; no private links or material. Use ordinary Markdown, not the
source-record metadata reserved for `library/`. Use
[patterns](../patterns/patterns.md) for positive proposals. An anti-pattern is
not an owner-approved decision.

## Index

### Decision governance

- [Adding controls without a removal route](adding-controls-without-a-removal-route.md)
- [Proving the document instead of the behaviour](proving-the-document-instead-of-the-behaviour.md)

### Context

- [Adding controls without a removal route](adding-controls-without-a-removal-route.md)

### Orchestration

- [Compressing away control flow](compressing-away-control-flow.md)

### Verification

- [Letting a guard block its own recovery](letting-a-guard-block-its-own-recovery.md)
- [Fitting the tests instead of the requirement](fitting-the-tests-instead-of-the-requirement.md)
- [Treating a check label as sufficient proof](treating-a-check-label-as-sufficient-proof.md)
- [Overclaiming an acknowledgement](overclaiming-an-acknowledgement.md)
- [Proving the document instead of the behaviour](proving-the-document-instead-of-the-behaviour.md)

### Security and trust

- [Fitting the tests instead of the requirement](fitting-the-tests-instead-of-the-requirement.md)

### State, concurrency and recovery

- [Letting a guard block its own recovery](letting-a-guard-block-its-own-recovery.md)
- [Overclaiming an acknowledgement](overclaiming-an-acknowledgement.md)

## Template

Copy into a new note; replace prompts with evidence or mark unknown.

```markdown
# [Recurring harmful mechanism]

Topics: [link to relevant subject map headings]

## Temptation and mechanism

Describe the context, why the approach is attractive, and how the mechanism
is thought to produce harm. Distinguish observation from proposed cause.

## Cases and evidence

Link specific example headings in distinct cases and public evidence locators.
Explain the mechanism and harm in each case; do not count reports of the same
case as independent cases. State each case's conditions, comparable measures
and limits where known. Include counterexamples and evidence gaps. Assess material
claims with the [claim rubric](../docs/evidence.md#claim-rubric).

## Warning signs and costs

What signals the mechanism? Describe observed harms and costs, including
failed attempts and cost per accepted result when known. Where acceptance was
not applied or is unknown, say so rather than counting zero accepted results.

## Alternatives and exceptions

What alternatives address the mechanism, with what trade-offs? When might the
approach be appropriate, or the evidence not apply? What would change this
assessment?
```
