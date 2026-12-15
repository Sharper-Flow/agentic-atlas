# Advance test evidence handoff

Topics: [Verification](../TOPICS.md#verification), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

Advance needed a test result to be consumable by a report before acceptance and release. On July 25, 2026, [issue 325](https://github.com/Sharper-Flow/Advance/issues/325) reported a break between the producer of a test record and the report consumer. The exact environment and acceptance criteria are unknown.

## Choices and rationale

The producer returned a recorded identifier intended to let the report consumer resolve the test evidence. The original design rationale and alternatives are unknown. A workaround was proposed after the final report; the supplied account does not establish its mechanism.

## Example: a recorded test ID could not be resolved by the report

### Situation

In [issue 325](https://github.com/Sharper-Flow/Advance/issues/325), the test producer returned a recorded ID, but the report consumer could not resolve that ID. Acceptance and release were blocked.

### Action

The issue's disposition proposed a workaround after the final report. A [later comment](https://github.com/Sharper-Flow/Advance/issues/325#issuecomment-5152514811) reported that the problem still reproduced on July 31 and August 1 even with the workaround.

### Observed consequence

The returned ID did not suffice for the reported handoff, and the reported workaround did not prevent recurrence in those attempts. The report does not establish whether all test records or all consumers were affected.

## Outcome and cost

The reported acceptance and release were blocked. Later acceptance, total attempts, human effort and cost are unknown. Repeated reports by the same project are not independent reproduction.

## Uncertainty and follow-up

The [Concord postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interprets issue 325 as a need for proof tied to an immutable subject and producer. That is a design interpretation of the same report, not independent evidence or proof of a general fix. Independent reproduction is unknown; revisit if a resolved handoff or reproducible test conditions are documented. Source summaries were supplied as checked on December 15, 2026 UTC; the original links were not independently fetched for this note.

## Derived lessons

None linked yet: comparison with other recorded experiences is needed before selecting a transferable lesson.
