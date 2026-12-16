# Advance workflow state and recovery

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../TOPICS.md#orchestration)

## Context

[Advance](../concepts/glossary.md#goost-advance-and-concord) migrated to Temporal workflows in [April 2026](https://github.com/Sharper-Flow/Advance/commit/bb2d90120e39dab07b66370d783ef93fd656fe6f). An April 20 [readiness decision](https://github.com/Sharper-Flow/Advance/blob/8ffb957881c6528a58fedece24a68bbbab1368ab/docs/temporal-readiness-decision.md#L3-L25) recorded an automated `AUTO_GO` verdict across ten checks. They included a parity harness of 6 scenarios, replay safety over 3 histories, latency ratios and a dry-run migration of 18 projects with none unmappable. The report provides a basis for the migration, not evidence that later operations would all succeed. Who reviewed the verdict, and any other acceptance criteria, are unknown.

## Choices and rationale

The migration used workflows for state and coordination. The reported checks made the cutover a reasonable candidate; the full alternatives and original rationale are unknown. A [Temporal-only cutover](https://github.com/Sharper-Flow/Advance/pull/9) removed the fallback on April 23.

## Example: recovery queried the workflow it needed to recover

### Situation

Before the fallback was removed, a [startup report](https://github.com/Sharper-Flow/Advance/issues/5) described worker-bundle compilation spam despite a reachable server. The [incident record](https://github.com/Sharper-Flow/Advance/commit/4cdbd6b0731a626e966a1c988e1de0981245b868) dates that incident to April 21. In July, [issue 192](https://github.com/Sharper-Flow/Advance/issues/192) reported that content and lifecycle did not roundtrip to a trusted target. [Issue 205](https://github.com/Sharper-Flow/Advance/issues/205) described an operator keeping the target session open while its worker became stale during an operation.

### Action

The changes moved reads away from workflow queries in stages. The [executive summary](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-07-28-finishDiskFirstActiveReads/executive-summary.md#L5-L37) of a change archived under a July 28 folder reports that routine reads came from disk projections without Temporal queries when a projection existed. State-changing commands still ran through the workflow and returned success only after a verified disk commit, a latency cost the authors accepted. On August 1, a [recovery change](https://github.com/Sharper-Flow/Advance/commit/7df37167b3fceb1bfd289c501a8f25e5948cc74f) described recovery hanging while querying the poisoned workflow it was trying to recover; the changed branch read disk first. On August 6, a [further change](https://github.com/Sharper-Flow/Advance/commit/05907bbc33d57e9e1eb22efdfdfaa7547ea021a3) removed the remaining Temporal read paths, and a [subsequent change](https://github.com/Sharper-Flow/Advance/commit/c231b2ebe50a205b8c7e98febe426f116ea7048d) returned the disk store directly.

### Observed consequence

The July 28 summary claims that the change removed reads' dependence on workflow health, citing 194 new architecture tests. The August 1 hang concerned a recovery path, which that summary still allowed to query workflows. The August 6 change reported 7,167 passing tests and five failures described as pre-existing. These reports do not establish that the specific failed sessions recovered or that the five failures were unrelated. The session-open workaround did not prevent the reported stale worker; the reports do not establish that Temporal caused every issue.

## Outcome and cost

The [closing report for issue 205](https://github.com/Sharper-Flow/Advance/issues/205#issuecomment-5224947021) says removing Temporal eliminated the worker-liveness check. It explicitly leaves a different question open: did changes reach the right project and read back correctly? Acceptance of the affected operations and total human effort and cost are unknown. The dry run and later incidents concern different conditions, so the later reports do not negate the earlier checks.

## Uncertainty and follow-up

The July 31 [archive-state report](advance-archive-state.md#example-archive-success-conflicted-with-show-and-list) followed the July 28 summary, but its build and read paths are not shown to match that change's scope, so it neither refutes nor confirms the summary. The [Concord postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interprets issues 192 and 205 in terms of explicit project identity and serviceability. That is a design interpretation of these reports, not independent reproduction or proof of causation. The available reports do not distinguish every implementation defect from a broader design limitation. Revisit if incident evidence or recovery results become available. Cited public sources were read on December 15, 2026 UTC.

## Derived lessons

The recovery path that queried the poisoned workflow supports [recovery independent of the failed component](../lessons/recover-after-refusal.md#observations-and-explanation). The disk-first read and verified-write change also informs [separating authority from observable effect](../lessons/one-writer-per-fact.md#observations-and-explanation), but its applicability to the archive incident is unestablished.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
places the removed Temporal store under the pressure away from machinery that
needed tending.
