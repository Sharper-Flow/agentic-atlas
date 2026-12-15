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
- [Separate plans from durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [Charcoal's guide to coding context](../library/charcoal/README.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- Advance's [elicitation proposal](../experiences/advance-intent-contract-elicitation.md) considers scoped clauses and questions; its combined workflow was not evaluated. The [Charcoal source read](../library/advance/intent/advance-intent-charcoal.md) describes dispositions and question ordering, but did not run the system.
- Advance's [foundational questions](../experiences/advance-questions.md#foundational-questions-crosswalk) include mandatory constraints and context expiry; they record design history, not validated answers.

## Where does longer context stop helping?

- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md) reports lower performance when relevant information sits in the middle of a long input.
- [Context Rot](../library/hong-2025-context-rot.md) reports uneven degradation as input length grows, but no notable needle-position effect on one task.
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md) proposes context failure modes and hypothesizes context inertia in long-running agents.
- Advance's [transfer screen](../library/advance/governance/transfer-screen.md) distinguishes synthetic instruction-count effects from a coding study of file length; its readings are secondary, not a universal size limit.

## How should context be judged and loaded?

- [CAFE(S) context quality](../library/houck-2026-cafes-context-quality.md) and [Charcoal's discussion](../library/charcoal/17-context-quality-cafes.md)
- [Meta's precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- [Tool server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- Source reading: [OpenCode v2.5.1 tool placement and compaction](../library/opencode-v2-5-1-source.md).
- Lesson: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md).
- Advance's [context-file review](../library/advance/briefs/context-files.md) reports runtime and token measures separately from correctness. It summarizes studies also cited elsewhere here, not independent replications.
- The [CAFE(S) review](../library/advance/retrieval/cafes-review.md) describes a conceptual lens, not a validated score; its [application to sufficient and faithful context](../library/advance/retrieval/context-quality.md) is an interpretation, not an experiment.
- Loading formats describe routes, not compliance: Advance compares [rule-loading formats](../library/advance/governance/schema-precedents.md), separates [scope, delivery and obedience](../library/advance/governance/constraint-delivery.md), and proposes an [unrun evaluation](../library/advance/briefs/seeded-constraint-evaluation.md).
- A [static index demonstration](../library/advance/retrieval/static-organization.md) estimates reading paths in one snapshot, not agent lookup. A separate [unrun pilot design](../experiences/advance-retrieval-organization-and-code-map.md#example-a-pilot-design-not-a-pilot-result) proposes measuring retrieval and estimates its token cost.
- Advance's design history distinguishes [peak context from completeness and total tokens](../experiences/advance-agreements.md#example-context-cost-and-elicitation). Its [context budget](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness) includes a configuration comparison with estimated tokens, not accepted outcomes. Its [selection hypotheses](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) remain unvalidated.

## Can retrieval find enough context?

- Advance's [retrieval survey](../library/advance/briefs/retrieval-errors.md) reports missed benchmark-relevant files and distinguishes recall from downstream correctness; its evidence is secondary.
- Its [graph retrieval review](../library/advance/retrieval/graph-retrieval.md) reports task-dependent failure modes, mostly from summaries. A separate [small graph-search comparison](../library/advance/briefs/decision-ready-evidence.md) compares exploration costs, not accepted edits.
- A [code-map measurement](../library/advance/retrieval/code-map-measurement.md) found output and resolution limits on three symbols in one repository, without agent tasks.

## What survives a handoff or compaction?

- [Session compaction](../library/charcoal/16-session-compaction.md)
- Original studies: [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md) separates score stability from missed constraints; [Governance Decay](../library/chen-2026-governance-decay.md) measures rule survival and behavior in synthetic cases.
- First-hand cases: [instruction budget](../experiences/goost-instruction-budget.md), [truncated report](../experiences/advance-report-truncation.md), [resume context](../experiences/concord-resume-context.md), and [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- Lessons: [preserve executable instructions](../lessons/preserve-executable-instructions.md) and [restore working state](../lessons/restore-working-state.md).
- Advance's [stale instruction mirror](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror) documents conflicting historical guidance and a proposed correction, not proof of correction.

## Does clearing context help a long-running agent?

The [context resets synthesis](../syntheses/do-context-resets-help-long-running-agents.md) separates combined strategies from reset-only tests; its [research question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over) asks when to reset and what must carry over.

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) reports a communicating team with resets leading on four optimization tasks, and a same-state test favouring forgetting on one.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) reports fresh-context branches beating single runs on 12 of 13 graded tasks; clearing context alone helped on average but lost on five of 11.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md) shows contrary examples in chat history overriding an instruction in at least some conditions for every model tested.
- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md) measures drift through actions and through inaction in a simulated trading agent.
- Vendor guidance: [Anthropic on compaction, notes and sub-agents](../library/rajasekaran-2025-effective-context-engineering.md), without measurements.
- Advance's [review of Breunig's reset hypothesis](../library/advance/retrieval/context-inertia.md) describes the same talk, not an independent test or validated threshold.

## Adjacent guides

[Information organization](information-organization.md) · [Intent](intent.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md) · [Cost and models](cost-and-models.md)
