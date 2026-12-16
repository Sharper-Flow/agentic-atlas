# Why we replaced our harnesses

What work did the [harness](../concepts/glossary.md#harness) leave to the person running it? [Goost](../concepts/glossary.md#goost-advance-and-concord) tried to keep
agents on task, but its apply command skipped the [operator](../concepts/glossary.md#operator)'s last check of the
success criteria. Advance gave work more structure, yet operators still
had to decide which status to believe and how to clean up finished work.
Concord set out to settle who owned each fact. It too could leave people
with finished work they could neither accept nor restart.

These cases suggest a [test for replacement](../lessons/replace-the-boundary.md#applying-the-lesson):
when fixing one command still leaves people reconciling the rest of the
system, reconsider how the system divides responsibility. They don't show
that either successor was the only way forward. A companion synthesis reads
the same history for [what the evolution selected for](what-the-harness-evolution-selected-for.md).

## Scope and currency

- Outcome measure: accepted results and operator repair and cleanup effort
  after harness replacement. No linked case compares those outcomes across
  replacements; shipped mechanisms and test passes are proxies.

## From instructions to structured work

The owner recalls dissatisfaction with stock [OpenCode](../concepts/glossary.md#opencode), the Claude Code CLI and
specification tooling such as GitHub Spec Kit, and reluctance to trust a large
externally built harness. This is [the owner's motivation](../experiences/goost-to-advance.md#context),
not an assessment of third-party tools. A later proposal drew inspiration from
OpenSpec, a different tool from GitHub Spec Kit.

Goost made success criteria immutable to prevent an agent finishing early by
rewriting its own to-do list; the record does not measure whether this worked.
But its apply command treated invocation as
approval of the generated criteria, and a later anti-loop rule required a tool
call immediately after displaying them. The authors wrote that users
[lost their last chance to verify the criteria](../experiences/goost-loop-guard.md#example-strict-apply-instructions-lost-human-confirmation)
before they became immutable. Goost restored confirmation. It also removed a
[repetition guard](../experiences/goost-loop-guard.md#example-a-repetition-guard-gave-way-to-narrower-failure-tracking)
after its hook reportedly interfered with Bash.

Goost added a [command to refresh stale proposals](../experiences/goost-to-advance.md#example-stale-proposals-prompted-a-refactor-command).
The [case for a different design](../experiences/goost-to-advance.md#choices-and-rationale)
went further: changes in formatting could break parsing, agents could edit
the same task list, and dependencies were implicit. Advance proposed JSON
for facts and relationships, a SQLite cache and Markdown for human rationale.
Recording a field didn't make anything act on it: an Advance issue later
[reported that priority and tags did not distinguish gate behavior](../experiences/goost-to-advance.md#example-priority-and-tags-did-not-distinguish-gate-behavior),
so a requirement marked optional was [enforced](../concepts/glossary.md#enforcement) like one marked mandatory.

## From Advance's repair burden to Concord

Advance adopted Temporal workflows after [readiness checks](../experiences/advance-workflow-store.md#context)
covering replay and migration. Yet [keeping a target session open](../experiences/advance-workflow-store.md#situation)
didn't keep its [worker](../concepts/glossary.md#worker) available. A
[July 28 summary](../experiences/advance-workflow-store.md#action) reports that
routine reads had moved to disk projections, while recovery could still query
workflows. On August 1, a recovery path hung while querying the workflow it
needed to recover. Advance changed that path to read disk first and eventually
[removed Temporal itself](../experiences/advance-workflow-store.md#outcome-and-cost).
That eliminated the need for a live worker, not the need to verify that
changes reached the right project.

The [archive episode](../experiences/advance-archive-state.md#example-archive-success-conflicted-with-show-and-list)
made the cost concrete: archive reported success, but show and list disagreed.
Termination refused because the change was archived; worktree deletion refused
because it was not terminal. An [August 4 report](https://github.com/Sharper-Flow/Advance/issues/348#issuecomment-5180650883)
corrected the initial account: the default purge terminated all 49 still-running
workflows for archived changes while preserving their bundles. Ten archived,
open changes had no workflow left to terminate. Neither tool could close them.

Some of the [operator's work](../lessons/count-operator-work.md) was easy to
see: choosing among [ten overlapping repair tools](../experiences/advance-recovery-tools.md#example-operators-chose-among-overlapping-repair-tools).
Some disappeared from the measurements. Advance initially rejected a way to
park inactive work because growth looked small. The team
[reversed that decision](../experiences/advance-manual-cleanup.md#example-a-tidy-view-depended-on-repeated-human-cleanup)
when it learned someone had cleaned up immediately before measurement.
The workaround had hidden the very cost the team was trying to assess.

[Concord's design began July 25, 2026](../experiences/advance-to-concord.md#context);
its public bootstrap was accepted on August 6 and authorized to run on August 7.
The July 31 archive report postdates that
start, so it cannot explain it. Later, the [bootstrap postmortem](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/advance-postmortem.md#L14-L50)
blamed competing writers, not the choice of workflow engine. It proposed
[one authoritative record](../lessons/one-writer-per-fact.md) and views
that could be rebuilt from it. When [a report couldn't resolve a test ID](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report),
the proposed remedy was to bind proof to what was tested and who tested it.
The postmortem interprets the same reports; it isn't independent confirmation.
On October 8, an
[Advance commit recommended Concord as its successor](../experiences/advance-to-concord.md#outcome-and-cost);
that is a referral, not a record of blanket migration or of a definitive
transition trigger.

## Concord also needed repair and subtraction

Concord met a related identity problem: [three substantive
worker reports were rejected](../experiences/concord-report-identity.md#example-copied-identity-rejected-substantive-results)
because models copied opaque identifiers incorrectly. The adapter change took
identity from the [dispatch packet instead](../lessons/transport-evidence-identity.md).
Tests passed, but the original three
results remained unaccepted and later acceptance rates are unknown.

A necessary authorization [refusal](../concepts/glossary.md#refusal) [left a pending task replaying](../experiences/concord-refusal-replay.md#example-refusal-left-a-replayable-pending-task),
making a session unusable. A repair retained the refusal while clearing the
replay; a synthetic-provider probe passed on one OpenCode version, not every
environment. On October 30, Concord [removed its worker launcher](../experiences/concord-report-identity.md#uncertainty-and-follow-up)
after failed readback could strand finished work. The [host](../concepts/glossary.md#host) took over [delegation](../concepts/glossary.md#delegation);
native Task output is not verification, and Concord retained separate review and
verification requirements while giving up mechanical producer attestation.
The dispatch-identity and refusal repairs therefore describe retired
interfaces, not current guarantees. Even durable acknowledgement needed repair: a
[checkpoint could fail after commit](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint),
and a remaining possible-effect gap was reported.

One warning came when an operator asked whether apparently separate failures
had a common cause. Concord counted [about 17 reports in four days](../experiences/concord-refusal-replay.md#example-a-stale-registry-blocked-its-own-recovery)
where unfinished work could neither proceed nor recover. The authors traced
the pattern to rules maintained separately in at least four places. Instead
of testing one more exception, [test the next ordinary action](../lessons/recover-after-refusal.md):
can a person discover and use the recovery path without bypassing the rule?

## What would change the conclusion?

None of these reports shows that replacing Advance cost less than repairing
it. Even a test can reward the wrong behavior: a [Concord pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
favored a baseline that ignored a screenshot requirement missing from the
rubric. To compare harnesses fairly, measure [accepted results](../concepts/glossary.md#accepted-result),
human repair and cleanup time, failed attempts,
total cost and ability to recover under the same tasks and constraints. The
[open verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and [working hypotheses](../README.md#working-hypotheses) remain predictions to
test, not conclusions.

Scope: selected cases through [Goost](https://github.com/JRedeker/goost/commit/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05),
[Advance](https://github.com/Sharper-Flow/Advance/commit/c10573e6d3ad771159ea1872f5b477f3c06934a2)
and [Concord](https://github.com/Sharper-Flow/concord/commit/e18e7b6be0693652dbc08c572fcf4161bd92e61c),
checked December 15, 2026 UTC. The public issue and pull request searches
returned no results for Goost, so its history here relies on Git commits,
code and proposals. The Advance and Concord cases also draw on selected
issues, comments and pull requests. Project-authored reports
and owner recollection are direct but interested evidence; independent
reproduction, total effort and [cost per accepted result](../concepts/glossary.md#cost-per-accepted-result) are generally unknown.
Revisit with original outcomes, comparable independent evaluations or changed
revisions. Related topics: [orchestration](../TOPICS.md#orchestration),
[verification](../TOPICS.md#verification), and [state, concurrency and
recovery](../TOPICS.md#state-concurrency-and-recovery).

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
