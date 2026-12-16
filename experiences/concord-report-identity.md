# Concord worker report identity

Topics: [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Context

[Concord](../concepts/glossary.md#goost-advance-and-concord) dispatches [workers](../concepts/glossary.md#worker) with a packet that carries four opaque identity
fields: attempt ID, lane ID, lane version and lane digest. Until September
2026, a worker's report had to copy those fields exactly, and the core required
byte equality to admit the report. Evidence was checked on 2026-12-15 UTC.

## Choices and rationale

Copying identity into the report let admission bind a result to its
authorized dispatch. Why the original design relied on the model to copy the
values, and which alternatives were considered, is unknown. When the design
failed, [the incident report](https://github.com/Sharper-Flow/concord/issues/962)
argued that the dispatch window already owned the identity, so model
transcription made an exact match probabilistic. The repair report rejects an
alternative: overwriting conflicting identity before validation.

## Example: Copied identity rejected substantive results

### Situation

[The incident report](https://github.com/Sharper-Flow/concord/issues/962)
describes three worker results that completed substantive work and returned the
required evidence shape but were rejected as invalid reports: two attempt IDs
lacked their generated suffix and one dropped a zero. The workflow had no route
to accept the evidence or restart the lane.

### Action

On September 9, 2026,
[the adapter change](https://github.com/Sharper-Flow/concord/pull/975)
removed the four fields from the worker report schema. The adapter validates
the worker's content, then attaches identity from the dispatch packet. A report
that supplies any identity field now fails admission, even when its values are
correct; the change is marked as breaking.

### Observed consequence

The change reports 314 passing adapter tests, with coverage for an omitted
suffix, an omitted zero, each supplied identity field and identity-free content
reaching worker completion. The previously rejected results stayed unaccepted.
The change asked that the incident stay open until deployment and one
authorized live worker completion proved the new pairing.
[The closing comment](https://github.com/Sharper-Flow/concord/issues/962#issuecomment-5607104301)
reports the change released in v8.0.1, installed and in daily use. It cites no
specific live worker completion and no measure of later acceptance.

## Outcome and cost

The three rejected results were not accepted; how their work was eventually
handled is unknown. The fix was reported in daily use, but the acceptance rate
of later worker reports, human effort and total cost are unknown.

## Uncertainty and follow-up

The incident, tests and closing comment are project reports, not independent
reproduction. The repair required the adapter and regenerated prompts to ship
together. A stale prompt could still elicit the fields the adapter refused.

On October 30, [Concord retired its worker launcher](https://github.com/Sharper-Flow/concord/pull/2168)
because failed readback could strand finished work. The host took over
delegation. Concord kept separate review and verification requirements but
gave up mechanical attestation of which subagent produced a result. The
September repair describes a historical interface, not a current guarantee.

## Derived lessons

The rejected copied IDs support [transporting dispatch-owned evidence identity without model transcription](../lessons/transport-evidence-identity.md#observations-and-explanation). The three original results remained unaccepted, and later acceptance rates are unknown.

The [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#best-supported-answer)
cites the launcher's removal as a removal that ran the other way: it gave up
mechanical attestation of which subagent produced a result.
