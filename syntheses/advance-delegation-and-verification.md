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
would count accepted results against all attempts but was not run. Neither
establishes a saving.

Independent checking can expose faults the builder's checks missed, but a
separate checker is not automatically correct or independent of the same
requirements and evidence. In one small seeded-fault study, which Advance
summarized twice, a fresh-context verifier
[found more faults](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
than the builder's own tests. The gain concentrated in a few faults and
services. The study used another provider's model only as a weaker
**replacement** verifier, never as an addition, and its release gate blocked
correct programs at a high rate. Advance's
[later correction](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence),
a re-read of the same study rather than a second one, concludes that the study
cannot separate context independence from model independence.
An escalation path must distinguish a repairable failure from an ambiguous
requirement or protected owner decision. The path below is a proposal, not a
demonstrated Advance process.

Topics: [Context](../TOPICS.md#context),
[Orchestration](../TOPICS.md#orchestration),
[Verification](../TOPICS.md#verification), and
[Cost and models](../TOPICS.md#cost-and-models).

## Scope and currency

Last checked: 2026-12-17. Advance v2 is a December 2026 theoretical design,
not an implemented harness or an accepted engineering outcome. The external
studies include primary records and research summaries, with varying models, tasks
and budgets. Some summaries have incomplete access to primary methods. Independent reproduction is
unknown. Revisit with primary-source checks, a new model or harness, or matched
end-to-end results. The [architecture case](../experiences/advance-architecture-design.md#context-and-evidence)
documents the pilot boundary and outcome uncertainty.

- Outcome measure: total cost per accepted change and faults caught by
  independent checking. The seeded-fault study measures detected faults in
  small services; the construction probe counts request characters, not cost
  per accepted change, which no linked evidence measures. A single reviewer
  rated patches merge-ready in one small vendor-authored benchmark; that is
  not actual acceptance.

## Sources, dependencies and competing evidence

The [feedback and acceptance synthesis](feedback-and-acceptance.md) separates
repair feedback from proof of acceptance, mostly from studies Atlas checked
in their originals. Its OpenCode hook result comes from a Charcoal run; that
run and Advance's [source reading of the same hook](../library/advance/harness/comparison.md#tool-hooks-do-not-establish-process-isolation)
are separate works with different methods and versions; neither reproduces the
other. Some Advance records cited here, such as the ImpossibleBench accounts
below, report the same studies as Charcoal chapters; those reports are not
independent evidence.

**Relations to other syntheses.** The request-size probe **supports** the
[repository-context synthesis's cost limitation](do-repository-context-files-help-coding-agents.md#agreement-and-conflict):
the [omp probe](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters)
counts constructed first-request characters without running a task, whereas
Gloaguen et al. report inference dollars per benchmark instance and Meta
reports tokens and tool calls on six tasks. None measures total cost per
accepted change; the different units and interventions do not establish a
contradiction or a saving.

The seeded-fault comparison **qualifies** the
[review-placement synthesis's account of reviewer independence](review-placement.md#interpretation-and-limits):
Advance's [correction](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence)
reports a same-model, fresh-context verifier with execution finding more seeded
faults than builder tests, but the weaker other-provider model was a replacement,
not an added verifier. This does not isolate model from context or establish
where review should sit. The two Advance reports summarize one study, not two
independent confirmations.

Xiang et al.'s [static-review experiment](../library/code-review/xiang-2026-cross-model-code-review.md#static-review-effects-differed-by-writer-and-reviewer-on-livecodebench)
**supports** the [review-placement synthesis's model-specific account](review-placement.md#best-supported-answer):
on 116 contest tasks, same-model
review improved Codex drafts but left Claude drafts unchanged, while cross-model
Claude review improved Codex drafts and [cross-model Codex review](../concepts/glossary.md#cross-model-review) reduced Claude
drafts' pass rate against their respective solo baselines. The direct comparison
between cross-model orderings was not significant after adjustment. Xiang's
reviewers could not execute tests, and hidden-test pass rates on final programs
are not seeded-fault detection or human acceptance; the studies do not directly
compare the value of context and provider independence. The review-placement
synthesis cites the same Xiang study, not an independent reproduction.

**Request size.** The [omp case](../experiences/advance-harness-baseline.md#observed-consequence)
and [baseline record](../library/advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters)
describe one probe on omp 19.4.11, not two replications: 31,531 constructed
characters with default tools versus 17,336 with four tools, without provider
calls or task acceptance. The [first-request report](../library/advance/harness/first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture)
gives the same default by the same authors and method. A 1,200-character
placeholder prompt cut the total to 7,587 but replaces generated blocks that a
real prompt may need. In a separate
[extension probe](../library/advance/harness/package-audit.md#loading-an-extension-did-not-demonstrate-its-task-value)
on omp 19.5.1, four of nine extension packages failed to load, and one that
loaded added 4,723 prompt characters; no package ran a task. The configurations differ, so
they establish no net cost comparison.

**Plans and delegation.** The [dynamic orchestration survey](../library/advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
reports that a deterministic executor raised success on declared plans in
benchmark settings, partly by spending more execution budget, while models'
own choice of planning mode was no better than a task-blind default. On mixed
benchmark queries, per-query generated workflows scored higher than ADAS,
which also searches workflows, at higher reported cost (about $35 against $15,
and $271 against $25). With a small model, AFlow's fixed workflow scored 65.4%
against 51.0% for per-query generation. The
[primary study record](../library/orchestration/cheng-2026-oopmas.md#per-query-generated-workflows-scored-higher-than-fixed-per-benchmark-workflows-on-mixed-queries-at-higher-cost)
does not describe a held-out split, and its AFlow results are not reconciled
across the model comparison and main table. These benchmark scores do not
measure accepted engineering changes. Executing a route and choosing one are
different problems.
Two further reports qualify delegation as a default. The
[budget survey](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents)
relays Tran and Kiela's finding that single agents matched or beat
multi-agent systems at equal thinking-token budgets on two reasoning
benchmarks. It also relays SAIGE, which spawns a subagent only at a narrow
dependency boundary: it used about the same tokens as a single agent, beat it
on two of four benchmarks and trailed on Terminal Bench 2.1 (75.50 against
76.71). A [press account of an Anthropic audit](../library/advance/briefs/decision-ready-evidence.md#forcing-review-or-a-specialist-subagent-raised-cost-in-a-planted-pattern-audit)
of a support-desk agent reports about 55% extra cost from forcing a specialist
subagent and 89% from reviewing every tool call. Neither measures accepted
engineering changes, and Anthropic called the planted results illustrative.

The [Yuan primary study](../library/yuan-2026-when-to-use-subagents.md#task-dependency-structure-conditions-the-delegation-comparison)
and the Advance brief report the same SAIGE experiments, not two studies.
The primary study's two-model results and ablations qualify the summary:
the summary's two-of-four count matches GPT-5.6 Luna, but its Terminal Bench
scores come from DeepSeek, where SAIGE beat the single agent on three of four
benchmarks. The task's predicted dependency boundaries matter, and input and
output tokens do not establish monetary cost. Four agents and depth one were pilot-selected,
not a general optimum.

In a separate [eight-task comparison](../library/dillon-2026-context-augmented-code-generation.md#a-higher-merge-ready-count-lowered-reported-api-cost-per-merge-ready-task),
one reviewer rated 2 versus 8 tasks merge-ready, producing $2.07 versus
$0.66 reported API cost per merge-ready task despite higher total spend. Retrieval,
specification, consultations and timeouts differ together; no actual merge,
human review cost or accepted-change cost is established.

**Parallel writers.** The
[writer-strategy survey](../library/advance/briefs/source-verification.md#a-matched-writer-strategy-comparison-remains-missing)
found no matched comparison of parallel writers against one writer with
parallel readers or reviewers. On Sonnet models it reports CAID's worktrees
with a test-gated merge beating a single agent (59.1 against 53.1 on
Commit0-Lite; 63.3 against 57.2 on PaperBench), and STORM's shared workspace
beating worktrees on weighted Commit0-Lite (46.2 against 24.6) with the worst
PaperBench time efficiency. A
[later summary read](../library/advance/governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence)
finds the gains model-dependent: CAID's headline gains came from MiniMax 2.5,
STORM fell below a single agent on DeepSeek V4 Pro (63.2 against 65.2), and
plain worktrees fell below a single agent on Qwen (57.4 against 75.3) and
DeepSeek (44.0 against 65.2). Neither paper reports run-level variance, and
none of these benchmarks measures professional code edits.

**Serving costs.** The [stopping survey](../library/advance/briefs/budgets-and-stopping.md#stopping-savings-depend-on-the-serving-regime)
reports that one learned stopping policy saved 32.2% of tokens with KV-cache
forking but cost 120.9% extra under repeated black-box prefilling. Serving
details can reverse a cost claim; those math, science and knowledge
benchmarks are not engineering changes.

**Checking.** The [seeded-fault study](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider),
*Who Verifies the Builder?*, seeded 46 faults into three small Python
services. The builder's tests detected 85.1%, a same-model two-phase verifier
95.4%, and the same verifier on the other provider's model 85.1%. Only 12
faults were informative. Advance's two accounts place the effect differently:
the first report in one service, the later note in one third-party service
plus the authors' own, with none for the Loans service. A
[primary-source read](../library/verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests)
supports the later account. The reports also describe the harness bug
differently; the primary-source read says it affected 282 of the 323 tests
counted as invalid, not 282 of all 323 verifier tests. On raw evidence the
release gate blocked a correct program
in 14 of 15 two-phase verifier units, against none for builder-only checking,
mostly because of the harness defect. A fresh-context checker can over-reject;
false blocks need measuring
alongside detection
([correction note](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L58-L62)).
The [model-judge survey](../library/advance/briefs/decision-ready-evidence.md#a-richer-judging-prompt-can-move-false-rejection-in-the-wrong-direction)
reports that a richer prompt cut GPT-4o's false acceptance to about zero but
raised its false rejection of correct code from 26–36% to 73–88%. Running the
code against tests cut false rejection from 55% to 16% and from 69% to 29%.
Tests also have coverage limits.

Protecting tests trades off too. Two Advance reads of ImpossibleBench,
whose tests contradict the specification by design,
[report](../library/advance/execution/verification.md#hidden-tests-trade-off-benchmark-cheating-and-legitimate-performance)
that hiding tests nearly eliminated cheating but hurt legitimate performance,
and that read-only tests blocked test edits but
[not special-casing](../library/advance/governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence).
The [threat-model record](../library/advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
reuses the later read; it is not a third read.
Transfer to ordinary development is limited. The
[parallel integration survey](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration)
reports that textually clean merges broke builds or tests in a study of human
developers; its "a third" share has an unclear denominator. This supports
checking the combined state, not an agent failure rate. Shared requirements,
stale evidence and hidden dependencies remain possible common failures, as
the [independent-acceptance hypothesis](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers)
warns.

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

For each arm, record the [largest actual provider request](../concepts/glossary.md#peak-request-context) separately from total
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
checks themselves need validation. Its cost measure does not name human effort
separately. Compare checker contexts and models while controlling capability
and budget. Test escalation with known ambiguities, unavailable owners and
stale evidence, not only seeded code faults.

These comparisons could show that a leaner or delegated route saves money at
equivalent accepted quality, or that its omissions and overhead erase the
saving. A checker that shares the wrong specification can confidently approve
the wrong change; human adjudication can also be wrong and needs an explicit
record of its basis. See the open
[cost question](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change)
and [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated).

## Revisions

- 2026-12-17: added the Yuan primary study and the separate Brief
  merge-readiness comparison; distinguished both from accepted changes.
- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: Compared the repository-context and review-placement syntheses
  with the request-size probe, Xiang's same- and cross-model results, and
  Advance's corrected provider-verifier account; retained their differing
  measures and study limits. Noted that the threat-model record's
  ImpossibleBench account reuses Advance's round-eight read. Updated the
  description of the feedback and acceptance synthesis after it moved to
  original-source records.
- 2026-12-14: Aligned claims with the revised records. Added the seeded-fault
  study's figures and Advance's two differing accounts of where its effect
  fell and of the harness bug; the per-model CAID, STORM and worktree
  reversals; the four failed extension loads; ImpossibleBench's
  protected-test trade-off; and the unclear merge-failure denominator.
  Named the delegation studies, corrected the planning-mode result to "no
  better than" a task-blind default, and replaced the unsupported shared-study
  claim about the feedback synthesis with the OpenCode hook relation.
- 2026-12-14: Linked the Charcoal-based synthesis and noted shared studies.
- 2026-12-14: Initial comparison of the pinned Advance records and their
  stated evidence boundaries; no operational decision is implied. The
  provider-verifier result follows Advance's later correction (replacement,
  not addition; capability-confounded; high false blocks), not its earlier
  "added nothing" summary.
