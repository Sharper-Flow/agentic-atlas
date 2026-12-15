# Experiences

An experience records one case or attempt, not a general rule. Create a note
when a case has evidence worth revisiting; update the same note when its
outcome, evidence or interpretation changes. Follow the
[retrospective workflow](../docs/retrospectives.md) and
[evidence guide](../docs/evidence.md).

Use a descriptive, stable filename in `experiences/`. Link the note from this
index under relevant topic headings and link it to the corresponding
[subject map](../TOPICS.md) headings. Link to specific headings in real notes
when citing examples. Keep only public, cleared material and public evidence
locators; do not include private links or material. Use ordinary Markdown, not
the source-record metadata reserved for `library/`. Generalize in a
[lesson](../lessons/lessons.md) or, for a harmful mechanism seen across
distinct cases, an [anti-pattern](../anti-patterns/anti-patterns.md); link each
from the case's **Derived lessons** section. An experience is neither a
research finding nor an owner-approved decision.

## Index

Add each note under a heading named for its subject map heading.

### Context

- [A stale permission in the instruction mirror](advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror).
- [A code-map pilot designed, not run](advance-retrieval-organization-and-code-map.md#example-a-pilot-design-not-a-pilot-result).
- [Intent contract elicitation](advance-intent-contract-elicitation.md).
- [Agreements: context cost and elicitation](advance-agreements.md#example-context-cost-and-elicitation).
- [Architecture context budget](advance-architecture-design.md#context-budget-and-the-cost-of-correctness).
- [Hypotheses and disconfirmers](advance-hypotheses.md#hypotheses-and-disconfirmers).
- [Foundational questions](advance-questions.md#foundational-questions-crosswalk).

### Intent

- [Gap finding and its uncertainty](advance-intent-gap-finding.md).
- [Intent contract elicitation](advance-intent-contract-elicitation.md).
- [Brownfield start](advance-intent-brownfield-start.md).
- [Ownership and silence](advance-intent-ownership-and-silence.md).
- [Question flow and later qualification](advance-intent-question-flow.md#reports-and-later-qualification).
- [Foundational questions and changing design](advance-questions.md).
- [Foundation and stale instruction mirror](advance-foundation.md).
- [Architecture as a map, not a decision](advance-architecture-design.md#reading-the-architecture-as-a-map-not-a-decision).

### Decision governance

- [Governance design: authority and an inconsistent schema](advance-governance-design.md).
- [Agreements on bounded authority and promotion](advance-agreements.md#example-bounded-authority-and-promotion).
- [Ownership and silence](advance-intent-ownership-and-silence.md).
- [Decision rounds and status](advance-questions.md#decision-rounds-and-status).
- [Foundation and stale instruction mirror](advance-foundation.md).
- [Architecture contradictions and stale views](advance-architecture-design.md#contradictions-and-stale-views).

### Orchestration

- [Execution design: routes, integration and recovery](advance-execution-design.md).
- [Question flow](advance-intent-question-flow.md).
- [Hypotheses and disconfirmers](advance-hypotheses.md#hypotheses-and-disconfirmers).
- [Agreement and orchestration design](advance-agreements.md).
- [Decision rounds and status](advance-questions.md#decision-rounds-and-status).
- [Architecture enforcement and parallel integration](advance-architecture-design.md#enforcement-and-parallel-integration).

### Verification

- [Design walks expose composition conflicts](advance-checks-design-walks.md#example-combining-proposals-exposes-conflicts).
- [Fourteen walkthrough cases](advance-checks-walkthrough-cases.md).
- [Gap finding](advance-intent-gap-finding.md).
- [Execution design](advance-execution-design.md).
- [Governance joins remained proposals](advance-governance-design.md#example-joins-and-invalidation-remained-proposals).
- [Hypotheses and disconfirmers](advance-hypotheses.md#hypotheses-and-disconfirmers).
- [Agreements](advance-agreements.md).
- [Questions and design decisions](advance-questions.md).
- [Architecture joins exposed by composition](advance-architecture-design.md#joins-exposed-by-composition).

### Information organization

- [Code-map selection and unrun pilot](advance-retrieval-organization-and-code-map.md).
- [Foundation and stale instruction mirror](advance-foundation.md).
- [Hypotheses and disconfirmers](advance-hypotheses.md#hypotheses-and-disconfirmers).
- [Governance schema inconsistency](advance-governance-design.md#example-a-schema-developed-an-internal-inconsistency).
- [Architecture components and stores](advance-architecture-design.md#components-stores-and-boundaries).

### State, concurrency and recovery

- [Execution design: uncertain effects](advance-execution-design.md#recovery-and-effect-uncertainty).
- [Crash and resume walkthrough](advance-checks-walkthrough-cases.md#13-crash-and-resume-during-an-increment).
- [Design composition conflicts](advance-checks-design-walks.md).
- [Agreements](advance-agreements.md).
- [Questions and design decisions](advance-questions.md).
- [Architecture enforcement and parallel integration](advance-architecture-design.md#enforcement-and-parallel-integration).

### Cost and models

- [Restricting the omp tool set](advance-harness-baseline.md#example-restricting-the-omp-tool-set).
- [Budget exhaustion walkthrough](advance-checks-walkthrough-cases.md#8-search-investigation-exhausts-its-budget).
- [Architecture context budget and cost of correctness](advance-architecture-design.md#context-budget-and-the-cost-of-correctness).
- [Execution design](advance-execution-design.md).
- [Design walks](advance-checks-design-walks.md).

### Security and trust

- [A local gate changes the trust boundary](advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary).
- [Check integrity walkthrough](advance-checks-walkthrough-cases.md#6-rejected-rate-limiter-and-check-integrity).
- [Brownfield start](advance-intent-brownfield-start.md).
- [Hypotheses and disconfirmers](advance-hypotheses.md#hypotheses-and-disconfirmers).
- [Architecture contradictions and stale views](advance-architecture-design.md#contradictions-and-stale-views).

### Adoption

- [Brownfield start](advance-intent-brownfield-start.md).
- [Architecture as a map, not a decision](advance-architecture-design.md#reading-the-architecture-as-a-map-not-a-decision).

### The landscape

- [omp first-request baseline](advance-harness-baseline.md).

## Template

Copy into a new note; replace prompts with evidence or mark unknown. Add
separate example headings when a case has more than one useful episode.

```markdown
# [Case or attempt]

Topics: [link to relevant subject map headings]

## Context

Dates, version and environment; goals, constraints and acceptance criteria.
Who applied acceptance criteria? What was unknown at the time?

## Choices and rationale

What was chosen, what alternatives were considered, and why did the choices
make sense given the information then available?

## Example: [specific action and observed consequence in this case]

### Situation

### Action

### Observed consequence

Link public evidence and specific locators; identify the actor, conditions and
observed result. Use comparable measures and baselines when known. Separate
observation from inference.

## Outcome and cost

What succeeded or failed against acceptance? Record attempts, accepted results,
human effort and total cost, including failures, when known. If at least one
result was accepted, give cost per accepted result when known. If acceptance
was applied and nothing passed, say none was accepted and report total cost. If
nobody applied acceptance or the result is unknown, say so: do not count it as
zero accepted results or compute cost per accepted result. Mark missing facts
unknown.

## Uncertainty and follow-up

What remains uncertain, what would change the interpretation, and when should
the evidence be revisited?

## Derived lessons

Link to specific lessons and anti-patterns and explain how this case supports,
qualifies or contradicts them. If none exists yet, say why the case does not
yet warrant one.
```
