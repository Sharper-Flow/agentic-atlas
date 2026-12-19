# State, concurrency and recovery

[Subject map](../TOPICS.md#state-concurrency-and-recovery) — How does work persist, run in parallel and resume?

For an uncertain write, compare the [MCP 2026-07-28 error contract](../library/mcp-2026-07-28.md#error-channels-and-additional-input-results-have-different-meanings) with the [recovery proposal](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry). The [2025-11-25 contract](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors) remains relevant to older deployments. Neither contract's error channels establish whether a failed write took effect. The proposal, not an observed result, distinguishes a retained key for replay from receiver fencing of stale workers; even an accurate absence can precede a late commit.

Terms: [Effect](../concepts/glossary.md#effect) · [Refusal](../concepts/glossary.md#refusal) · [Working state](../concepts/glossary.md#working-state) · [Evidence identity](../concepts/glossary.md#evidence-identity) · [Worker](../concepts/glossary.md#worker) · [Workflow](../concepts/glossary.md#workflow) · [Handoff](../concepts/glossary.md#handoff) · [Context reset](../concepts/glossary.md#context-reset) · [Same-state restart](../concepts/glossary.md#same-state-restart) · [Effect receipt](../concepts/glossary.md#effect-receipt) · [Merge interference](../concepts/glossary.md#merge-interference) · [Concurrency](../concepts/glossary.md#concurrency)

## Preserve and coordinate state

- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md) compares what runs recover with what summaries actually contain.
- [Multi-agent failures: handoffs, stopping and verification](../library/charcoal/18-multi-agent-failures.md)
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md)
- [GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md) coordinates a manager and fresh-context workers only through a plan, task list, notes and solution on disk.
- First-hand cases: [workflow store](../experiences/advance-workflow-store.md), [archive state disagreement](../experiences/advance-archive-state.md), [parallel migration](../experiences/concord-parallel-migration.md), [Advance to Concord](../experiences/advance-to-concord.md).
- [OpenSpec's archive incident](../library/openspec-2025-archive-overwrite.md#archiving-concurrent-changes-replaced-earlier-scenarios): the commit author reports scenario loss while archiving concurrent changes and describes manual restoration. Current behavior and incident frequency are unknown.
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [one writer per fact](../lessons/one-writer-per-fact.md).
- Lesson: [write each handoff from the record, not from the last handoff](../lessons/write-handoffs-from-the-record.md).
- Proposal: [check the combined change](../patterns/check-the-combined-change.md) on the prospective landing state.
- Anti-pattern: [overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md).
- Vendor rationale: [why OpenCode made the shared service the default](../library/opencode-2-0-announcement.md#make-the-shared-service-the-default) and [why the host replays plugin changes](../library/opencode-reloaded.md#rebuild-registries-by-replaying-registered-changes).
- [Beads](../library/beads.md) documents Dolt storage and distinct local and distributed concurrency boundaries.
- [Oh My Pi](../library/oh-my-pi.md) documents model-curated project memory; its effect is untested.
- A [research note on staleness](../library/advance/governance/promotion-and-staleness.md) distinguishes undoing authority from invalidating dependent work; its proposed invalidation mechanisms are untested.
- An Advance [research report](../library/advance/execution/piece-contracts.md) describes how a newly applicable rule can be absent from a prior read set. Its proposed agent-harness controls are untested analogies.
- The [scope-change lesson](../lessons/advance-scope-changes.md) draws a design-review caution from paper walkthroughs, not a measured failure rate.
- Concord report: [Mechanism hardening](../library/concord/mechanism-hardening.md) compares authority, storage concurrency and checkpoint boundaries across durable-execution and agent-state systems.
- Concord's [parallel-work provenance proposal](../library/concord/expedited-parallel-work.md#provenance-need-not-imply-blocking-or-decomposition) distinguishes a non-blocking origin link from a dependency; its effect was not measured.
- Concord report: [Impact propagation](../library/concord/impact-propagation.md) separates keyed notices from acknowledgment and freshness checks.
- Concord report: [Workflow composition](../library/concord/workflow-composition.md) compares independent recovery with parent/child execution.
- First-hand case: [parallel sessions moved cost onto one machine](../experiences/host-parallel-load.md), adding maintenance latency to the [host tuning case](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- First-hand case: [deployed was not the same as in effect](../experiences/host-unverified-effects.md), including nightly maintenance that kept failing while about 210 GB accumulated.

## Integrate parallel work

Start with the [synthesis on keeping parallel agent work correct when merged](../syntheses/what-keeps-parallel-agent-work-correct-when-merged.md)
and the [batch intake](../inbox/2026-12-state-concurrency-recovery-batch-1.md).

- [Merge interference](../concepts/glossary.md#merge-interference): [Passes Alone, Fails Together](../library/xia-2026-passes-alone-fails-together.md): constructed interface changes failed together after clean merges in 105 of 108 runs; reviewed history showed almost none.
- [MergeGym lineage](../library/subramanian-2026-mergegym-lineage.md): nearly half of sampled textual conflicts came from pull requests with disjoint authored files.
- [NP-Bench](../library/muku-2026-np-bench-coordination-planner.md): exact contract changes given up front recovered a breaking change; disjoint scopes removed conflicts in simulation.
- [CAID](../library/geng-2026-caid-asynchronous-swe-agents.md): separate worktrees beat a shared workspace, at higher cost than one agent.
- An Advance [parallel-merging survey](../library/advance/execution/parallel-merging.md) describes clean merges that break builds or tests; its reported share has an unclear denominator and is not an agent failure rate.
- Source reading: [Gas Town's merge queue](../library/the-landscape/gastown-2026-source-reading.md) is documented as batch-then-bisect, but at the pinned commit branches merge one at a time.
- Advance's [agreement history](../experiences/advance-agreements.md#example-bounded-authority-and-promotion) records a serialized, test-gated merge direction, not evidence of an implemented queue.
- The [architecture design history](../experiences/advance-architecture-design.md#enforcement-and-parallel-integration) separates workspace isolation, integration and enforcement; it reports no measured comparison of the parallel-work model.
- The [recovery and merge questions](../experiences/advance-questions.md#decision-id-retrieval-crosswalk) preserve a design-time crosswalk, not current operational results.

## What a summary keeps

- [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md): work kept on disk survives compaction; rules stated only in conversation erode with each compaction.
- [Snapcompact](../library/boluk-2026-snapcompact.md#summary-based-compaction-scored-far-below-a-text-bitmap-for-three-of-four-models-in-an-extractive-qa-test): in the omp maintainer's extractive QA test, model-written compaction summaries scored lower answer F1 than history rendered as text images for three of four models; unreproduced, and answer F1 is not task outcome.

## Restart with a fresh context

- [Context resets synthesis](../syntheses/do-context-resets-help-long-running-agents.md): what a reset keeps (workspace, notes, best result) and what the evidence does not yet show.
- [Reset timing and carry-over question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over).
- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) and [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) restart from the best candidate or the workspace on graded tasks.
- Vendor guidance: [Anthropic on compaction and external notes](../library/rajasekaran-2025-effective-context-engineering.md).

## Recover after interruption or refusal

- [Wu et al.](../library/verification/wu-2026-safe-to-resume.md#a-restored-checkpoint-can-preserve-a-result-while-its-dependencies-differ) examine rollback where external effects persist or dependencies change despite restored results; selected benchmark hazards do not measure incident prevalence.
- The [tool-result and effect question](../questions/questions.md#how-often-do-tool-results-disagree-with-effects-in-real-runs) asks for real-run evidence, including delayed effects.
- Can a guard refuse its own recovery route? [Letting a guard block its own recovery](../anti-patterns/letting-a-guard-block-its-own-recovery.md) compares reported dead ends; their prevalence is unknown.
- [Interruption timing](../library/human-supervision/bailey-iqbal-interruption-timing.md) reports shorter resumption lag at previously identified low-workload boundaries in prescribed tasks.
- [Handoff Debt](../library/kc-budathoki-2026-handoff-debt.md) measures what a successor coding agent rediscovers when it takes over an interrupted task.
- First-hand cases: [overlapping recovery tools](../experiences/advance-recovery-tools.md), [refusals that blocked recovery](../experiences/concord-refusal-replay.md), [post-commit checkpoint](../experiences/concord-durable-acknowledgement.md).
- Lesson: [recover after refusal](../lessons/recover-after-refusal.md).
- SQLite documents [reader-blocked WAL checkpoints](../library/sqlite-wal.md#a-reader-can-prevent-wal-checkpoint-completion-and-reset), the mechanism behind the post-commit checkpoint case.
- Advance's [recovery research](../library/advance/execution/recovery.md) summarizes receiver deduplication and fencing; applying these mechanisms to an agent harness was an untested inference.
- The [recovery design history](../experiences/advance-execution-design.md#recovery-and-effect-uncertainty) distinguishes uncertain external effects from confirmed failures. Its recovery drills were proposed, not run.
- A [crash-and-resume walkthrough](../experiences/advance-checks-walkthrough-cases.md#13-crash-and-resume-during-an-increment) explores liveness during a store outage; its token cost is an estimate in a paper scenario.
- First-hand case: [preventing a timeout replay did not repair persisted session history](../experiences/concord-dispatch-timeout-replay.md#observed-consequence).
- First-hand case: Concord's [effect-aware retry investigation](../experiences/concord-effect-aware-retry.md) narrowed safe retry to enforced containment; host cancellations exhausted its own attempt limit.
- Research question: [does the documented recovery path work without the failed component?](../questions/questions.md#after-a-refusal-or-failed-gate-how-often-does-the-documented-recovery-path-work-without-the-failed-component)

## How should work pass from one session to the next?

Read with [Restart with a fresh context](#restart-with-a-fresh-context), which covers when to reset and what is kept.

- What should a handoff carry beyond the next step? [Derive handoffs from the record](../patterns/handoff-from-the-record.md) proposes carrying constraints and evidence identity; its complete mechanism is untested.
- [Agents Cannot Hand Over What They Have Not Yet Understood](../library/liu-2026-agents-cannot-hand-over.md): in synthetic worlds, for two of three models most of the hand-over loss came from writing each note from the previous note; a writer given the full record regained most of that loss.
- [Effective harnesses for long-running agents](../library/young-2025-anthropic-long-running-agent-harnesses.md): one lab's practice of resuming from git history, a progress file and a feature list, without measurements.

## Test joins between proposals

- Advance's [first](../library/advance/checks/advance-checks-first-walks.md) and [second](../library/advance/checks/advance-checks-second-walks.md) paper walkthroughs explore intent, enforcement and recovery joins. The second reuses the first scenarios, so they are not independent replications; neither establishes working controls.
- The [design-walk history](../experiences/advance-checks-design-walks.md#example-combining-proposals-exposes-conflicts) explains a simulated conflict between recovery and amendment proposals, not an observed operational failure.


## Adjacent guides

[Orchestration](orchestration.md) · [Context](context.md) · [Verification](verification.md) · [Security and trust](security-and-trust.md)
