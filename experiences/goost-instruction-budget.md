# Goost instruction reduction

Topics: [Context](../TOPICS.md#context), [Information organization](../TOPICS.md#information-organization)

## Context

In January 2026, Goost shortened its instruction file and encouraged terse Advance instructions. Evidence was checked on 2026-12-15 UTC. The agent environment, acceptance criteria and who applied them are unknown.

## Choices and rationale

The [January 20 change](https://github.com/JRedeker/goost/commit/8bae653669533be3d5383bfc397bb45fc7c97e5b) removed setup material, duplication and a discoverable command table. The change and the later [Advance README](https://github.com/JRedeker/goost/blob/e174e0800159ca8ddbd3a8d6f66f9ab30bd68ad7/advance/README.md#L124-L133) report a reduction from 886 to 244 lines and encourage terse instructions.

## Example: A shorter instruction file had a disputed baseline count

### Situation

Goost maintained an instruction file with setup, repeated material and a command table. The [change](https://github.com/JRedeker/goost/commit/8bae653669533be3d5383bfc397bb45fc7c97e5b) presents shortening as the chosen approach.

### Action

The change removed those sections. The public [parent snapshot](https://github.com/JRedeker/goost/blob/d378c865309d770a7a231d0dfb6f3efe5aec4d9f/goost_instructions.md) and [changed snapshot](https://github.com/JRedeker/goost/blob/8bae653669533be3d5383bfc397bb45fc7c97e5b/goost_instructions.md) preserve the compared files.

### Observed consequence

A supplied check of newline characters using `git show <revision>:goost_instructions.md | wc -l` found 868 before and 244 after, while the change reports 886 to 244. The diff reports 125 added and 749 removed lines. The before-count discrepancy remains unexplained; these counts do not measure tokens or behavioral equivalence.

## Outcome and cost

The cited evidence establishes a smaller file, not improved agent behavior or equivalent coverage. Acceptance, attempts, human effort and cost are unknown.

## Uncertainty and follow-up

The snapshots and diff are primary artifacts; the reported and supplied counts disagree on the baseline. Independent reproduction of behavioral outcomes is unknown. Recheck the baseline counting method and assess behavior if comparable runs become available; later revisions may differ.

## Derived lessons

No lesson is linked yet. Compare this reduction with cases that measure instruction coverage, token use and accepted outcomes.
