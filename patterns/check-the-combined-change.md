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

If a required check fails on the proposed landing state, hold the change
even if the cause is unknown. This also applies to a newly discovered
requirement. To test whether the changes interact, use the same check, base,
test inputs and environment for each change alone and for the combination.
Both changes must pass alone, and the combined-only failure must be
reproducible. A check that cannot run against one change alone is not a pass
for that change.

For example, suppose a page shows unescaped user names, and two parallel edits
each fix this in a different file. One edit HTML-escapes names where the
profile service stores them; the other escapes names where the page template
renders them. Either edit alone renders `Tom & Jerry` correctly and passes its
own tests, and the files merge cleanly. Together, the name is escaped twice and
the page shows `Tom &amp; Jerry`. A combined-state test that saves
`Tom & Jerry` through the service, renders the page and asserts the visible
text is `Tom & Jerry` fails on the landing state. Keep the raw name in storage,
escape it in the HTML template and rerun the check on the combined change.
If the same end-to-end check passes with either edit alone and consistently
fails with both under the same conditions, the result identifies an
interaction. If the check has only been run on the combination, the failure
still blocks acceptance but does not yet establish an interaction. This is a
hypothetical illustration, not a reported incident; neither edit's own tests
would catch it.

## Evidence and counterevidence

[Advance's secondary research summary](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration)
reports a human-developer study across nine open-source systems. The summary's
claim that a third of clean merges broke build or tests has an unclear
denominator: a breakdown of 5,355 merges in three systems gives 76% clean, 1%
build failures and 6% test failures. Methods and data were not independently
checked.

[Xia et al.](../library/xia-2026-passes-alone-fails-together.md#evaluation-setup)
counted interference as a test that passes with each patch alone but fails
on the merge, using the same combined test set in every condition. They
[corrected an earlier grader](../library/xia-2026-passes-alone-fails-together.md#grading-patches-on-different-test-sets-produced-false-interference)
that used different test sets and allowed agents' test edits, inflating
the apparent interference. They report interference in
[105 of 108 runs on constructed interface changes to Django helpers](../library/xia-2026-passes-alone-fails-together.md#constructed-interface-changes-on-real-django-helpers-caused-interference-in-97-of-runs),
versus [one in 834 runs on 417 mined, reviewed pull-request pairs](../library/xia-2026-passes-alone-fails-together.md#mined-reviewed-pull-request-pairs-showed-almost-no-interference).
The constructed rate does not estimate practice; review may hide collisions in the mined sample. Neither estimates interference
in unreviewed parallel agent work; independent reproduction is unknown.
Advance's [summary](../library/advance/execution/parallel-merging.md#semantic-interference-rates-cannot-be-transferred-between-samples)
reports the same study, not independent evidence. The
[parallel-merge synthesis](../syntheses/what-keeps-parallel-agent-work-correct-when-merged.md#agreement-and-conflict)
compares these findings with other work. They motivate checking interactions,
but do not establish this proposal's effectiveness or failure frequency.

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

Binding a result to its base, changes, order and test inputs does not show
that the requirements it checked are complete. In a
[simulated export amendment](../lessons/advance-scope-changes.md#observations-and-explanation),
checking revisions of the previously cited clauses misses a newly added email
opt-in clause. When the set of applicable requirements may have gained members,
query it again and compare the result with the earlier set; rerunning the same
check cannot find a requirement it never covered. The fresh query can also be
incomplete. Then decide which evidence the new requirement affects: a result
whose landing state, inputs and covered obligations are unchanged still proves
what it covered, and the new requirement needs its own check. The
[second walk of that case](../experiences/advance-checks-walkthrough-cases.md#4-amendment-during-export-work)
proposes retaining suitable work by recorded decision and re-gating it rather
than reverting it. These are paper walkthroughs, not observed runs; they do not
show that rediscovery works or how often scope changes are missed.

## Revisit triggers

Reconsider the mechanism and whether parallel work is worthwhile when comparable
end-to-end attempts report accepted results, missed interactions, total effort
and elapsed time against a sequential alternative. Revisit earlier if landing
semantics, test coverage or the cost of stale checks changes materially.
