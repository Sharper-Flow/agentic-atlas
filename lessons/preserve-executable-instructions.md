# Preserve executable instructions

Topics: [Context](../TOPICS.md#context), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Insight and context

Shorter instructions can reduce context load, but length is not a behavioral
contract. Before compressing a workflow, identify the branches, [handoffs](../concepts/glossary.md#handoff) and
failure responses an agent must execute; compare behavior at those boundaries.

## Observations and explanation

[Goost's instruction reduction](../experiences/goost-instruction-budget.md#example-a-shorter-instruction-file-had-a-disputed-baseline-count)
removed repeated content and asserted that critical behaviors were preserved. Its
[snapshots](https://github.com/JRedeker/goost/commit/8bae653669533be3d5383bfc397bb45fc7c97e5b)
show a much shorter file, but no cited behavioral comparison; even the
reported baseline line count differs from the snapshot.

[Advance](../concepts/glossary.md#goost-advance-and-concord)'s [research templates](../experiences/advance-research-templates.md#example-research-delegation-failed-after-template-compression)
and [task loop](../experiences/advance-task-loop.md#example-softened-continuation-followed-by-explicit-loop-restoration)
report delegation failure and early stops after instructions changed.
The projects restored specific instructions, but did not establish controlled
post-restoration success. The [Concord pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
also cannot establish consolidation safety: its candidate combined changes and
its rubric omitted a screenshot requirement. See the
[pilot report](https://github.com/Sharper-Flow/concord/blob/47bdfc832a2cb50231efc27e628fb0294e991a87/.concord/docs/research/instruction-pilot-result.md#L55-L92).

Later reductions show the same risk. When Concord cut helper standing context,
its author reported that review restored five weakened obligations
([helper load](../experiences/concord-standing-load.md#example-helper-loads-shrink-and-profile-growth-is-bounded)).
Advance's compression and its later removal of a line guard reported byte,
line and test counts, not behavioural equivalence
([instruction budget](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)).
Neither case measured task outcomes after the cut.

## Applying the lesson

Run comparable tasks before and after compression: require a research handoff
with full context and a failed spawn, and a task queue with several ready items
and a legitimate exit. Check the resulting actions, not just the presence of
words. Explicit steps cost context; genuine duplicates can still be removed.
See [compressing away control flow](../anti-patterns/compressing-away-control-flow.md#temptation-and-mechanism).

## Evidence and confidence

The snapshots and project-authored reports support these scoped observations,
not a general failure rate. Independent reproduction and accepted-result costs
are unknown; model and harness changes limit transfer.

## Related research and revision

This qualifies the [working hypothesis](../README.md#working-hypotheses) that
environment-enforced rules hold more reliably than prompt-only rules; these
cases are not a controlled comparison of the two. Comparable runs with
measured context and accepted outcomes could change the lesson.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure away from the standing cost of instructions.
