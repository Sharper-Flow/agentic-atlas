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
The host recorded a load average of 44.99, 34 workers and 6.6 GiB resident
memory. The [host tuning case](opencode-host-tuning-across-a-major-upgrade.md#choices-and-rationale)
records the same incident in rounded form; it also found that the host's
decision records overstated its CPU count.

### Action

A host-wide test gate followed, serializing heavy suites and capping workers at
four. On May 28 a wrapper gave each project its own data directory because
sessions sharing one SQLite database contended on its write-ahead log under
five to ten sessions.

### Observed consequence

The [host tuning case](opencode-host-tuning-across-a-major-upgrade.md#outcome-and-cost)
reports that the test queue and the database split still matched their
rationale after the 2.x upgrade. The supplied evidence does not measure either
change's effect on throughput or accepted work.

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

The [host tuning case](opencode-host-tuning-across-a-major-upgrade.md#choices-and-rationale)
records why the host turned off per-session language servers and the 1.x
formatter, and why it turned off context pruning after a measurement showed
pruning multiplied prompt-cache writes
([pruning](opencode-host-tuning-across-a-major-upgrade.md#example-pruning-tool-output-multiplied-cache-writes)).
An earlier host decision had concerned which language server to run.

### Action

On July 20 the host replaced the per-session language servers and the
formatter with one shared search service and command-line checks. On
August 14 it turned context pruning off.

### Observed consequence

The July 20 change turned the question from which language server to run into
whether to run one per session at all. Each change moved cost between meters:
the language-server change traded memory in every session for one shared
service, and turning pruning off accepted larger contexts to cut cache writes.
The supplied records do not measure either change's net cost.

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

The recurring maintenance and shifted costs extend
[counting work beyond a convenient boundary](../lessons/count-operator-work.md#observations-and-explanation);
the reported delays are not a measurement of complete operator effort. The
pruning measurement belongs to the host tuning case and its lesson,
[judge prompt-cache savings by the meter that limits you](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md#observations-and-explanation).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
reads these episodes as parallel sessions moving cost onto shared resources.
