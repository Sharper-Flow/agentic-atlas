# Derive handoffs from the record

Status: proposal

Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Problem and context

A next-step summary can omit the evidence, decisions or constraints needed to
resume work. A successor needs bounded context and a way to retrieve the
working record, not a summary treated as authority.

## Mechanism

Have the handoff writer read the durable record rather than only previous
summaries. Transport carries applicable constraints and exact evidence identity;
the receiver can retrieve the relevant evidence and decisions. Treat summaries
as leads to verify, not replacements for their sources.

**Synthetic probe:** Interrupt a worker mid-report after a finding and decision.
Compare a successor given only the next step with one given a record-derived
handoff and retrieval. Require both facts and the applicable constraint before
action. Separately test a confirmed missing record, a truncated result, an
inaccessible record and a character error in identity: distinguish confirmed
absence from unresolved retrieval, and never substitute an identity.

## Evidence and counterevidence

[Liu's synthetic worlds](../lessons/write-handoffs-from-the-record.md#observations-and-explanation)
showed loss across chained notes for all six models and partial recovery
(0.39 of 0.64 marks) from record-derived notes in the one model tested; this
does not establish a software-work effect. A reported
[truncated worker return](../lessons/restore-working-state.md#observations-and-explanation)
hid findings without a measured effect on accepted work. The
[constraint synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md#best-supported-answer)
finds lost rules in several settings, while one retention comparison favored
rules over prominence-matched facts. The
[identity pitfall](agent-pitfalls.md#handoff-real-evidence-is-rejected-as-missing)
describes unresolved evidence and copied-identity errors, not a proven shared
cause. None tests this complete mechanism.

## Alternatives

Compare next-step-only summaries and full traces under the same task and
acceptance criteria; full traces preserve more context but may cost more to read.
In one software benchmark,
[raw traces solved more held-out tasks than notes](../library/kc-budathoki-2026-handoff-debt.md#raw-traces-solved-more-than-notes-in-the-main-aggregate-comparison)
with larger initial prompts; that varied what the successor received, not
what the writer read.

## Trade-offs and cost per accepted result

Record reading adds writer effort; retrieval adds latency and authorization
cost. Measure all attempts, failures, human time and accepted outcomes.
Acceptance and total cost are unknown, so cost per accepted result is unknown.

## Failure modes and boundaries

Record access can fail or expose untrusted content; authorization and source
identity still need checking. A carried constraint can be lost or ignored:
retrieval alone does not enforce it.

## Revisit triggers

Revisit with matched software-task comparisons of accepted handoffs, constraint
violations and total reading and retrieval cost.
