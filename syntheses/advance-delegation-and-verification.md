# When do delegation and independent checking improve an accepted change?

## Best-supported answer

Delegation or a smaller peak request reduces cost per accepted change only if
the total cost of **all** attempts divided by accepted changes is lower than
the comparable baseline. Selection, coordination, repeated context, checking,
repair and human effort all count; a higher acceptance rate can offset higher
total cost. This is an accounting condition, not a demonstrated Advance result. The
[omp construction probe](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters)
reduced characters without running a task; the
[proposed evaluation](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts)
would measure accepted results but was not run. Neither establishes a saving.

Independent checking can expose faults the builder's checks missed, but a
separate checker is not automatically correct or independent of the same
requirements and evidence. The
[seeded-fault study summary](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
reports more faults found with fresh-context verification than builder-authored
tests. The gains concentrated in a few faults and in one or two of three
services, depending on which Advance summary is read. The study
used another provider's model only as a **replacement** verifier, never as an
addition; that replacement detected fewer faults, but it was also the weaker
model, so provider and capability are confounded. The two-phase verifier's
release gate also blocked correct programs at a high rate. Advance's
[later correction](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence)
of its own earlier summary, not a second study, establishes this reading:
the study cannot separate context independence from model independence.
An escalation path must distinguish a repairable failure from an ambiguous
requirement or protected owner decision. The path below is a proposal, not a
demonstrated Advance process.

Topics: [Context](../TOPICS.md#context),
[Orchestration](../TOPICS.md#orchestration),
[Verification](../TOPICS.md#verification), and
[Cost and models](../TOPICS.md#cost-and-models).

## Scope and currency

Last checked: 2026-12-14. Advance v2 is a December 2026 theoretical design,
not an implemented harness or an accepted engineering outcome. The external
studies are reported through research summaries, with varying models, tasks,
budgets and incomplete access to primary methods. Independent reproduction is
unknown. Revisit with primary-source checks, a new model or harness, or matched
end-to-end results. The [architecture case](../experiences/advance-architecture-design.md#context-and-evidence)
documents the pilot boundary and outcome uncertainty.

## Sources, dependencies and competing evidence

The [feedback and acceptance synthesis](feedback-and-acceptance.md) separates
repair feedback from proof of acceptance. It draws on Charcoal's accounts,
some of which describe the same studies as records in the Advance collection; those
reports are not independent evidence.

The [omp case](../experiences/advance-harness-baseline.md#observed-consequence)
and [baseline record](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters)
describe the same probe, not two replications: 31,531 constructed characters
with default tools versus 17,336 with four tools, without provider calls or
task acceptance. A shorter placeholder prompt reduced characters further but
may omit necessary rules. In contrast, an
[extension probe](../library/advance/harness/package-audit.md#loading-an-extension-did-not-demonstrate-its-task-value)
found an extension added prompt characters and another failed to load; it did
not test their task value. These different configurations do not establish a
net cost comparison.

The [dynamic orchestration survey](../library/advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
reports improved execution of declared plans in benchmark settings, while
model selection of planning mode often failed to beat a task-blind default;
generated workflows cost more and a smaller model lost to a fixed scaffold.
These results pull in different directions but do not contradict each other:
execution and route selection differ, and some gains used extra budget.
Two further reports qualify delegation as a default. The
[budget survey](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents)
relays that single agents matched or beat multi-agent systems at equal
thinking-token budgets on two reasoning benchmarks, and that a subagent
spawned only at a narrow dependency boundary used about the same tokens,
beat a single agent on two of four benchmarks and trailed on another. A
[vendor-reported audit](../library/advance/briefs/decision-ready-evidence.md#forcing-review-or-a-specialist-subagent-raised-cost-in-a-planted-pattern-audit)
of a support-desk agent attributes 55% extra cost to forcing a specialist
subagent and 89% to reviewing every tool call. Neither measures accepted
engineering changes, and the audit's planted results are illustrative. The
[writer-strategy survey](../library/advance/briefs/source-verification.md#a-matched-writer-strategy-comparison-remains-missing)
found no matched comparison of parallel writers against one writer with
parallel readers or reviewers. Its reported worst time efficiency for one
shared-workspace arm on PaperBench is not a result for professional code edits.
A [later summary read](../library/advance/governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence)
found the parallel arms' gains model- and repository-dependent, with an
opposite result on another model.
The [stopping survey](../library/advance/briefs/budgets-and-stopping.md#stopping-savings-depend-on-the-serving-regime)
also reports savings under cache forking but extra cost under repeated
black-box prefilling for a reasoning study. Serving details can reverse a cost
claim; those tasks are not engineering changes.

For checking, the [seeded-fault study](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
is narrow and confounded by capability, concentrated faults and a harness bug.
On raw evidence its release gate blocked a correct program in 14 of 15
two-phase verifier units, against none for builder-only checking, so a fresh-context
checker can over-reject; false blocks need measuring alongside detection
([correction note](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L58-L62)). The
[model-judge survey](../library/advance/briefs/decision-ready-evidence.md#a-richer-judging-prompt-can-move-false-rejection-in-the-wrong-direction)
reports that a richer prompt reduced false acceptance but increased false
rejection for one judge; tests reduced false rejection in two settings. Tests
also have coverage limits. The
[parallel integration survey](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration)
reports clean text merges that broke builds or tests in a human-developer study;
this supports checking combined state, not an agent failure rate. Shared
requirements, stale evidence and hidden dependencies remain possible common
failures, as the [independent-acceptance hypothesis](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers)
explicitly warns.

## Worked example: a scoped change with an ambiguous rule

This is a **hypothetical** change, not a reported Advance run. A team needs a
multi-file API change. Compare one builder with parallel readers and an
independent checker against parallel builders with the same acceptance
criteria. The task owner supplies the intended behavior and mandatory
constraints; the proposed brief gives each worker a bounded assignment and
current applicable rules. A fresh-context checker receives the change and
criteria, rather than accepting the builder's self-report. The
[Advance architecture](../experiences/advance-architecture-design.md#components-stores-and-boundaries)
proposed version-bound evidence and a separate verifier, not a proven
implementation.

Suppose a checker finds a failing boundary test: return the failure and its
version to the builder for repair, then check again. If the test passes but two
workers interpret an owner-controlled compatibility rule differently, park
the dependent change and escalate the competing interpretations and evidence
to the owner; do not let the checker choose the intent. Independent
engineering-plan defects can instead return to the responsible architect.
This routing is an inference from the
[proposed act points](../experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points)
and [bounded authority design](../experiences/advance-agreements.md#example-bounded-authority-and-promotion),
not a measured escalation success.

Once repaired, check the prospective combined state and bind evidence to the
actual candidate, not just each worker's earlier branch. A clean merge may
still fail integration. A passing suite may still miss a missing applicable
rule: a manifest can match an incomplete computed set, as the
[architecture join analysis](../experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points)
notes. Hidden tests also need protection; the
[agreement history](../experiences/advance-agreements.md#later-answers-and-working-proposals)
does not show that hooks alone protect them. If the owner cannot resolve the
ambiguity or checking cannot establish the candidate's basis, do not count an
accepted change.

For each arm, record the largest actual provider request separately from total
input and output, model and serving cost, investigator and checker calls,
coordination, integration, retries, rejected attempts, elapsed time and human
effort. Apply the same independent acceptance criteria, including constraint
and protected-test checks, and count accepted changes and all attempts. Divide
total cost by accepted changes only when at least one is accepted. Report
total cost and zero accepted if all attempts failed acceptance. If nobody
assessed the changes, acceptance is unknown. A lower peak can coexist with higher total
cost or more omissions; faster parallel work can cost more or require rework.
No numeric outcome is inferred for this illustration.

## What would change the answer?

Use matched representative tasks and equivalent budgets to compare a single
loop, one writer with parallel readers, and parallel writers; retain failed
attempts and measure actual provider requests, serving costs and human review.
Use independently established applicable-rule sets, hidden tests protected
from builders, and blinded human adjudication of false acceptance and false
rejection. Measure missed or stale constraints, changed requirements and
cross-branch interference as well as accepted outcomes. The
[seeded evaluation design](../library/advance/briefs/seeded-constraint-evaluation.md#a-rule-being-delivered-and-a-rule-being-obeyed-are-different-measurements)
proposes separating rule delivery from obedience; it is unrun, and mechanical
checks themselves need validation. Compare checker contexts and models while
controlling capability and budget. Test escalation with known ambiguities,
unavailable owners and stale evidence, not only seeded code faults.

These comparisons could show that a leaner or delegated route saves money at
equivalent accepted quality, or that its omissions and overhead erase the
saving. A checker that shares the wrong specification can confidently approve
the wrong change; human adjudication can also be wrong and needs an explicit
record of its basis. See the open
[cost question](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change)
and [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated).

## Revisions

- 2026-12-14: Linked the Charcoal-based synthesis and noted shared studies.
- 2026-12-14: Initial comparison of the pinned Advance records and their
  stated evidence boundaries; no operational decision is implied. The
  provider-verifier result follows Advance's later correction (replacement,
  not addition; capability-confounded; high false blocks), not its earlier
  "added nothing" summary.
