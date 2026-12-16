# Removals carried their own criteria

Topics: [Decision governance](../TOPICS.md#decision-governance), [Orchestration](../TOPICS.md#orchestration)

## Context

During 2026 an OpenCode host accumulated and removed controls around agent
work. A desire to avoid repeatedly restoring failed approaches is an inference
from the removal records, not a stated original goal. Host observations come
from the owner's private host records (cleared for summary; no public locator).
These first-hand, project-authored reports have unknown independent reproduction.

## Choices and rationale

The host records describe rollback entries with successor criteria or a
do-not-revive entry. Such records can preserve why an approach was removed
without assuming that every replacement has been effective.

## Example: Removal named what could replace the status plugin

### Situation

On July 7 a Zellij tab-status plugin's per-event subprocesses froze tab
creation, according to the host records.

### Action

The plugin was removed with successor criteria recorded at removal. An
in-process design met those criteria about three months later.

### Observed consequence

The host records report a criterion-based successor, but do not provide
comparable measurements of reliability, operator effort or total cost.
The related [status experience](agent-status-visibility.md#example-a-host-status-plugin-froze-tab-creation)
describes the wider status context.

## Example: Other removals recorded different boundaries

### Situation

The host instructions maintained a global do-not-revive list of approaches
that had been tried and rolled back.

### Action

On June 5 a generic terminal UI exit-cleanup plugin was replaced by
wrapper-level cleanup. An architecture instruction was added May 20 and
removed May 23. On August 21 two output-tone mechanisms were replaced by
one voice contract. A command-line CI-wait wrapper dated June 19 became a
delegated subagent on September 10.

### Observed consequence

These entries record removals and replacements, not proof that the surviving
mechanisms cover every prior risk. The supplied facts do not establish why
the architecture instruction was removed or measure replacement outcomes.

## Outcome and cost

The records show criteria or do-not-revive entries as a host practice.
Acceptance criteria for the practice, who applied them, attempt and acceptance
counts, human effort and total cost are unknown.

## Uncertainty and follow-up

It is an inference, not an established historical chain, that this practice
was an ancestor of [Concord's requirement to cite the clause retiring a
test's behavior](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/instructions/change.md#L32-L35).
The Concord instruction governs test deletion specifically; the host practice
described here is broader. Direct evidence of influence is unknown.

## Derived lessons

The successor criteria qualify [retiring controls by tracing what they protect](../lessons/retire-duplicate-controls.md#observations-and-explanation):
criteria document a replacement boundary, but these reports do not establish
that every affected protection was tested.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
places these records under the pressure away from machinery that needed tending.
It [notes](../syntheses/what-the-harness-evolution-selected-for.md#what-the-owner-was-finding-out)
that they share a shape with Concord's rule that a test deletion cite its
retiring clause, without establishing causation.
