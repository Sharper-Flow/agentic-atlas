# Transport evidence identity without model transcription

Topics: [Verification](../TOPICS.md#verification), [Orchestration](../TOPICS.md#orchestration)

## Insight and context

Bind evidence to its subject and producer at the consuming boundary. A
transport layer that already owns opaque identity should attach it rather than
ask a model to copy it. Correct identity establishes provenance, not the
quality or adequacy of the evidence. These cases describe historical 2026
boundaries, not current implementations.

## Observations and explanation

In [Advance's handoff](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report),
[issue 325](https://github.com/Sharper-Flow/Advance/issues/325) reports test
IDs marked recorded that the report consumer could not resolve. A manual
disposition unblocked the first cases but did not consistently clear later
blockers; the later change reached acceptance through an earlier durable
disposition. The mechanism remains unconfirmed.

In [Concord's report identity case](../experiences/concord-report-identity.md#example-copied-identity-rejected-substantive-results),
[issue 962](https://github.com/Sharper-Flow/concord/issues/962) reports three
reports rejected after copied IDs lost characters. The
[adapter change](https://github.com/Sharper-Flow/concord/pull/975) validated
content and attached dispatch-owned identity, while refusing supplied identity.
The original three results remained unaccepted.

[Concord's baseline case](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation)
shows the converse risk: a
[branch correction](https://github.com/Sharper-Flow/concord/commit/f25594c484286372824af8951d4f31c9d6de1429)
said changing a digest without rerunning falsely relabeled historical results.
Registry agreement alone does not prove the evaluation ran against that digest.

## Applying the lesson

Test the complete path: produce evidence, attach transport-owned identity, and
have the consumer resolve the immutable subject and producer before judging
content. In the negative path, reject conflicting identity or missing evidence
without silently overwriting it; changing the subject requires new evidence.
Exact binding adds integration and migration work but prevents untraceable
acceptance. It does not replace independent review of the test itself.

## Evidence and confidence

Project reports and branch history support these scoped observations, not
independent reproduction or general review quality. Later acceptance rates and
costs are unknown; the baseline's recorded run covered 13 packets.

## Related research and revision

This extends the [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and tests the [structured-records hypothesis](../README.md#working-hypotheses).
Revisit when consumer binding, evidence quality evaluations or transport
contracts change.
