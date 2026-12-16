# Concord's coordination and coverage subtraction

Topics: [Decision governance](../TOPICS.md#decision-governance), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Context

From October to November 2026 Concord retired coordination, planning and
coverage mechanisms. The inferred pressure was to reduce duplicated authority
and the maintenance or failure modes of additional machinery. The
[coordination-scope case](concord-coordination-scope.md#example-simplifying-coordination-without-removing-every-check)
reports an aggregate comparison and a boundary on removing checks.

## Choices and rationale

The changes replaced some mechanisms with a narrower authority or existing
proof, rather than withdrawing all verification. Their records state reasons;
they do not measure the effect of each removal on completed work.

## Example: Planning copies and per-decision proof ledgers retire

### Situation

[CD-0213](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0213-linear-mcp-is-the-only-planning-authority.md#L31-L43)
describes duplicated planning facts and synchronization failure modes.

### Action

On October 9 the decision made Linear the planning authority, while Concord
retained managed execution state. On October 29,
[CD-0249](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0249-decisions-carry-no-coverage-records.md#L37-L59)
retired per-law coverage records and their machinery, retaining tests named in
decision verification sections and independent reachability rules. Its stated
reason was: “A hash proves a document is unchanged; it does not prove the
implementation meets the document.”

### Observed consequence

These accepted decisions specify narrower authorities and removals; they do not
on their own establish the operational effect of every implementation. The
[Advance citation-gate removal](advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled)
is a parallel in rejecting documentation bookkeeping as proof, not evidence
that one project caused the other.

## Example: Other coordination surfaces were retired

### Situation

Concord had introduced checkpoints, agent-facing planning operations and a
worker launcher. Extra coordination could itself obstruct completion.

### Action

[CD-0207](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0207-a-durable-commit-replaces-the-checkpoint-barrier.md)
replaced a checkpoint barrier with a durable commit.
[CD-0224](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0224-ten-planning-and-browsing-operations-are-retired-from-the-agent-surface.md)
retired ten planning and browsing operations.
[CD-0229](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0229-plain-workflow-definitions-without-work-item-size-classification.md)
removed work-item size classification.
[CD-0243 D3](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0243-four-roles-and-six-operator-approval-classes.md#L138-L154)
permits specified Concord-only deletions through ordinary review and CI,
subject to its exclusions and retained gates.

### Observed consequence

The separate [worker identity case](concord-report-identity.md#uncertainty-and-follow-up)
records the launcher's retirement and its loss of mechanical producer
attestation. The [resume case](concord-resume-context.md#example-one-resume-view-retires-overlapping-agent-reads)
records a later consolidation and the return of on-demand document access.
These are different changes, not proof that all subtraction was beneficial.

## Outcome and cost

Acceptance counts, human effort, total cost and attribution of outcomes to
individual removals are unknown.

## Uncertainty and follow-up

Decision records document intended design; the linked change reports have not
been independently reproduced. Revisit if operational evidence quantifies
coordination failures or lost protections.

## Derived lessons

The planning mirror supports [one writer per fact](../lessons/one-writer-per-fact.md#observations-and-explanation);
the worker-launcher trade-off qualifies [retiring duplicate controls](../lessons/retire-duplicate-controls.md#observations-and-explanation).
The coverage-record retirement is a case of
[proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md#cases-and-evidence).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
draws on these retirements for three pressures: away from "done" that was not
done, away from duplicate truth, and away from machinery that needed tending.
