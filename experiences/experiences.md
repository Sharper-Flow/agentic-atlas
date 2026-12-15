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

### Context

- [Shorter instructions, disputed baseline and unknown behavioral effect](goost-instruction-budget.md)
- [Truncated report obscured work](advance-report-truncation.md)
- [Resume view missed working context](concord-resume-context.md)
- [Rubric missed a screenshot requirement](concord-instruction-pilot.md)

### Intent

- [Missing exit status could produce green](goost-contract-checks.md)
- [From Goost's contracts to structured work](goost-to-advance.md)

### Information organization

- [Tidy views required human cleanup](advance-manual-cleanup.md)

### Orchestration

- [Repetition guard and strict loop instructions](goost-loop-guard.md)
- [Softened continuation left ready tasks](advance-task-loop.md)
- [Compressed templates blocked research delegation](advance-research-templates.md)
- [Copied identity rejected worker results](concord-report-identity.md)
- [Coordination scope and cost](concord-coordination-scope.md)

### Verification

- [Test ID could not be resolved by report](advance-evidence-handoff.md)
- [Review digest did not identify a new evaluation](concord-review-baseline.md)

### State, concurrency and recovery

- [Workflow store and recovery](advance-workflow-store.md)
- [Archive success disagreed with show and list](advance-archive-state.md)
- [Operators faced overlapping repair tools](advance-recovery-tools.md)
- [Advance to Concord transition](advance-to-concord.md)
- [Parallel migration and state](concord-parallel-migration.md)
- [Refusals blocked recovery](concord-refusal-replay.md)
- [Checkpoint failed after commit](concord-durable-acknowledgement.md)
- [OpenCode host tuning across a major upgrade](opencode-host-tuning-across-a-major-upgrade.md)

### Cost and models

- [Registry cost and state](concord-registry-cost.md)
- [Delegation cutoff and coordination cost](concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope)
- [OpenCode host tuning across a major upgrade](opencode-host-tuning-across-a-major-upgrade.md)

### The landscape

- [OpenCode host tuning across a major upgrade](opencode-host-tuning-across-a-major-upgrade.md)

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
