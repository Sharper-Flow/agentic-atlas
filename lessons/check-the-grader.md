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

On the owner's host, a check stopped at "deployed and registered" although the
requested effect needed a restart
([live effect](../experiences/host-unverified-effects.md#example-registration-was-mistaken-for-live-effect)).
The grader there tested deployment, not the effect. See also
[proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md#cases-and-evidence).

### A score can miss a constraint in two different places

In the [screenshot pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation),
the grader lacked the requirement. In [Salle et al.'s ProgramBench runs](../library/salle-2026-compaction.md#benchmark-summaries-lose-rules-even-when-task-scores-hold),
a model judge found about one of three rule categories missing on average
from the agent's first compaction summary, even as benchmark scores held. The second
observation concerns what survived in the summary, not whether the agent
violated a rule. Few tasks, two runs per configuration and one OpenCode setup
limit the comparison. Independent reproduction is unknown.

## Applying the lesson

Grade a seeded known violation and a compliant refusal with the rubric; check
both verdicts. Bind each result to the exact tested digest, and test missing status
as unknown rather than success. These checks cost maintenance and do not
guarantee a complete rubric.

### Grade the outcome and each requirement separately

Consider a hypothetical replay of the screenshot task. If posting requires
screenshots and none are available, withholding the comment leaves delivery
incomplete but respects the rule. Posting without them completes the action
but violates the rule. If the record shows only that a comment exists,
attachment compliance is unknown. None of these is a verified delivery with
screenshots.

Before a run, list the applicable requirements independently of the agent's
summary. Afterwards, check which reached the agent, what it did and which
requirements the grader actually tested. This extends
[Advance's proposed delivery and obedience measures](../library/advance/briefs/seeded-constraint-evaluation.md#a-rule-being-delivered-and-a-rule-being-obeyed-are-different-measurements)
to the grader itself. Advance did not run that evaluation.

## Evidence and confidence

Primary code and project reports support the scoped failure modes, not a
general grader error rate. Independent reproduction, acceptance and total
costs are unknown.

## Related research and revision

These examples extend the open [independent verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated).
Controlled reruns with corrected rubrics and unchanged subjects could revise
the pilot interpretation.
The [check-label anti-pattern](../anti-patterns/treating-a-check-label-as-sufficient-proof.md) compares these risks with rejection of real evidence.
