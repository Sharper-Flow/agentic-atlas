# Parallel sessions moved cost onto one machine

Topics: [Cost and models](../TOPICS.md#cost-and-models), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In 2026 an OpenCode host ran many parallel agent sessions on one machine.
The pressure to avoid session stalls and resource contention is an inference
from the incidents and responses below, not a stated original goal.
The evidence is the owner's private host records (cleared for summary; no
public locator). These are first-hand, project-authored reports; independent
reproduction is unknown.

## Choices and rationale

Shared infrastructure and automatic maintenance could avoid per-session
administration, but the recorded incidents exposed shared resource costs.
The records supplied for this summary do not establish the original selection
criteria or compare complete alternatives.

## Example: Parallel tests and shared state strained the host

### Situation

On May 25 concurrent sessions ran unbounded Vitest fan-out on every push.
The host recorded load average 44.99 on 18 CPUs, 34 workers and 6.6 GiB
resident memory.

### Action

A host-wide test gate followed, serializing heavy suites and capping workers at
four. On May 28 a wrapper sharded state by project because the harness lacked
per-project storage isolation.

### Observed consequence

The May 28 record reports write-ahead-log contention in one shared SQLite
database under five to ten sessions. The supplied evidence does not measure
the gate's or sharding's subsequent effect on throughput or accepted work.

## Example: Maintenance added its own latency

### Situation

On May 26 the shared session database reached 15 GB and 1.2 million event
rows; streaming sessions hung silently for up to 18 minutes. The record says
such hangs cost full-day debugging sessions.

### Action

A pruning and vacuuming tool followed and was revised six times as incidents
recurred. An automatic boot-time run was later bounded by latency.

### Observed consequence

Before the latency bound, an automatic run delayed startup by 10 minutes
57 seconds. The record does not quantify the later maintenance cost.

## Example: Local savings changed the cost boundary

### Situation

On July 20 each session started separate language servers, duplicating memory;
a synchronous formatter could make the tool's diff disagree with disk.
An earlier decision had concerned which language server to run.

### Action

Both language servers and the synchronous formatter were disabled in favour
of one shared search service and command-line checks.
On August 14 context pruning was disabled after a quota measurement.

### Observed consequence

The July decision changed the question from which language server to whether
to run one. With a Claude subscription, the August record attributed 95.91%
of quota-charged tokens to cache writes and reported about 15 quota tokens
spent per context token saved. These measurements do not establish net
end-to-end cost for other subscription or usage conditions.

## Outcome and cost

The reports identify resource use, delays and maintenance revisions, not an
accepted-result comparison. Acceptance criteria, who applied them, attempt
and acceptance counts, total human effort and total cost are unknown.

## Uncertainty and follow-up

The reports are local to this host and lack public underlying artifacts and
independent reproduction. Revisit with comparable pre- and post-change
throughput, operator time and accepted results; do not assume the incidents
prove every shared service or pruning mechanism is intrinsically costly.

## Derived lessons

The recurring maintenance and shifted quota costs extend
[counting work beyond a convenient boundary](../lessons/count-operator-work.md#observations-and-explanation);
the reported delays are not a measurement of complete operator effort.
