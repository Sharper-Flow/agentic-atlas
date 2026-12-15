# Advance worker report truncation

Topics: [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

An [August 10 issue](https://github.com/Sharper-Flow/Advance/issues/422)
reported [worker](../concepts/glossary.md#worker) returns in one [Advance](../concepts/glossary.md#goost-advance-and-concord) session that exceeded a 24,000-character
threshold. The model, environment and acceptance criteria are unknown.

## Choices and rationale

The reported parent-side handling retained the first and last 2,000 characters
of oversized worker returns. The original rationale for this handling is
unknown.

## Example: Three worker returns lost their middle

### Situation

The [issue](https://github.com/Sharper-Flow/Advance/issues/422) reported three
worker returns of 26,687, 43,089 and 26,033 characters in one session.

### Action

The parent reduced each return to its 2,000-character head and 2,000-character
tail.

### Observed consequence

The issue reports that this hid findings in the body while retaining the
opening and caveats. The report does not establish how often this happened in
other sessions or the effect on accepted work.

## Outcome and cost

The issue identifies information loss, not an accepted repair or measured
downstream outcome. Attempts, accepted results, human effort and total cost are
unknown.

## Uncertainty and follow-up

The related [compaction issue](https://github.com/Sharper-Flow/Advance/issues/424)
reports concern that compaction prioritizes the plan over [working state](../concepts/glossary.md#working-state). A
[pinned implementation](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/plugin/src/utils/compaction-context.ts#L131-L172)
combines a snapshot, a conditional stale-ledger hint and a specification
summary under a byte budget; the code alone does not show an impact on success.

A [historical Concord lessons document](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-predecessor-lessons.md#L16-L18)
identifies producer-bounded validated reports, explicit truncation failure,
working-state restoration and observable loss as design input. That response is
not independent corroboration or proof of implementation. The issue is a
project-authored account of one session; independent reproduction is unknown.
Revisit with observable end-to-end loss and accepted-result evidence.

## Derived lessons

The three truncated worker returns support [restoring working state, not just a bounded summary](../lessons/restore-working-state.md#observations-and-explanation): findings were hidden, but the effect on accepted work is unknown.
