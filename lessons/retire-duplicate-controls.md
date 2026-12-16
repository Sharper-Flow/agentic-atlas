# Retire duplicate controls by tracing what they protect

Topics: [Decision governance](../TOPICS.md#decision-governance), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Insight and context

When a [harness](../concepts/glossary.md#harness) makes [operators](../concepts/glossary.md#operator) choose between overlapping controls, identify the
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
not show that a simplification caused that gap. [Concord](../concepts/glossary.md#goost-advance-and-concord) also replaced a
line-count cutoff with a
[scope test](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope),
retaining independent review.

Advance [reverted a runtime hint](../experiences/advance-mechanism-culls.md#example-a-duplicate-runtime-hint-was-reverted)
that its author said duplicated guidance agent files already carried. When it
later [deleted documentation-content tests](../experiences/advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled),
the retained behavioural tests did not establish equivalent coverage of
instructions or requirements.

Some removals recorded what they found. The owner's private host records
describe removing a status plugin with successor criteria written at removal;
an in-process design met those criteria about three months later
([removal criteria](../experiences/host-removal-records.md#example-removal-named-what-could-replace-the-status-plugin),
[status context](../experiences/agent-status-visibility.md#example-a-host-status-plugin-froze-tab-creation)).
The same host kept a do-not-revive list of rolled-back approaches
([other removals](../experiences/host-removal-records.md#example-other-removals-recorded-different-boundaries)).
Concord's retirements carry stated reasons in decisions such as CD-0249
([subtraction wave](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire)),
and its change rules require a test deletion to cite the clause that retires
the behaviour ([removal records](../experiences/host-removal-records.md#uncertainty-and-follow-up)).
No record shows that these reasons prevented a revival or a lost protection.

## Applying the lesson

Map each control to the failure it detects, its owner, evidence of use and a
surviving check. Exercise each failure before removing its control: would a
silent model swap, missing scan or unsafe repair still surface? Prefer one clear
recovery path where capabilities overlap, but retain escalation for ambiguous
or destructive actions. A rarely used control may be essential for a rare,
high-impact event; keeping it has maintenance and cognitive costs.
At removal, record the failure or upkeep that justified it, what now covers
the risk, and what a successor would need to show; the record keeps the
reasoning available when someone proposes the control again.

### Test what the second check adds

Suppose a host silently runs the reviewer on a model other than the one
requested, and that model still differs from the implementer's. In a replay of
the [routing example](../experiences/concord-coordination-scope.md#example-host-routing-replaces-named-providers),
the check that the two models differ passes. Comparing the requested model
with the one that ran would catch the substitution. [Concord's PR 348](https://github.com/Sharper-Flow/concord/pull/348)
explains why it dropped that comparison: once the host chose the model,
Concord no longer specified a model to compare against. The requirement
changed; the two checks were not duplicates.

Using a different model does not establish independent verification.
In the one direct study, a verifier from
another provider, used in place of the same-model one, found fewer seeded
faults; provider was confounded with capability
([independent verification](../syntheses/independent-verification.md#agreement-and-conflict)).

For a proposed retirement, compare both checks with the survivor alone on
matched, isolated cases. [Check the grader](check-the-grader.md#grade-the-outcome-and-each-requirement-separately)
against known violations and legitimate exceptions. Count failures only the
second check catches, compliant actions it blocks and failures both miss.
Zero unique catches in a sample that omits the rare failure tells little about
coverage.

Hold acceptance criteria fixed. Compare
[cost per accepted result](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts)
including failed attempts, rework, maintenance and human review. If none
qualify, report total cost and zero accepted results. This is a proposed
test for [independent checks](../questions/questions.md#how-are-results-independently-checked-and-escalated),
not a measured saving. No Atlas record establishes how few unique catches, or
how much cost, justifies removing a check.

### Did the replay give the check a chance to matter?

In [Aliabadi's replay](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#in-replay-three-of-four-finished-past-failures-did-not-recur-with-or-without-their-fixes)
on Sonnet 5.5, three past failures did not recur in three runs per condition.
The author notes that only the superseded-decision case both removed a prose
rule and reached its trigger. The punctuation case kept the prose ban in both
conditions. No reset run reached the destructive command. The author cannot
tell whether a failure stopped recurring because of a newer model or a
reconstructed prompt that missed the original trigger.

In the same personal repository, a stale skill count recurred in three of
three runs without a lint check and zero of two completed runs with it. The
agent declined the task in one other run with the check. The lint contrast
is suggestive only (one-sided p = 0.10). Across the [full replay](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#evaluation-setup),
the host clock made past deadlines look imminent, and a deadline skill
declined 7 of 30 Sonnet 5.5 runs. Independent reproduction is unknown.

Before interpreting a clean replay, record which protection actually changed
and whether the task reached the point where it could intervene. Count
declined tasks separately. Otherwise a missing trigger can look like a
[rule that has outlived its use](../syntheses/rule-lifecycle.md#best-supported-answer).

## Evidence and confidence

These project-authored cases and one author's single-repository replay show
local reports and changes, not independently reproduced savings or universal
redundancy. The 14 archives are not a complete
usage census. Revisit with observed incidents, surviving-check coverage and
operator effort after deployment.

## Related research and revision

The [claim rubric](../docs/evidence.md#claim-rubric) distinguishes absent
evidence from a negative result; new incident or coverage evidence could change
which controls are safe to retire. Rae et al. describe controls that are
easier to add than to remove
([ratchet](../library/rae-2018-safety-clutter.md#addition-and-removal-pressures-produce-a-ratchet))
and warn that redundancy can contribute to safety
([redundancy](../library/rae-2018-safety-clutter.md#redundancy-can-contribute-to-safety)):
both a recorded reason for removal and a check of what the control protects
address that tension.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure away from machinery that needed tending.

Why controls build up before such a review is the subject of
[controls accumulate](controls-accumulate.md).
