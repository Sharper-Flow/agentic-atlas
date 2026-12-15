# Advance archive state and terminal proof

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Context

Advance needed archive state to support release completion and worktree cleanup. On July 31, 2026, [issue 348](https://github.com/Sharper-Flow/Advance/issues/348) reported conflicting views of one archive attempt. The environment and acceptance criteria beyond the reported cleanup are unknown.

## Choices and rationale

The archive operation returned a terminal result, while other commands exposed their own state views. The original design rationale and alternatives are unknown. A later change required both an archived projection and a matching archive bundle as terminal proof, rather than relying on one view alone.

## Example: archive success conflicted with show and list

### Situation

In [issue 348](https://github.com/Sharper-Flow/Advance/issues/348), archive returned shipped and release done. A subsequent show reported archived, open, and release pending; list reported draft.

### Action

The reported attempt to terminate refused because the work was archived, leaving worktree cleanup blocked. The report does not establish an effective workaround. On August 6, a [change](https://github.com/Sharper-Flow/Advance/commit/05907bbc33d57e9e1eb22efdfdfaa7547ea021a3) required an archived projection and matching archive bundle for terminal proof.

### Observed consequence

The reported views did not agree, and the operator could not complete cleanup through the attempted termination. The later proof requirement is a reported adjustment, not evidence that the same session recovered.

## Outcome and cost

The reported cleanup was blocked; a later successful acceptance, attempt count, human effort and total cost are unknown. The related [issue 354](https://github.com/Sharper-Flow/Advance/issues/354) reported the inverse shape on August 1: a `success: true` response while checkpointed task reads still returned old values without warning. [Issue 349](https://github.com/Sharper-Flow/Advance/issues/349) reported a second blocking report reusing a strategy label, after which the writer produced an unreadable record; that alone does not establish failed persistence.

## Uncertainty and follow-up

The [Concord postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interprets issue 348 as motivation for one SQLite authority with disposable derived views, and issue 354 as motivation for durable acknowledgement. This interpretation draws on the reports rather than independently reproducing them. It does not establish that any storage engine must be rejected, or that the adjustment solved every inconsistency. Independent reproduction is unknown; revisit if the original session's outcome or reproducible conditions become available. Source summaries were supplied as checked on December 15, 2026 UTC; the original links were not independently fetched for this note.

## Derived lessons

None linked yet: this case needs comparison with other recorded experiences before a transferable lesson is selected.
