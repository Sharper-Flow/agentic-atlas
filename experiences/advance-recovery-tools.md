# Advance recovery tool sprawl

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Context

The [July 22, 2026 recovery summary](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-07-22-replaceRecoveryToolSprawl/executive-summary.md#L3-L26) describes [operators](../concepts/glossary.md#operator) repeatedly wedged on reads, archives and Epic work. They then had to choose among ten overlapping repair tools. The original rationale for that tool set and the frequency of each failure are unknown.

## Choices and rationale

The reported replacement retired eight tools and aimed to make ordinary recovery safer without requiring agents to transcribe workflow errors into recovery arguments on routine mutations. It provided self-healing convergence for stale Epic membership, a request hash for ambiguous cross-project create retries, and `adv_doctor` for diagnosis, safe repair and verification. Destructive or ambiguous actions remained with the operator. The summary reports eight retired tools and a dedicated repair group shrinking from ten tools to four; it does not reconcile those counts.

## Example: operators chose among overlapping repair tools

### Situation

The [recovery summary](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-07-22-replaceRecoveryToolSprawl/executive-summary.md#L3-L26) reports that ordinary [Advance](../concepts/glossary.md#goost-advance-and-concord) reads, archives and Epic work could become wedged. An operator had to decide which of ten overlapping repair tools applied.

### Action

The team replaced the reported sprawl with narrower recovery behavior and `adv_doctor`; the summary reserves destructive and ambiguous actions for the operator.

### Observed consequence

The summary reports an approved verdict and 117 recovery, reproduction and parity tests passing. Its [consequence context](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-07-22-replaceRecoveryToolSprawl/executive-summary.md#L36-L39) rates delivered value ready but operations readiness pending: deployment followed archive, and retired tools left the live registry only after a plugin rebuild and OpenCode restart. The reported tests and verdict do not establish that operators had less recovery work in deployed use.

## Outcome and cost

The archive reports approval and tests for the change, not a measured deployed outcome. The acceptance criteria and who applied them, number of attempts, human effort, total cost and cost per accepted result are unknown.

## Uncertainty and follow-up

The [successor Concord decision](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/decisions/CD-0005-concord-agent-tool-surface.md#L11-L14) explicitly aims to avoid tool sprawl and repair internals. That design intent is not evidence of success or a causal link to this particular episode.

The project-authored summary is direct evidence of its reported experience and decision, but provides limited evidence of actual deployed outcomes. Independent reproduction is unknown. The linked sources were checked on December 15, 2026 UTC. Revisit if deployment, operator recovery outcomes or independent reproduction become available.

## Derived lessons

The reported overlapping tools support [tracing the protections retained when simplifying controls](../lessons/retire-duplicate-controls.md#observations-and-explanation) and [making ordinary recovery usable](../lessons/recover-after-refusal.md#observations-and-explanation). Deployment and reduced operator effort were not established.
