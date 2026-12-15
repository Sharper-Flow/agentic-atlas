# Why we replaced our harnesses

The practical point: judge a harness by whether its reported state is what a
person can actually use to continue, verify or clean up work. Across Goost,
Advance and Concord, the recurring reported failures were gaps of that kind:
success replies that other views contradicted, recorded evidence that its
consumer could not resolve, and refusals or recovery paths that left the next
ordinary operation stuck. Three lessons state the transferable checks:
[give each fact one writer but track durability and effect separately](../lessons/one-writer-per-fact.md),
[make recovery leave the next ordinary operation usable](../lessons/recover-after-refusal.md),
and [let the transport, not the model, carry evidence identity](../lessons/transport-evidence-identity.md).

The history is not a succession of proven solutions. Each harness attempted to
make agent-assisted engineering more dependable; each also exposed work it
could not reliably finish or made harder. These are selected first-hand cases,
not a comparison of products or a complete history.

## From instructions to structured work

The owner recalls dissatisfaction with stock OpenCode, the Claude Code CLI and
specification tooling such as GitHub Spec Kit, and reluctance to trust a large
externally built harness. This is [the owner's motivation](../experiences/goost-to-advance.md#context),
not an assessment of third-party tools. A later proposal drew inspiration from
OpenSpec, a different tool from GitHub Spec Kit.

Goost tried to prevent agents from changing their own todos, drifting from scope
or finishing early by fixing agreed criteria. It also tried repairs in place:
for stale proposals, it added a [refactor command](../experiences/goost-to-advance.md#example-stale-proposals-prompted-a-refactor-command).
A [repetition guard](../experiences/goost-loop-guard.md#example-a-repetition-guard-gave-way-to-narrower-failure-tracking)
was intended to stop runaway output, but its removal commit reported interference
with Bash. The team kept narrower failure tracking instead; the evidence cannot
separate a bad detection idea from a faulty hook.

Advance proposals addressed formatting-sensitive parsing, concurrent edits and
implicit dependencies with a hybrid: structured JSON facts and explicit
relationships, a SQLite cache, and Markdown rationale for humans. This was a
reasonable response to both machine coordination and the awkwardness of prose
in pure JSON. The proposals and plugin scaffold show direction, not demonstrated
adoption or improved delivery. Nor did structure guarantee enforcement: an
Advance issue later [reported that priority and tags did not distinguish gate
behavior](../experiences/goost-to-advance.md#example-priority-and-tags-did-not-distinguish-gate-behavior).
That does not mean no requirements were enforced.

## From Advance's repair burden to Concord

Advance adopted Temporal workflows after [reported readiness checks](../experiences/advance-workflow-store.md#context)
covering replay and migration. Those checks made the choice plausible; they
did not cover every later operational condition. A worker became stale even
though an operator kept the target session open. A
[July 28 summary](../experiences/advance-workflow-store.md#action) reports that
routine reads had moved to disk projections, while recovery could still query
workflows. On August 1, a recovery path hung while querying the workflow it
needed to recover, and its fix read disk first; August 6 changes removed the
remaining Temporal read paths. The record does not establish that every
incident had the same cause or that those particular sessions recovered.

The [archive episode](../experiences/advance-archive-state.md#example-archive-success-conflicted-with-show-and-list)
made the cost concrete: archive reported success, but show and list disagreed.
Termination refused because the change was archived; worktree deletion refused
because it was not terminal. An [August 4 report](https://github.com/Sharper-Flow/Advance/issues/348#issuecomment-5180650883)
corrected the initial account: the default purge terminated all 49 still-running
workflows for archived changes while preserving their bundles. Ten archived,
open changes with no workflow could not be converged by either repair tool.
Separately, [operators faced ten overlapping repair tools](../experiences/advance-recovery-tools.md#example-operators-chose-among-overlapping-repair-tools);
the team replaced much of that sprawl, though deployment and reduced burden were
not established. A [cleanup decision](../experiences/advance-manual-cleanup.md#example-a-tidy-view-depended-on-repeated-human-cleanup)
found that a tidy view depended on repeated human work; it chose to park
inactive work, without proving implementation or savings.

[Concord's design began July 25, 2026](../experiences/advance-to-concord.md#context),
with a public bootstrap on August 7. The July 31 archive report postdates that
start, so it cannot explain it. Later, the [bootstrap postmortem](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/advance-postmortem.md#L14-L50)
interpreted archive and acknowledgement incidents as a reason for one durable
authority and disposable views. It also interpreted [unresolvable test IDs](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report)
as a reason to bind proof to its subject and producer. Those are structural
remedies proposed from the incidents, not independent confirmation or proof
that a successor fixed them. The postmortem and experience records describe
the same underlying reports, not separate replications. On October 8, an
[Advance commit recommended Concord as its successor](../experiences/advance-to-concord.md#outcome-and-cost);
that is a referral, not a record of blanket migration or of a definitive
transition trigger.

## Concord also needed repair and subtraction

Concord met a related identity problem: [three substantive
worker reports were rejected](../experiences/concord-report-identity.md#example-copied-identity-rejected-substantive-results)
because models copied opaque identifiers incorrectly. The adapter change took
identity from the dispatch packet instead. Tests passed, but the original three
results remained unaccepted and later acceptance rates are unknown.

A necessary authorization refusal [left a pending task replaying](../experiences/concord-refusal-replay.md#example-refusal-left-a-replayable-pending-task),
making a session unusable. A repair retained the refusal while clearing the
replay; a synthetic-provider probe passed on one OpenCode version, not every
environment. On October 30, Concord [removed its worker launcher](../experiences/concord-report-identity.md#uncertainty-and-follow-up)
after failed readback could strand finished work. The host took over delegation;
native Task output is not verification, and Concord retained separate review and
verification requirements while giving up mechanical producer attestation.
The dispatch-identity and refusal repairs therefore describe retired
interfaces, not current guarantees. Even durable acknowledgement needed repair: a
[checkpoint could fail after commit](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint),
and a remaining possible-effect gap was reported.

Simplification also has costs. Concord [consolidated resume reads](../experiences/concord-resume-context.md#example-one-resume-view-retires-overlapping-agent-reads),
then restored on-demand document visibility; the evidence does not establish
why or how often missing information mattered. An [instruction pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
prompted a revert and restoration after a rubric omission emerged. The combined
changes and small comparison establish neither a regression nor safety.

## What would change the conclusion?

Our inference, not a tested finding: repair suits a bounded mechanism whose
recovery, verification and side effects can be tested, as Concord's
report-identity and replay repairs attempted without proving blanket success.
Replacement becomes a candidate when keeping state and recovery trustworthy
crosses many boundaries, but these reports do not establish that replacement was
cheaper than a complete Advance repair.

The tests actually reported are narrow: project test suites, regression tests
reported to fail before their fixes, one synthetic-provider probe and one small
instruction pilot. No comparison between the harnesses was run. A fair one
would compare accepted results, human repair and cleanup time, failed attempts,
total cost and ability to recover under the same tasks and constraints. The
[open verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and [working hypotheses](../README.md#working-hypotheses) remain predictions to
test, not conclusions.

Scope: selected cases through [Goost](https://github.com/JRedeker/goost/commit/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05),
[Advance](https://github.com/Sharper-Flow/Advance/commit/c10573e6d3ad771159ea1872f5b477f3c06934a2)
and [Concord](https://github.com/Sharper-Flow/concord/commit/e18e7b6be0693652dbc08c572fcf4161bd92e61c),
with source summaries checked December 15, 2026 UTC. Project-authored reports
and owner recollection are direct but interested evidence; independent
reproduction, total effort and cost per accepted result are generally unknown.
Revisit with original outcomes, comparable independent evaluations or changed
revisions. Related topics: [orchestration](../TOPICS.md#orchestration),
[verification](../TOPICS.md#verification), and [state, concurrency and
recovery](../TOPICS.md#state-concurrency-and-recovery).
