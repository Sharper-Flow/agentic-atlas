# State, concurrency and recovery

[Subject map](../TOPICS.md#state-concurrency-and-recovery) — How does work persist, run in parallel and resume?

For an uncertain write, compare the [MCP error contract](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors) with the [recovery proposal](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry). The contract separates two error channels but does not establish whether a failed write took effect; the proposal, not an observed result, says to reconcile state before any retry.

## Preserve and coordinate state

- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md) compares what runs recover with what summaries actually contain.
- [Multi-agent failures: handoffs, stopping and verification](../library/charcoal/18-multi-agent-failures.md)
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md)
- First-hand cases: [workflow store](../experiences/advance-workflow-store.md), [archive state disagreement](../experiences/advance-archive-state.md), [parallel migration](../experiences/concord-parallel-migration.md), [Advance to Concord](../experiences/advance-to-concord.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [one writer per fact](../lessons/one-writer-per-fact.md).

## Restart with a fresh context

- [Context resets synthesis](../syntheses/do-context-resets-help-long-running-agents.md): what a reset keeps (workspace, notes, best result) and what the evidence does not yet show.
- [Reset timing and carry-over question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over).
- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) and [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) restart from the best candidate or the workspace on graded tasks.
- Vendor guidance: [Anthropic on compaction and external notes](../library/rajasekaran-2025-effective-context-engineering.md).

## Recover after interruption or refusal

- [Interruption timing](../library/human-supervision/bailey-iqbal-interruption-timing.md) reports shorter resumption lag at previously identified low-workload boundaries in prescribed tasks.
- First-hand cases: [overlapping recovery tools](../experiences/advance-recovery-tools.md), [refusals that blocked recovery](../experiences/concord-refusal-replay.md), [post-commit checkpoint](../experiences/concord-durable-acknowledgement.md).
- Lesson: [recover after refusal](../lessons/recover-after-refusal.md).

## Adjacent guides

[Orchestration](orchestration.md) · [Context](context.md) · [Verification](verification.md) · [Security and trust](security-and-trust.md)
