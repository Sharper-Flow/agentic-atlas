# Context

[Subject map](../TOPICS.md#context) — What should an agent know, and when is that context correct?

Start with the [comparison of repository context files](../syntheses/do-repository-context-files-help-coding-agents.md). The [research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) asks when such files improve accepted results per unit cost; the answer remains under investigation.

## What should reach an agent?

- [Communicate outcomes, proof and boundaries](../library/charcoal/02-communicating-with-agents.md)
- [Make the repository root a map](../library/charcoal/05-repository-structure.md)
- [Document where to change and what must remain true](../library/charcoal/06-architecture-documentation.md)
- [Select rules for standing attention](../library/charcoal/09-agent-rules.md)
- [Separate plans from durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [Charcoal's guide to coding context](../library/charcoal/README.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)

## Where does longer context stop helping?

- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md) reports lower performance when relevant information sits in the middle of a long input.
- [Context Rot](../library/hong-2025-context-rot.md) reports uneven degradation as input length grows, but no notable needle-position effect on one task.
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md) proposes context failure modes and hypothesizes context inertia in long-running agents.
- [Instruction-induction conflict](../library/camassa-2026-instruction-induction-conflict.md) studies contrary examples in chat history, without agent tools.
- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md) studies goal adherence in a simulated trading environment.

## How should context be judged and loaded?

- [CAFE(S) context quality](../library/houck-2026-cafes-context-quality.md) and [Charcoal's discussion](../library/charcoal/17-context-quality-cafes.md)
- [Meta's precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- [Tool server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- Source reading: [OpenCode v2.5.1 tool placement and compaction](../library/opencode-v2-5-1-source.md).
- Lesson: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md).

## What survives a handoff or compaction?

- [Session compaction](../library/charcoal/16-session-compaction.md)
- [Do context resets help long-running agents?](../syntheses/do-context-resets-help-long-running-agents.md) compares fixed-schedule resets on graded tasks; engineering outcomes remain untested. The [reset question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over) remains under investigation.
- Reset studies: [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) and [Fork-and-Flush](../library/cai-2026-fork-and-flush.md).
- Vendor guidance: [Effective context engineering for AI agents](../library/rajasekaran-2025-effective-context-engineering.md) recommends compaction, notes and sub-agents without a reported evaluation.
- First-hand cases: [instruction budget](../experiences/goost-instruction-budget.md), [truncated report](../experiences/advance-report-truncation.md), [resume context](../experiences/concord-resume-context.md), and [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- Lessons: [preserve executable instructions](../lessons/preserve-executable-instructions.md) and [restore working state](../lessons/restore-working-state.md).

## Adjacent guides

[Information organization](information-organization.md) · [Intent](intent.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md) · [Cost and models](cost-and-models.md)
