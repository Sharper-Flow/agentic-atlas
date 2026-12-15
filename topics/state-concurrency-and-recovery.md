# State, concurrency and recovery

[Subject map](../TOPICS.md#state-concurrency-and-recovery) — How does work persist, run in parallel and resume?

For an uncertain write, compare the [MCP error contract](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors) with the [recovery proposal](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry). The contract separates two error channels but does not establish whether a failed write took effect; the proposal, not an observed result, says to reconcile state before any retry.

## Preserve and coordinate state

- [Session compaction: preserve decisions that cannot be recovered](../library/charcoal/16-session-compaction.md)
- [Multi-agent failures: handoffs, stopping and verification](../library/charcoal/18-multi-agent-failures.md)
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md)
- [Do context resets help long-running agents?](../syntheses/do-context-resets-help-long-running-agents.md) compares fixed-schedule resets that retain a best candidate or workspace. The [reset question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over) asks when to reset and what must carry over; it remains under investigation.
- Reset studies: [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) and [Fork-and-Flush](../library/cai-2026-fork-and-flush.md).
- Vendor guidance: [Effective context engineering for AI agents](../library/rajasekaran-2025-effective-context-engineering.md) describes external notes and compaction without a reported evaluation.
- First-hand cases: [workflow store](../experiences/advance-workflow-store.md), [archive state disagreement](../experiences/advance-archive-state.md), [parallel migration](../experiences/concord-parallel-migration.md), [Advance to Concord](../experiences/advance-to-concord.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [one writer per fact](../lessons/one-writer-per-fact.md).

## Recover after interruption or refusal

- First-hand cases: [overlapping recovery tools](../experiences/advance-recovery-tools.md), [refusals that blocked recovery](../experiences/concord-refusal-replay.md), [post-commit checkpoint](../experiences/concord-durable-acknowledgement.md).
- Lesson: [recover after refusal](../lessons/recover-after-refusal.md).

## Adjacent guides

[Orchestration](orchestration.md) · [Context](context.md) · [Verification](verification.md) · [Security and trust](security-and-trust.md)
