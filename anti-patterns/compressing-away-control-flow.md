# Compressing away control flow

Topics: [Orchestration](../TOPICS.md#orchestration), [Context](../TOPICS.md#context)

## Temptation and mechanism

Long agent instructions invite editors to treat imperative detail as redundant
prose. If a shortened instruction names an objective but removes the loop,
branch or [handoff](../concepts/glossary.md#handoff) that makes the objective executable, the agent must infer the
missing control flow. That mechanism is an interpretation of the cases below,
not an independently established cause.

## Cases and evidence

[Advance](../concepts/glossary.md#goost-advance-and-concord)'s [task continuation](../experiences/advance-task-loop.md#example-softened-continuation-followed-by-explicit-loop-restoration)
was softened to “continue with next ready task”; the
[change report](https://github.com/Sharper-Flow/Advance/commit/3a5f473a3200e0c49dc8c93c1eeb33707c58d9bc)
describes agents stopping after one or two tasks and restores explicit repeat,
exit and branch instructions. Ready work could remain unfinished. The commit
attributes the loss to the February consolidation of two commands, which
diluted the old loop to that soft instruction. It does not show that the
consolidation set out to shorten the text.

In a distinct [research delegation case](../experiences/advance-research-templates.md#example-research-delegation-failed-after-template-compression),
templates were treated as verbose prose. The
[restoration report](https://github.com/Sharper-Flow/Advance/commit/21a8abde381ca8994c2d37fe0b75804c23c074a7)
says the command failed to spawn subagents and restores templates, full
context and failure handling. These are project-authored accounts, not
independent replications or measured post-restoration success rates.

[Goost's instruction reduction](../experiences/goost-instruction-budget.md#example-a-shorter-instruction-file-had-a-disputed-baseline-count)
removed duplicates and moved setup material documented elsewhere. No failure is
recorded for it, but no behavioral comparison is cited either, so it is neither
a counterexample nor a further case. [Advance's later instruction budgets](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)
are in the same position: they report byte, line and test counts, with no
recorded failure and no behavioural comparison.

## Warning signs and costs

Look for a general objective replacing explicit exits, retries or a payload
template, and for tests that pass without exercising those paths. The reported
harms differ: unfinished ready work versus no research delegation. Acceptance,
attempt counts and total costs are unknown in both cases.

## Alternatives and exceptions

Preserve the operative branch or move it to an exercised [harness](../concepts/glossary.md#harness) mechanism;
remove actual repetition where behavior remains accessible. Explicit control
flow consumes context and can become stale. See
[preserve executable instructions](../lessons/preserve-executable-instructions.md#applying-the-lesson)
for behavioral comparisons; controlled runs could disconfirm the proposed
mechanism or narrow its scope.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure away from loops that run away or stop early.
