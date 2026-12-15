# Retire duplicate controls by tracing what they protect

Topics: [Decision governance](../TOPICS.md#decision-governance), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Insight and context

When a harness makes operators choose between overlapping controls, identify the
distinct risk each control handles before retiring any of them. Low observed
usage can prompt investigation; it cannot prove that a rare protection is obsolete.

## Observations and explanation

An [Advance governance assessment](../experiences/advance-manual-cleanup.md#uncertainty-and-follow-up)
reports no judgment calls surfaced in 14 archives, including records with empty
or absent fields. Its [problem statement](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-05-07-retireinvestmentgovernancedead/problem-statement.md#L3-L31)
describes an advisory hard-stop overlapping retry and user-value pause, and
proposes retirement after checking surviving capabilities. Separately,
[Advance recovery](../experiences/advance-recovery-tools.md#example-operators-chose-among-overlapping-repair-tools)
reports operators choosing among ten overlapping repair tools. The replacement
reserved destructive or ambiguous actions for operators; deployment and reduced
operator effort were not established.

[Concord's host routing](../experiences/concord-coordination-scope.md#example-host-routing-replaces-named-providers)
shows a removal dropping a protection: [PR 348](https://github.com/Sharper-Flow/concord/pull/348)
addressed dispatch on single-model installations but lost silent substitution
detection, while readback retained reviewer/implementer distinctness. During a
separate [simplification period](../experiences/concord-coordination-scope.md#example-simplifying-coordination-without-removing-every-check),
[PR 2191](https://github.com/Sharper-Flow/concord/pull/2191) restored a required
Go dependency scan that had existed only in a disabled nightly; the record does
not show that a simplification caused that gap. Concord also replaced a
line-count cutoff with a
[scope test](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope),
retaining independent review.

## Applying the lesson

Map each control to the failure it detects, its owner, evidence of use and a
surviving check. Exercise each failure before removing its control: would a
silent model swap, missing scan or unsafe repair still surface? Prefer one clear
recovery path where capabilities overlap, but retain escalation for ambiguous
or destructive actions. A rarely used control may be essential for a rare,
high-impact event; keeping it has maintenance and cognitive costs.

### Test what the second check adds

Suppose a replacement reviewer is different from the implementer but is not
the reviewer requested. In a replay of the [routing example](../experiences/concord-coordination-scope.md#example-host-routing-replaces-named-providers),
a distinctness check can pass that case while a substitution check flags it.
The checks agree on routine assignments but protect different properties.

For a proposed retirement, compare both checks with the survivor alone on
matched, isolated cases. [Check the grader](check-the-grader.md#grade-the-outcome-and-each-requirement-separately)
against known violations and legitimate exceptions. Count failures only the
second check catches, compliant actions it blocks and failures both miss.
No unique catches in a sample that omits the rare failure tells little about
coverage.

Hold acceptance criteria fixed. Compare
[cost per accepted result](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts)
including failed attempts, rework, maintenance and human review. If none
qualify, report total cost and zero accepted results. This is a proposed
test for [independent checks](../questions/questions.md#how-are-results-independently-checked-and-escalated),
not a measured saving or a threshold for removing one.

## Evidence and confidence

These project-authored cases show local reports and changes, not independently
reproduced savings or universal redundancy. The 14 archives are not a complete
usage census. Revisit with observed incidents, surviving-check coverage and
operator effort after deployment.

## Related research and revision

The [claim rubric](../docs/evidence.md#claim-rubric) distinguishes absent
evidence from a negative result; new incident or coverage evidence could change
which controls are safe to retire.
