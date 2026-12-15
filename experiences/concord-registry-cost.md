# Concord registry construction cost

Topics: [Cost and models](../TOPICS.md#cost-and-models), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In October 2026 Concord changed when it constructed workflow and lane
registries, then changed what workflow history it retained. The
[experience index](experiences.md) explains the record format.

## Choices and rationale

Deferring construction from package initialization until first use avoids that
work for commands that never need the registries. A compatibility check still
constructs them whenever a store opens, so the deferred work can remain in a
common workflow.

## Example: Deferred registries reduce initialization but not every workflow

On October 9, [PR 1618](https://github.com/Sharper-Flow/concord/pull/1618)
deferred workflow and lane registry construction until first use. Its author
reports same-host before and after store initialization of 770 ms and 115 MB
versus 2.9 ms and 1.8 MB. For `concord --version`, the author reports wall-time
median ranges over 15 runs of 608–712 ms before and 52–63 ms after. For an
upgrade plan using a temporary store, the author reports medians over 10 runs
of 622 ms before and 681 ms after, and describes the result as no change.
That comparison does not establish a slowdown.

Every store open still builds the registries through the compatibility check.
The initialization and version measurements are not end-to-end workflow
measurements. Timing a common store-opening workflow matters because moving
work out of initialization need not remove it from that workflow.

## Example: Current workflow state replaces retained replay history

On October 25, [PR 1967](https://github.com/Sharper-Flow/concord/pull/1967)
removed retained released workflow definitions, pins, and event fold and replay
in favor of current state. The cited evidence supplies no comparable later
timing, so it does not establish a measured performance benefit from this
removal.

## Outcome and cost

The timing reports compare specific operations on one host; they do not measure
total engineering cost or accepted end-to-end results. Acceptance criteria and
who applied them, human effort, total cost and number of accepted results are
unknown.

## Uncertainty and follow-up

The PR author reported the measurements; independent reproduction and the
complete host environment are unknown. The public PR links were supplied as
checked on December 15, 2026 UTC; this record did not independently fetch them.
Revisit with comparable measurements of common workflows and current versions;
later registry or compatibility changes could invalidate the timing comparison.

## Derived lessons

No lesson is linked yet; cross-case synthesis is pending.
