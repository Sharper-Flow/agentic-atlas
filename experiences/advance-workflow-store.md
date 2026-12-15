# Advance workflow state and recovery

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../TOPICS.md#orchestration)

## Context

Advance migrated to Temporal workflows in [April 2026](https://github.com/Sharper-Flow/Advance/commit/bb2d90120e39dab07b66370d783ef93fd656fe6f). A [cutover report](https://github.com/Sharper-Flow/Advance/commit/8ffb957881c6528a58fedece24a68bbbab1368ab) recorded `AUTO_GO` across ten categories, including parity and latency checks and a dry run of 18 active state directories with none unmappable. The report provides a basis for the migration, not evidence that later operations would all succeed. Acceptance criteria and who applied them beyond that report are unknown.

## Choices and rationale

The migration used workflows for state and coordination. The reported checks made the cutover a reasonable candidate; the full alternatives and original rationale are unknown. A [Temporal-only cutover](https://github.com/Sharper-Flow/Advance/pull/9) removed the fallback on April 23.

## Example: recovery queried the workflow it needed to recover

### Situation

Before the fallback was removed, a [startup report](https://github.com/Sharper-Flow/Advance/issues/5) described worker-bundle compilation spam despite a reachable server. The [incident record](https://github.com/Sharper-Flow/Advance/commit/4cdbd6b0731a626e966a1c988e1de0981245b868) dates that incident to April 21. In July, [issue 192](https://github.com/Sharper-Flow/Advance/issues/192) reported that content and lifecycle did not roundtrip to a trusted target. [Issue 205](https://github.com/Sharper-Flow/Advance/issues/205) described an operator keeping the target session open while its worker became stale during an operation.

### Action

On August 1, a [recovery change](https://github.com/Sharper-Flow/Advance/commit/7df37167b3fceb1bfd289c501a8f25e5948cc74f) described recovery hanging while querying the poisoned workflow it was trying to recover; the changed branch read disk first. On August 6, a [further change](https://github.com/Sharper-Flow/Advance/commit/05907bbc33d57e9e1eb22efdfdfaa7547ea021a3) moved reads to disk, and a [subsequent change](https://github.com/Sharper-Flow/Advance/commit/c231b2ebe50a205b8c7e98febe426f116ea7048d) returned the disk store directly.

### Observed consequence

The August 6 change reported 7,167 passing tests and five failures described as pre-existing. That report does not establish that the specific failed sessions recovered or that the five failures were unrelated. The session-open workaround did not prevent the reported stale worker; the reports do not establish that Temporal caused every issue.

## Outcome and cost

The reported read path changed, but acceptance of the affected operations and total human effort and cost are unknown. The dry run and later incidents concern different conditions, so the later reports do not negate the earlier reported checks.

## Uncertainty and follow-up

The [Concord postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interprets issues 192 and 205 in terms of explicit project identity and serviceability. That is a design interpretation of these reports, not independent reproduction or proof of causation. The available reports do not distinguish every implementation defect from a broader design limitation. Independent reproduction is unknown; revisit if incident evidence or recovery results become available. Source summaries were supplied as checked on December 15, 2026 UTC; the original links were not independently fetched for this note.

## Derived lessons

None linked yet: the case needs comparison with other recorded experiences before a transferable lesson is selected.
