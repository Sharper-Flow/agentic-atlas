# Treating a check label as sufficient proof

Topics: [Verification](../TOPICS.md#verification)

## Temptation and mechanism

A pass label or a matching evidence reference is convenient to consume as a
verdict. Treating that label as sufficient without checking what ran and what
the grader covered can leave a decision resting on evidence that does not prove
the required outcome. This is a shared verification gap, not a claim that the
cases had the same technical root cause.

## Cases and evidence

In Concord's [review baseline](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation),
the registry check required matching digests, and later digest updates did not
include new measurements. The
[branch correction](https://github.com/Sharper-Flow/concord/commit/f25594c484286372824af8951d4f31c9d6de1429)
of an October 23 digest edit identified false relabeling, but restored a digest
that still differed from the original run. Neither October edit shipped; the
baseline was deleted. Registry agreement did not establish the actual tested
subject.

In a distinct [instruction pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation),
the [report](https://github.com/Sharper-Flow/concord/blob/47bdfc832a2cb50231efc27e628fb0294e991a87/.concord/docs/research/instruction-pilot-result.md#L55-L92)
says a baseline passed a rubric that omitted its screenshot requirement.
Review found the omission after the initial reversion; the consolidation was
restored. The rubric could not support the original interpretation, and the
combined candidate changes prevent isolating their effects.

These cases support a broader caution about relying on a check without checking
its basis; only the first concerns run identity. Project reports and commit
history give direct but project-authored evidence for these bounded events, not
independent reproduction or a frequency estimate. The pilot's affected task
family had two cases repeated twice; it does not establish safety or regression.
No controlled comparison establishes how often checking the basis prevents harm.
[Goost's missing-status fallback](../experiences/goost-contract-checks.md#example-missing-exit-status-can-yield-a-green-inferred-result)
is static code, not an observed incident, and is not counted as another case.

Two cases show the converse harm: rejecting real results rather than crediting
an invalid pass. In
[Advance's handoff](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report),
the report consumer could not resolve test run IDs marked
[`recorded`](overclaiming-an-acknowledgement.md#a-recorded-test-run-was-invisible-to-its-consumer);
the mechanism is unconfirmed. In
[Concord's report identity case](../experiences/concord-report-identity.md#example-copied-identity-rejected-substantive-results),
three substantive results were rejected after model-copied IDs lost characters.
No common cause between these two is proven. Neither is a case of this
anti-pattern; they bound its remedy.

## Warning signs and costs

Watch for a digest changed without a new run, a result with no completion status,
or a rubric that does not cover a requirement. In the pilot, the flawed verdict
prompted a same-day reversion that review then undid. In the baseline, digest
edits paired the August runs with lane digests they did not run against. The
baseline's measured run covered 13 packets; no later result for the October
review lane is documented.
The pilot's reported cost and other limits are in its
[experience](../experiences/concord-instruction-pilot.md#outcome-and-cost).
Total all-attempt costs, human effort and cost per accepted result are unknown.

## Alternatives and exceptions

Resolve evidence to the actual run and tested subject, verify completion, and
compare the grading procedure with current requirements. Test the grader with
known compliant and violating cases; rerun when the subject changes. This adds
execution and maintenance cost and does not guarantee a complete rubric. Strict
resolution has its own failure: in the Advance and Concord cases above, real
results were blocked or left unaccepted when identity did not resolve, and
Advance's workaround substituted operator attestation for registry-verified
proof. Pair strict checks with a route to rerun or resubmit, and report
unresolved evidence as unknown rather than passed or absent. A
label can be a useful index to evidence, but is not a substitute for its basis.
The [grader lesson](../lessons/check-the-grader.md#applying-the-lesson) and
[identity lesson](../lessons/transport-evidence-identity.md#applying-the-lesson)
describe proposed checks. Controlled comparisons and contrary cases could
narrow or change this assessment.
