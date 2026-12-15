# Advance archive state and terminal proof

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Context

[Advance](../concepts/glossary.md#goost-advance-and-concord) needed archive state to support release completion and worktree cleanup. On July 31, 2026, [issue 348](https://github.com/Sharper-Flow/Advance/issues/348) reported conflicting views of one archive attempt. The reporter ran an Advance build from that day with a Temporal development server. Acceptance criteria beyond consistent terminal state and worktree cleanup are unknown.

## Choices and rationale

The archive operation returned a terminal result, while other commands exposed their own state views. The original design rationale and alternatives are unknown. A later change required both an archived projection and a matching archive bundle as terminal proof, rather than relying on one view alone.

## Example: archive success conflicted with show and list

### Situation

In [issue 348](https://github.com/Sharper-Flow/Advance/issues/348), archive returned shipped and release done. A subsequent show reported archived, open, and release pending; list reported draft. The reporter found three changes in the same state, the oldest 13.9 hours old, and the state persisted across a restart.

### Action

Workflow termination refused because the change was archived and pointed to purge; worktree deletion refused because the change was not terminal. On August 1, a second identical release-gate call succeeded through poisoned-history recovery after the first refused.

The [August 4 cleanup report](https://github.com/Sharper-Flow/Advance/issues/348#issuecomment-5180650883) corrected the initial claim that no non-destructive option existed. The default purge terminated all 49 still-running workflows for archived changes, kept their archive bundles and refused all 17 genuinely active changes. Neither tool recovered archived, open changes with no workflow. On August 6, a [change](https://github.com/Sharper-Flow/Advance/commit/05907bbc33d57e9e1eb22efdfdfaa7547ea021a3) required an archived projection and matching archive bundle for terminal proof.

### Observed consequence

The reported views did not agree, and the [operator](../concepts/glossary.md#operator) could not complete cleanup through the attempted termination. The reporter states that the delivered work itself was merged and its archive bundle was valid. The later proof requirement is a reported adjustment, not evidence that the original changes recovered.

## Outcome and cost

The original cleanup was blocked; whether those changes later reached a consistent terminal state is unknown. The August 4 comment reports 10 archived, open changes without workflows that neither repair tool could converge. Attempt counts, human effort and total cost are unknown. [Issue 354](https://github.com/Sharper-Flow/Advance/issues/354) reported a similar disagreement on August 1: a task update returned `success: true`, yet later reads returned old values. Its reporter calls it the same class as [issue 325](advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report); a follow-up found a partial write that later blocked archive. [Issue 349](https://github.com/Sharper-Flow/Advance/issues/349) reported that a repeated blocking report reused a strategy label, after which the change failed its own schema validation. Later comments there report that disk repairs were reverted when the projection was regenerated from workflow state.

## Uncertainty and follow-up

An August 3 comment on issue 348 reports a convergence fix accepted on July 29 but still unreleased. Whether the July 31 build included the [disk-first read change](advance-workflow-store.md#action) is not established. The [Concord postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interprets issue 348 as motivation for one SQLite authority with disposable derived views, and issues 349 and 354 as motivation for durable acknowledgement. This interpretation draws on the reports rather than independently reproducing them. It does not establish that any storage engine must be rejected, or that the adjustment solved every inconsistency. Revisit if the original changes' outcome or reproducible conditions become available. Cited public sources were read on December 15, 2026 UTC.

## Derived lessons

The conflicting archive views support [distinguishing authority from durable, observable effect](../lessons/one-writer-per-fact.md#observations-and-explanation); the original items' eventual convergence remains unknown. The archive result that did not settle whether cleanup could proceed is one case of [overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md#archive-success-did-not-settle-whether-cleanup-could-proceed); which view was correct remains unknown.
