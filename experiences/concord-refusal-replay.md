# Concord refusals that blocked recovery

Topics: [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

Before [Concord retired its worker launcher](https://github.com/Sharper-Flow/concord/pull/2168),
its [OpenCode](../concepts/glossary.md#opencode) adapter refused a Task call, which would start a [worker](../concepts/glossary.md#worker)
session, unless a dispatch window was open. In the
[October 2026 workflow change](https://github.com/Sharper-Flow/concord/pull/1967),
the project describes the window as recording the attempt, packet digest and
claimed worktree before any worker exists; without it, a native Task could
start a worker that no authorization covers. Evidence was checked on
2026-12-15 UTC.

## Choices and rationale

The [refusal](../concepts/glossary.md#refusal) kept unauthorized workers from starting. Its interaction with
subtasks the user queued directly in OpenCode was not handled until the repair
below; the original alternatives are unknown. A separate stale-registry
refusal also obstructed recovery, prompting a narrowly scoped repair.

## Example: Refusal left a replayable pending task

### Situation

[The October 2026 repair report](https://github.com/Sharper-Flow/concord/pull/1865)
states that after a refusal, OpenCode left the assistant's Task part marked
`running` and the user's subtask part pending, although the refused Task had
started no worker.
Each later prompt collected the pending subtask again, so the refusal repeated,
the session appeared to have a task running, and the session could not be used.

### Action

On refusal, the adapter marks matching unfinished Task parts after the last
finished assistant message as errors carrying the refusal text. It then
replaces each matching pending subtask part with a text part that keeps the
original subtask in metadata. It writes the errors first, so a partial failure
leaves the source in place for the next refusal to retry. It never edits a
retained in-flight worker or an ordinary model Task call, and it rethrows the
original refusal.

### Observed consequence

The report states that new unit tests, covering fresh and already-stuck
sessions, failed before the fix. A synthetic-provider probe against the
installed OpenCode 1.18.35 passed for both a fresh refusal and an already-stuck
session: follow-up prompts completed and no worker session was created. The
local full adapter suite hit its 300-second budget during a slow test; every
test that reported had passed, and the full suite was left to CI. The repair
leaves the old assistant message without a `finish` field, which no longer
causes a replay once nothing remains to collect.

## Example: A stale registry blocked its own recovery

### Situation

In September 2026, a [Concord issue](https://github.com/Sharper-Flow/concord/issues/1408)
reported that a registry rebuild left a work item pinned to an outdated
registry version. The check blocked both the work and the only way to update that
reference.

### Action

The [repair](https://github.com/Sharper-Flow/concord/pull/1411) introduced a
single recovery predicate for the same item's stale pin. It did not extend that
recovery to a peer, a missing registry or a stale successor.

### Observed consequence

The [closing report](https://github.com/Sharper-Flow/concord/issues/1408#issuecomment-5859809905)
says the fix shipped in v11.35.2. The list of next actions still omitted the
repair. Callers had to know to ask for it directly.

A [later retrospective](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/lessons/2026-10-01-a-recurring-defect-shape-needs-root-cause-analys.md#L3-L22)
describes about 17 reports from September 28 to October 1 in which unfinished
work could neither proceed nor recover. An [operator](../concepts/glossary.md#operator) asked
about a common cause; the authors identified hand-maintained admission rules in
four or more places and a skipped inconclusive check. They reported that about
12 of 23 commits touching five files since September 24 added or widened a
guard. The retrospective does not establish that the stale-registry issue was
among those dead ends, or that the subtask replay shared their cause.

## Outcome and cost

The project reports the replay probe passing in both conditions. The
stale-registry repair limits recovery to a specific case; this note does not
establish its operational outcome. CI results, operational acceptance, total
attempts, human effort and cost are unknown.

## Uncertainty and follow-up

The probe and tests are project evidence, not independent reproduction. A
synthetic provider on one OpenCode version does not establish behavior for
every provider, host version or session history. Revisit if OpenCode changes
how it replays pending subtasks or Concord changes refusal handling. The later
retrospective is an authors' account, not independent evidence of a shared
cause across the two examples.

## Derived lessons

The repair retained the refusal while clearing replayable pending parts, supporting [recovery that leaves the next ordinary operation usable](../lessons/recover-after-refusal.md#observations-and-explanation). The reported probe covers one host version and a synthetic provider.

The stale-registry repair admitted recovery without advertising it, supporting the same lesson's [discoverability check](../lessons/recover-after-refusal.md#applying-the-lesson). The retrospective's shared cause is the authors' account and is not shown to cover this issue.
