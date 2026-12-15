# Concord registry construction cost

Topics: [Cost and models](../TOPICS.md#cost-and-models), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In October 2026 [Concord](../concepts/glossary.md#goost-advance-and-concord) changed when it constructed its built-in workflow and
lane registries, then removed the workflow history those registries carried.
The first change was labelled a performance change. Acceptance criteria and who applied them are
unknown. The measurements and behavior below describe Concord at the time of
each pull request, not its current state.

## Choices and rationale

Deferring construction from package initialization until first use avoids that
work for commands that never need the registries. The pull request author
reports that a binary compatibility check ran on every store open and built
the workflow registry unconditionally, so any command that opened a store still
paid for the workflow registry once per process. The pull request does not say
whether that path also built the lane registry.

## Example: Deferred registries reduce initialization but not every workflow

### Situation

Workflow and lane registries were constructed at package initialization.

### Action

On October 9, [PR 1618](https://github.com/Sharper-Flow/concord/pull/1618)
deferred workflow and lane registry construction until first use.

### Observed consequence

Its author reports same-host before and after store package initialization of
770 ms and 115 MB versus 2.9 ms and 1.8 MB. For `concord --version`, the author reports
wall-time median ranges over 15 runs of 608–712 ms before and 52–63 ms after.
For an upgrade plan using a temporary store, the author reports medians over 10
runs of 622 ms before and 681 ms after, and describes the result as no change
because that path still built the registry. That comparison does not establish
a slowdown.

The author names the limit: the compatibility check on store open still built
the workflow registry, and about 390 ms of the roughly 590 ms build came from
constructing workflow definitions with their history. A cheaper index would not
have removed most of that cost; the author assigned it to planned deletions of
registry history. The initialization and version measurements are not
end-to-end workflow measurements. Moving work out of initialization did not
remove it from commands that open a store.

## Example: Current workflow state replaces retained replay history

### Situation

Workflow definitions retained history.

### Action

On October 25, [PR 1967](https://github.com/Sharper-Flow/concord/pull/1967)
removed retained released workflow definitions, in-flight pins, and event fold
and replay in favor of current state. Its stated rationale was governance:
current state bound to digests replaced history as authority.

### Observed consequence

It reports no timing, so the evidence does not establish whether it removed the
registry history cost that PR 1618 measured.

## Outcome and cost

The timing reports compare specific operations on one host; they do not measure
total engineering cost or accepted end-to-end results. Acceptance criteria and
who applied them, human effort, total cost and number of accepted results are
unknown.

## Uncertainty and follow-up

The PR author reported the measurements; independent reproduction and the
complete host environment are unknown. Revisit with comparable timings of a
command that opens a store, before PR 1618 and after PR 1967.

## Derived lessons

The initialization improvement supports [tracing work beyond the measured boundary](../lessons/count-operator-work.md#observations-and-explanation): store-opening commands still built the workflow registry. The timings do not measure [operator](../concepts/glossary.md#operator) effort or end-to-end delivery.
