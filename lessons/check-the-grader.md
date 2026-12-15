# Check the grader as well as the subject

Topics: [Verification](../TOPICS.md#verification), [Intent](../TOPICS.md#intent)

## Insight and context

A check result describes a particular subject under a particular grading
procedure. A passing or failing label is useful only if the grader applies the
actual requirements, identifies the tested version and knows whether the check
finished successfully.

## Observations and explanation

In the [Concord pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation),
a rubric omitted a screenshot requirement: the baseline passed despite posting
without screenshots, while the candidate withheld the comment. The REC task
family had four pairs, comprising two cases repeated twice, not four distinct cases; both
candidate failures were the same case. The [report](https://github.com/Sharper-Flow/concord/blob/47bdfc832a2cb50231efc27e628fb0294e991a87/.concord/docs/research/instruction-pilot-result.md#L55-L92)
and combined changes do not prove either a regression or safety.

In [review baseline history](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation),
digest-only updates relabeled historical runs; the
[correction](https://github.com/Sharper-Flow/concord/commit/f25594c484286372824af8951d4f31c9d6de1429)
was not a new measurement and restored a digest that still differed from the
original run. In [Goost's fallback](../experiences/goost-contract-checks.md#example-missing-exit-status-can-yield-a-green-inferred-result),
static code shows missing exit status and empty output can yield green. Runtime
frequency is unknown; the [implementation](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/plugin/index.ts#L448-L473)
is not an observed incident.

## Applying the lesson

Grade a seeded known violation and a compliant refusal with the rubric; check
both verdicts. Bind each result to the exact tested digest, and test missing status
as unknown rather than success. These checks cost maintenance and do not
guarantee a complete rubric.

## Evidence and confidence

Primary code and project reports support the scoped failure modes, not a
general grader error rate. Independent reproduction, acceptance and total
costs are unknown.

## Related research and revision

These examples extend the open [independent verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated).
Controlled reruns with corrected rubrics and unchanged subjects could revise
the pilot interpretation.
The [check-label anti-pattern](../anti-patterns/treating-a-check-label-as-sufficient-proof.md) compares these risks with rejection of real evidence.
