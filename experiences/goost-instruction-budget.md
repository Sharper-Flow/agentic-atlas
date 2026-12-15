# Goost instruction reduction

Topics: [Context](../TOPICS.md#context), [Information organization](../TOPICS.md#information-organization)

## Context

In January 2026, [Goost](../concepts/glossary.md#goost-advance-and-concord) shortened `goost_instructions.md`, the instruction file
its agents loaded, and its successor proposal, Advance, adopted terse
instructions as a design rule. Commit dates are UTC. The agent environment,
acceptance criteria and who applied them are unknown. Evidence was checked on
2026-12-15 UTC.

## Choices and rationale

The [January 21 change](https://github.com/JRedeker/goost/commit/8bae653669533be3d5383bfc397bb45fc7c97e5b)
removed redundant examples and duplicate content, compressed explanations into
bullet points, moved shell setup out because `INSTALL.md` already covered it,
and removed a command table because slash commands were discoverable. Its
message reports a reduction from 886 to 244 lines and asserts that critical
behaviors were preserved, listing status indicators, contract templates, the
test-first protocol, sub-agent propagation, loop detection, compaction recovery
and drift prevention. The next day, the
[Advance README](https://github.com/JRedeker/goost/blob/e174e0800159ca8ddbd3a8d6f66f9ab30bd68ad7/advance/README.md#L126-L132)
recorded the same 886-to-244 figure as a Goost lesson and concluded that
Advance instructions should be terse.

## Example: A shorter instruction file had a disputed baseline count

### Situation

Before the change, the instruction file contained setup material, repeated
examples and a command table. The
[change](https://github.com/JRedeker/goost/commit/8bae653669533be3d5383bfc397bb45fc7c97e5b)
presents shortening as the fix.

### Action

The change rewrote the file. The public
[parent snapshot](https://github.com/JRedeker/goost/blob/d378c865309d770a7a231d0dfb6f3efe5aec4d9f/goost_instructions.md)
and [changed snapshot](https://github.com/JRedeker/goost/blob/8bae653669533be3d5383bfc397bb45fc7c97e5b/goost_instructions.md)
preserve both versions.

### Observed consequence

The parent snapshot contains 868 newline characters and the changed snapshot
244. GitHub reports 125 added and 749 removed lines for the file, and
868 − 749 + 125 = 244, so the diff agrees with 868, not the 886 stated in the
commit and the Advance README. The cause of the discrepancy is unknown. The
reduction is about 72% under either [baseline](../concepts/glossary.md#baseline). Line counts do not measure
tokens, and no cited test or run checks the assertion that behaviors were
preserved.

## Outcome and cost

The evidence establishes a file about one quarter of its former length. It
does not establish improved agent behavior or equivalent coverage. Acceptance,
attempts, human effort and cost are unknown.

## Uncertainty and follow-up

The snapshots and diff are primary artifacts; the published baseline count is
inconsistent with them. Independent evidence of behavioral outcomes is unknown.
Assess behavior if comparable runs before and after the change become
available; later revisions of the file may differ.

## Derived lessons

The reduction illustrates why [instruction length alone cannot establish preserved behavior](../lessons/preserve-executable-instructions.md#observations-and-explanation). It also qualifies [compressed-away control flow](../anti-patterns/compressing-away-control-flow.md#cases-and-evidence): the record identifies no corresponding failure, but gives no behavioral equivalence test.
