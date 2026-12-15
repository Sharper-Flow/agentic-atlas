# Lessons

A lesson is one transferable insight, scoped to the conditions its evidence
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

Add each note under a heading named for its subject map heading.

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
