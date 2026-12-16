# Count the work that makes a result look clean

Topics: [Cost and models](../TOPICS.md#cost-and-models), [Information organization](../TOPICS.md#information-organization), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Insight and context

Measure the human work needed to produce an [accepted result](../concepts/glossary.md#accepted-result), not just the tidy
screen or fast command left afterward. A manual workaround can make a feature
look unnecessary, while deferred computation can make one benchmark look fast.
Both may be reasonable choices; neither eliminates the work by itself.

## Observations and explanation

In [Advance's cleanup case](../experiences/advance-manual-cleanup.md#example-a-tidy-view-depended-on-repeated-human-cleanup),
the [summary](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-08-05-decideWorkflowHibernation/executive-summary.md#L3-L41)
reports that repeated human cleanup had kept ordinary work tidy; 40 Epics still
lacked a closure path. The team first decided not to build hibernation because
measured growth looked small, but those measurements followed a manual cleanup
pass. Recognizing that confound, not new data, led the team to reverse the
decision and choose to park inactive work. No pre-cleanup snapshot or normal
growth rate was available, and implementation is not established.

The [Concord registry case](../experiences/concord-registry-cost.md#example-deferred-registries-reduce-initialization-but-not-every-workflow)
qualifies a different apparent saving: [PR 1618](https://github.com/Sharper-Flow/concord/pull/1618)
reports faster initialization and version checks, but a store-opening operation
still built the workflow registry. Its timings do not measure [operator](../concepts/glossary.md#operator) effort or
end-to-end delivery. Both cases warn that a chosen observation boundary can
exclude necessary work; they do not measure the same outcome.

The owner's private host records show the same boundary problem on one machine.
Parallel sessions overloaded the host and contended for one shared database
([parallel tests](../experiences/host-parallel-load.md#example-parallel-tests-and-shared-state-strained-the-host)),
and context pruning was turned off after a measurement showed that it
multiplied prompt-cache writes
([pruning](../experiences/opencode-host-tuning-across-a-major-upgrade.md#example-pruning-tool-output-multiplied-cache-writes)).
Those reports measure resource use and token volume, not plan consumption or
complete operator effort. Likewise, Concord's cut in helper prompt size reported
tokens, not task outcomes or operator work
([helper load](../experiences/concord-standing-load.md#example-helper-loads-shrink-and-profile-growth-is-bounded)).

## Applying the lesson

Before rejecting automation or replacing a tool, trace one accepted result
through attempts, retries, cleanup, recovery, review and any later maintenance.
Count operator time, agent and compute costs across successful and failed
attempts, and accepted results under named criteria. Divide total cost by
accepted results only when at least one is known accepted; otherwise report
totals and acceptance status. A clean dashboard after unexplained intervention
or a speedup isolated to startup is a warning to widen the measurement.
Manual cleanup may remain cheaper for rare cases; automation adds maintenance
and can make destructive mistakes.

## Evidence and confidence

The project-authored reports support the specific observations, not a general
productivity estimate. Attempts, acceptance, human effort and total cost are
unknown; independent reproduction is unknown. Applicability beyond these
workflows is a hypothesis.

## Related research and revision

The [human supervision comparison](../syntheses/human-supervision.md#open-question)
asks how many human minutes each independently accepted change costs. Include
cleanup after the run in that count. See the [evaluation rubric](../docs/evidence.md#evaluations).
Revisit with before-cleanup snapshots, longitudinal
effort and comparable end-to-end measurements.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under parallel sessions moving cost onto shared resources.
