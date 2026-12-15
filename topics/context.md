# Context

[Subject map](../TOPICS.md#context) — What should an agent know, and when is that context correct?

Start with the [comparison of repository context files](../syntheses/do-repository-context-files-help-coding-agents.md). The [research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) asks when such files improve accepted results per unit cost; the answer remains under investigation.

Also start with the [Advance delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md), which considers peak context against cost per accepted change.

## What should reach an agent?

- [Communicate outcomes, proof and boundaries](../library/charcoal/02-communicating-with-agents.md)
- [Make the repository root a map](../library/charcoal/05-repository-structure.md)
- [Document where to change and what must remain true](../library/charcoal/06-architecture-documentation.md)
- [Select rules for standing attention](../library/charcoal/09-agent-rules.md)
- [Guardrails Beat Guidance](../library/zhang-2026-agent-rules.md) compares rule sets and individual rules in one screened Python benchmark.
- [Lessons outliving failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md) reports total rule text growing in one personal harness after its always-loaded file was capped.
- [Separate plans from durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [Charcoal's guide to coding context](../library/charcoal/README.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)

## Where does longer context stop helping?

- Synthesis: [length, position and surrounding material](../syntheses/long-input-position-and-length.md) distinguishes their effects and proposes a matched test.
- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md) reports lower performance when relevant information sits in the middle of a long input.
- [Context Rot](../library/hong-2025-context-rot.md) reports uneven degradation as input length grows, but no notable needle-position effect on one task.
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md) proposes context failure modes and hypothesizes context inertia in long-running agents.

## How should context be judged and loaded?

- [CAFE(S) context quality](../library/houck-2026-cafes-context-quality.md) and [Charcoal's discussion](../library/charcoal/17-context-quality-cafes.md)
- [Meta's precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- Rules after they are written, compared in the [rule lifecycle synthesis](../syntheses/rule-lifecycle.md): [context-file adherence](../library/decision-governance/voria-2026-context-file-adherence.md) found instructions mostly followed always or never in real commits; [stale instruction files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md) were followed when the task led through them, without changing test outcomes.
- Loading learned rules and memory: [Decision Context](../library/decision-governance/vahdat-2026-decision-context.md) injects short rules when their trigger fires; [MemoSync](../library/decision-governance/zhang-2026-memosync.md) shows developers which memories the agent will use each turn.
- [Tool server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- Source reading: [OpenCode v2.5.1 tool placement and compaction](../library/opencode-v2-5-1-source.md).
- Lesson: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md).
- Vendor rationale: [why OpenCode lets models script tool calls](../library/opencode-2-0-announcement.md#let-models-compose-tools-without-loading-every-schema) and [why the compaction buffer can scale with the model window](../library/opencode-v1-migration-guide.md#a-compaction-buffer-set-as-a-share-of-the-model-window-fits-models-with-different-window-sizes).

## What survives a handoff or compaction?

- [Session compaction](../library/charcoal/16-session-compaction.md)
- Original studies: [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md) separates score stability from missed constraints; [Governance Decay](../library/chen-2026-governance-decay.md) measures rule survival and behavior in synthetic cases.
- First-hand cases: [instruction budget](../experiences/goost-instruction-budget.md), [truncated report](../experiences/advance-report-truncation.md), [resume context](../experiences/concord-resume-context.md), and [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- Lessons: [preserve executable instructions](../lessons/preserve-executable-instructions.md) and [restore working state](../lessons/restore-working-state.md).
- Lesson: [task recovery does not correct stale instructions](../lessons/recovery-does-not-correct-instructions.md).

## Does clearing context help a long-running agent?

The [context resets synthesis](../syntheses/do-context-resets-help-long-running-agents.md) separates combined strategies from reset-only tests; its [research question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over) asks when to reset and what must carry over.

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) reports a communicating team with resets leading on four optimization tasks, and a same-state test favouring forgetting on one.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) reports fresh-context branches beating single runs on 12 of 13 graded tasks; clearing context alone helped on average but lost on five of 11.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md) shows contrary examples in chat history overriding an instruction in at least some conditions for every model tested.
- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md) measures drift through actions and through inaction in a simulated trading agent.
- Vendor guidance: [Anthropic on compaction, notes and sub-agents](../library/rajasekaran-2025-effective-context-engineering.md), without measurements.

## Advance v2 (December 2026)

The [Advance v2 batch](../inbox/advance-v2.md) brings together research and first-hand design history, not Atlas decisions.

Research: [context files: runtime versus total tokens](../library/advance/briefs/context-files.md);
[missed gold files](../library/advance/briefs/retrieval-errors.md);
[graph search cost and edit outcomes](../library/advance/briefs/decision-ready-evidence.md);
[unrun rule-delivery evaluation](../library/advance/briefs/seeded-constraint-evaluation.md);
[rule-loading formats](../library/advance/governance/schema-precedents.md);
[instruction count versus file size](../library/advance/governance/transfer-screen.md);
[delivery, scope and obedience](../library/advance/governance/constraint-delivery.md);
[Charcoal intent elicitation](../library/advance/intent/advance-intent-charcoal.md).

Retrieval research: [one-repository code-map limits](../library/advance/retrieval/code-map-measurement.md);
[context fitness beyond brevity](../library/advance/retrieval/cafes-review.md);
[context reset hypothesis](../library/advance/retrieval/context-inertia.md);
[static index paths](../library/advance/retrieval/static-organization.md);
[sufficient and faithful context](../library/advance/retrieval/context-quality.md);
[retrieval failure modes](../library/advance/retrieval/graph-retrieval.md).

First-hand design history: [stale permission in the instruction mirror](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror);
[code-map pilot design, not result](../experiences/advance-retrieval-organization-and-code-map.md#example-a-pilot-design-not-a-pilot-result);
[Intent Contract elicitation](../experiences/advance-intent-contract-elicitation.md);
[leading context measure and elicitation](../experiences/advance-agreements.md#example-context-cost-and-elicitation);
[architecture context budget](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness);
[context-selection hypotheses (H06, H07)](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers);
[foundational questions](../experiences/advance-questions.md#foundational-questions-crosswalk).

## Adjacent guides

[Information organization](information-organization.md) · [Intent](intent.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md) · [Cost and models](cost-and-models.md)
