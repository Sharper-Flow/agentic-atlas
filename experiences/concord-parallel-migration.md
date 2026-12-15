# Concord parallel migration

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Adoption](../TOPICS.md#adoption)

## Context

In September 2026, [issue 667](https://github.com/Sharper-Flow/concord/issues/667) requested migration from [Advance](../concepts/glossary.md#goost-advance-and-concord) while Advance remained writable. That request conflicted with the freeze runbook. The target Project was registered but still outside the trusted client policy. The issue's acceptance boundary included a preflight inventory, idempotent replay, visible conflict [refusal](../concepts/glossary.md#refusal) and a separate cutover decision; whether a deployment met it is unknown.

## Choices and rationale

Parallel migration addressed the need to import work without first freezing the predecessor. [Pull request 700](https://github.com/Sharper-Flow/concord/pull/700) inventoried five Advance surfaces, but only active work imported through that route; other surfaces were refused or left to their own migration routes. Cutover remained separate from import.

## Example: replay and ownership conflict

### Situation

Advance could remain writable while an imported item could also change in Concord. Replaying an import therefore needed to distinguish an unchanged repeat from a conflicting update.

### Action

The import in [pull request 700](https://github.com/Sharper-Flow/concord/pull/700) made an unchanged repeat a no-op and refused before writing when a Concord-side modification conflicted with an imported item still owned by Advance.

### Observed consequence

[Pull request 1741](https://github.com/Sharper-Flow/concord/pull/1741) tested wider replay: only new effects were applied and the predecessor tree was preserved. These are test results, not evidence of an actual deployment or a count of migrated items.

## Outcome and cost

On October 31, [pull request 2195](https://github.com/Sharper-Flow/concord/pull/2195) retired the importer, citing no current demand and maintenance cost. Imported work remained readable without a rewrite. On November 3, [pull request 2279](https://github.com/Sharper-Flow/concord/pull/2279) removed the alpha predecessor-parity obligation; removal did not prove parity. Migration success, total effort and accepted-result cost are unknown.

## Uncertainty and follow-up

The linked engineering reports and tests support the described implementation and rationale, not production adoption or successful cutover. Independent reproduction is unknown. Revisit if deployment evidence or a new migration demand becomes available.

## Derived lessons

Unchanged replay and conflict refusal illustrate [explicit ownership and reconciliation](../lessons/one-writer-per-fact.md#applying-the-lesson) during [boundary replacement](../lessons/replace-the-boundary.md#observations-and-explanation). The tests do not establish deployment or successful cutover.
