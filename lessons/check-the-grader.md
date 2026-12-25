# Check the grader as well as the subject

Topics: [Verification](../TOPICS.md#verification), [Intent](../TOPICS.md#intent)

## Insight and context

A check result describes a particular subject under a particular grading
procedure. A passing or failing label is useful only if the grader applies the
actual requirements, identifies the tested version and knows whether the check
finished successfully.

## Observations and explanation

In the [Concord pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation),
a rubric omitted a screenshot requirement: the [baseline](../concepts/glossary.md#baseline) passed despite posting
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

### Did the check apply, and did it run?

In [Mehtiyev et al.'s stale-command case](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#the-stale-test-command-failed-silently-and-task-success-did-not-show-the-cost),
64 of the 80 runs given the stale test command included at least one call
that ran no tests. The command failed, but Claude Code flagged none of these
calls as errors after the output passed through `tail` or `head`. Bugs were
fixed in nearly every run under every condition. A working patch does not
show that the documented check ran. The [study](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#evaluation-setup)
used two models in one harness and graded fixes separately with the
repository tests restored.

[Voria et al.](../library/decision-governance/voria-2026-context-file-adherence.md#the-measuring-scripts-were-permissive-by-default-and-about-seven-in-ten-were-faithful)
measured context-file compliance with scripts that one local model wrote.
2,569 of 4,123 accepted scripts returned true on a commit that touched no
relevant file. That can inflate compliance if the applicability filter misses
such cases. Errors also ran the other way: one reviewer judged 67 of 94
sampled scripts faithful, and the most common error was enforcing an
example as a literal requirement.

Try a hypothetical rule requiring tests for changed parsers. A prose-only edit is outside
scope. A parser edit with no tests collected lacks verification. A passing
test under a different name from the example can still satisfy the rule.
Check which cases actually ran before counting a pass or rejecting a result.

### Reaching a changed line is not checking its result

In a [synthetic rounding change](../experiences/tests-that-ran-a-changed-line-without-checking-it.md#example-three-tests-executed-the-changed-line-and-one-failed),
three tests executed the changed line and one failed. The others checked
nothing, or checked only that a total was not negative. The example was built to
show the distinction and says nothing about how often it occurs.

For a changed calculation, ask two questions of each relevant test: did it run
the changed line, and would it fail if the result were different? A failure may
still be an intended change, so someone must decide which expectation is right.

## Evidence and confidence

Primary code, project reports and preprints support these failure modes,
not a general grader error rate. Independent reproduction, human acceptance
and total costs are unknown.

## Related research and revision

These examples extend the open [independent verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated).
Controlled reruns with corrected rubrics and unchanged subjects could revise
the pilot interpretation.
The [check-label anti-pattern](../anti-patterns/treating-a-check-label-as-sufficient-proof.md) compares these risks with rejection of real evidence.
