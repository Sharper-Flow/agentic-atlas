# Check the combined change

Status: proposal

Topics: [Orchestration](../TOPICS.md#orchestration),
[Verification](../TOPICS.md#verification),
[State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Problem and context

Parallel edits can pass their own checks and apply without text conflicts while
changing a shared behavior incompatibly. This proposal applies when independent
work will land on a shared base and the interaction matters to acceptance. It
does not assume that parallel work is worthwhile or that a clean merge is safe.

## Mechanism

Construct the prospective landing state from the current base and the changes
in their intended order. Check the shared behavior on that state, alongside
the checks and review needed for each change. Bind the result to the exact
base, changes, order and relevant test inputs. If the base or order changes,
the old result no longer proves the new combination: construct and check the
new landing state before accepting it. A serialized, test-gated queue is one
possible implementation, not a prerequisite for this proposal.

For example, suppose a page shows unescaped user names, and two parallel edits
each fix this in a different file. One edit HTML-escapes names where the
profile service stores them; the other escapes names where the page template
renders them. Either edit alone renders `Tom & Jerry` correctly and passes its
own tests, and the files merge cleanly. Together, the name is escaped twice and
the page shows `Tom &amp; Jerry`. A combined-state test that saves
`Tom & Jerry` through the service, renders the page and asserts the visible
text is `Tom & Jerry` fails on the landing state. Keep the raw name in storage,
escape it in the HTML template and rerun the check on the combined change.
This is a hypothetical illustration, not a reported incident; neither edit's
own tests would catch it.

## Evidence and counterevidence

[Advance's secondary research summary](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration)
reports a human-developer study across nine open-source systems. The summary's
claim that a third of clean merges broke build or tests has an unclear
denominator: a breakdown of 5,355 merges in three systems gives 76% clean, 1%
build failures and 6% test failures. Methods and data were not independently
checked.

The same [summary of semantic interference](../library/advance/execution/parallel-merging.md#semantic-interference-rates-cannot-be-transferred-between-samples)
reports 105 of 108 runs with interference in constructed tasks on 12 Django
helpers, versus one event in 834 runs on 417 mined Django pull-request pairs.
The constructed sample does not estimate practice; review may hide collisions
in the mined sample. Neither measures unreviewed parallel agent work, so neither
is an agent failure rate. Independent reproduction is unknown. These
secondhand reports motivate checking interactions; they do not establish this
proposal's effectiveness or frequency of failures.

[Advance's bounded-authority and promotion design](../experiences/advance-agreements.md#example-bounded-authority-and-promotion)
accepted a provisional direction for verified increments in a serialized,
test-gated queue. That is design evidence, not a working system or an Atlas
decision. The [parallel-work design](../experiences/advance-execution-design.md#parallel-work-and-integration)
distinguishes isolation, resource ownership and integration; this proposal
extends its combined-state check with a concrete example.

## Alternatives

For a small batch, one writer can integrate edits sequentially and run the
shared behavior check after each integration. This avoids queue machinery and
may be cheaper when parallelism saves little. It still needs a check against
the actual landing state. The [writer-strategy synthesis](../syntheses/advance-delegation-and-verification.md)
reports no matched comparison of parallel writers against one writer with
parallel readers or reviewers; it does not establish which route wins here.
The open question
[When does delegation or reduced peak context reduce cost per accepted change?](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change)
asks for that comparison.

## Trade-offs and cost per accepted result

Combined checks add integration, compute, waiting, diagnosis and rework.
Parallel execution may reduce elapsed time but can add coordination and stale
checks. Compare alternatives through acceptance: include all attempts, failed
checks, retries, review, human effort, integration and acceptance, not just
individual passing tests. Record who accepts the result and the criteria;
passing a test is not acceptance. No operational attempt, acceptance, effort or
total cost is established by the cited design. Cost per accepted result is
therefore unknown.

## Failure modes and boundaries

A combined check misses interactions outside its coverage, including changed
data, configuration, permissions or external effects. A green result is not
proof of correctness. A stale base, changed order, altered test inputs or a
landing state different from the tested state invalidates the evidence; a
failed integration needs diagnosis and repair, not a waived result. The
[current-basis design](../experiences/advance-execution-design.md#piece-contracts-and-current-basis)
discusses broader stale-input limits; it too is a proposal. Checks alone do not
resolve conflicting requirements or grant authority to land a change.

In the [simulated export amendment](../lessons/advance-scope-changes.md#observations-and-explanation),
previously cited clauses and work files can remain unchanged while a new email
opt-in requirement applies. Discover applicable requirements again when
membership may have changed; rerunning the same check alone cannot discover a
missing requirement.
Assess which evidence the new scope affects and retain proof whose subject,
inputs and obligations remain applicable. This paper example does not establish
runtime behavior or require blanket invalidation.

## Revisit triggers

Reconsider the mechanism and whether parallel work is worthwhile when comparable
end-to-end attempts report accepted results, missed interactions, total effort
and elapsed time against a sequential alternative. Revisit earlier if landing
semantics, test coverage or the cost of stale checks changes materially.
