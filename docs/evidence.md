# Assessing evidence

Use this guide with the [source template](../library/record-template.md) and
[organizing records](organization.md). Assess each material claim separately;
source quality is not proof that every claim is correct.

## Claim rubric

Record the claim and source locator, then give a short rationale for each
dimension. Use **unknown** when evidence is missing; do not combine dimensions
into a score.

- **Source quality:** Strong when methods, data and provenance are accessible
  and suited to the claim; limited when key methods or data are missing, or
  the source has a material conflict of interest. An author assertion without
  supporting method is a claim, not independent verification.
- **Independent reproduction:** Record artifact status separately from
  reproduction. [Artifacts](../concepts/glossary.md#artifacts) are **available** when the code, data or environment
  can be retrieved; they are **functional** when someone has run them and they
  behave as documented, so name who ran them and where that is reported.
  Neither status is evidence of an independently reproduced result. Identify
  independent attempts using original artifacts separately from replications
  without them; state the result and conditions. Report failed or mixed
  attempts as such; use unknown when evidence is insufficient. Repetition by
  the original authors alone is not independent. See
  [ACM artifact review and badging v1.1](https://www.acm.org/publications/policies/artifact-review-and-badging-current)
  for distinctions between artifact and result evaluation.
- **Applicability:** State the population, task and conditions supported by the
  evidence and the intended setting. Direct evidence matches the setting;
  partial [applicability](../concepts/glossary.md#applicability) has material differences; otherwise applicability is
  unknown or unsupported. Explain the differences.
- **Limitations:** Name sample, method, access and other material constraints,
  including conflicts of interest and uncertainty. Say unknown rather than
  assuming no limitations.

Identify the underlying study or run separately from each publication. Link
reports of the same evidence, retain their differences and do not count them as
independent studies or reproductions. See
[Cochrane Handbook §4.6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04)
on identifying multiple reports of a study.

Record negative results and failures with their scope, trade-offs and conditions
that would warrant reconsideration. Distinguish a known cause from conjecture.
Missing evidence is not evidence of a negative result. For a [hypothesis](../concepts/glossary.md#hypothesis), seek
counterevidence and state what would change the conclusion.

## Reasoned design cases

Sound theory and hypothetical cases can inform a proposal without an experiment
for every idea. Link premises to relevant evidence or mark them as assumptions.
Reason through branches, counterexamples and limits, including what changed
premise would change the choice. Label proposals and hypothetical outcomes as
such, not findings.

Run targeted empirical checks when material uncertainty could change a
consequential design choice. Such checks are not a prerequisite for recording
sound reasoning. Apply the [claim rubric](../concepts/glossary.md#claim-rubric) to empirical claims, and verify actual
implementations and their effect boundaries; a [reasoned case](../concepts/glossary.md#reasoned-design-case) does not establish
that a system works.

## Evaluations

When an [evaluation](../concepts/glossary.md#evaluation) is material, name which of five targets it measures: the
model, the harness, the combined system, human-assisted productivity, or actual
engineering outcomes. Record the baseline, task, version and budget, retries,
and whether the result measures an outcome or reports a perception.

A proxy such as size, tokens, prompt count, test passes or a shipped mechanism
is not the outcome it stands for. Name the outcome and say whether the
evidence measures it or a proxy. Report a proxy result in its own unit, not as
an improvement in the outcome.

State the acceptance criteria the source used, such as passing named tests,
human review or merge, and who applied them; mark them unknown if not stated.
Distinguish passing tests, human acceptance and merge; none alone establishes
the others. Record the number of attempts, the number of accepted results, and
the human effort and total cost of all attempts, including failures, when
known; otherwise mark unknown. Give cost per accepted result only when at least
one result was accepted; with none, report the total cost and state that no
attempt was accepted. Do not attribute an effect to one component without a
controlled comparison.

Question whether the test or benchmark measures the intended outcome: consider
specification clarity, weak or unfair tests, leakage, environment and
applicability. Flag selection bias or [self-reporting](../concepts/glossary.md#self-report) when relevant. For
methods examples, not evidence of a current result, see
[METR's early developer productivity study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
and [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/).

## Claim relations

Write a [directed relation](../concepts/glossary.md#claim-relation) from the current claim to a specific claim in another
record, using an explicit relative Markdown link to its heading or anchor.
Include the source locator and a reason, including scope differences. The
direction is the current claim **to** the linked claim:

- **supports:** provides evidence consistent with the target.
- **contradicts:** provides evidence inconsistent with the target in an
  overlapping scope; retain both accounts.
- **extends:** adds scope or consequences beyond the target.
- **reproduces:** independently repeats the target's result under stated
  conditions. Say whether the attempt used original artifacts or was a
  replication without them; artifact availability or functionality alone is
  not a reproduction.
- **supersedes:** replaces the target for a stated scope and reason, without
  deleting its evidence.
- **qualifies:** narrows or conditions the target.

For example, a real relation can be written as
`supports [target claim](relative-path.md#claim-heading) — locator; reason`.
Use this as a shape, not a claim. The TOML `related` array holds existing
source-record IDs only; it neither types nor replaces claim links. Graphify
can navigate Markdown links; do not assume it infers relation labels.

## Time and scope

Distinguish the source publication or release date from the date the evidence
was last checked. Record the version, model, harness, task and environment when
material, or mark them unknown. Name changes that would make a claim stale,
such as a new model, harness or source revision. When later evidence supersedes
a claim, link both directions where practical, explain the affected scope and
retain the earlier evidence and its dates. A changed finding is not an approved
decision; decisions still require the relevant owner's approval.
