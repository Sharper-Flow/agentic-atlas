# Cost and models

[Subject map](../TOPICS.md#cost-and-models) — How do budgets, model choice and system design interact?

Start with [accepted outcomes versus passing checks](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks) and the [human-supervision synthesis](../syntheses/human-supervision.md). The latter does not establish a delegation threshold: the [question of human time per independently accepted change](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) remains open.

## Delegation and operator effort

- First-hand case: [delegation cutoff and coordination cost](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope). One workflow replaced a line-count rule with a scope test. The report does not say how much time, if any, that saved.
- Lesson: [count operator work](../lessons/count-operator-work.md).
- First-hand case: [registry cost](../experiences/concord-registry-cost.md).
- Research: [cross-model review cost and regressions](../library/code-review/xiang-2026-cross-model-code-review.md).
- The [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md) separates findings from open questions. Advance research summaries discuss [controller cost](../library/advance/briefs/controller-cost.md), [forced review and specialist cost](../library/advance/briefs/decision-ready-evidence.md), and the [missing writer-strategy comparison](../library/advance/briefs/source-verification.md).
- Advance's [proposed accepted-result measure](../library/advance/briefs/seeded-constraint-evaluation.md) includes failed attempts; the evaluation was not run.

## Context, tools and task setup

- [Task briefs: outcome and proof](../library/charcoal/01-task-briefs.md)
- [Greenfield context: the first slice](../library/charcoal/03-greenfield-context.md)
- [Jain’s Java experiment](../library/jain-2026-harness-cost.md) reports API-equivalent estimates, not billed cost; [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md) compares tokens and elapsed time with a single-call baseline.
- [Agent tooling: selection, feedback and exposure cost](../library/charcoal/10-agent-tooling.md)
- [Charcoal’s tool surface: server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md)
- [Context Rot](../library/hong-2025-context-rot.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- Vendor guidance: [Anthropic on feedback, agent cost and stopping](../library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents).
- Proposal: [capability design costs per accepted result](../patterns/capability-design.md#trade-offs-and-cost-per-accepted-result).
- For context-file cost, see the [scoped research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) and its [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md).
- Advance's [context-file research summary](../library/advance/briefs/context-files.md) distinguishes runtime from total tokens and correctness.
- Advance measured a [restricted omp tool baseline](../library/advance/harness/baseline.md) and documented the [measurement case](../experiences/advance-harness-baseline.md); constructed characters are not actual token cost or task quality. Its [first-request comparison](../library/advance/harness/first-requests.md) used stub captures for four harnesses, not actual model use.
- An [extension load probe and vendor graph-cost claims](../library/advance/harness/package-audit.md) distinguish measured prompt characters from unverified vendor claims.
- The Advance [architecture context budget](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness) is design history, not an Atlas decision or evidence of implementation.

## Resets and spend

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend): over the same 30 proposals on one task, forgetting gained more and spent less than continuing; matched on proposals, not spend.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) matches budgets in credits, which meter model tokens, not time.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): susceptibility to contrary history varies by model and tracks capability benchmarks only loosely.
- Advance research summaries discuss [stopping savings and serving regimes](../library/advance/briefs/budgets-and-stopping.md), [generated-workflow cost](../library/advance/execution/dynamic-orchestration.md), and [promoting model steps to rules](../library/advance/execution/model-slots.md). Advance's [model-tier proposal](../experiences/advance-execution-design.md#dynamic-route-and-protected-fence) is design history, not an Atlas decision or evidence of implementation.
- Advance's [budget-exhaustion walkthrough](../experiences/advance-checks-walkthrough-cases.md#8-search-investigation-exhausts-its-budget) is a paper simulation, not an observed production failure.

## What can design walks say about context cost?

- Advance's [first](../library/advance/checks/advance-checks-first-walks.md) and [second](../library/advance/checks/advance-checks-second-walks.md) design walks are paper simulations; their context peaks are estimates, not measured outcomes. The second pass reuses the first scenarios.
- The [design-walk case](../experiences/advance-checks-design-walks.md#outcome-and-cost) records estimated peaks, while the [scope-change lesson](../lessons/advance-scope-changes.md) is a design-review caution, not a measured failure rate. Neither establishes an implemented system or an Atlas decision.

## Cache accounting and harness upgrades

- Vendor sources: [Anthropic API rate limits](../library/anthropic-api-rate-limits.md) and [subscription usage guidance](../library/anthropic-usage-limit-best-practices.md) describe different meters.
- Source reading: [OpenCode v2.5.1 placement and compaction](../library/opencode-v2-5-1-source.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lessons: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md) and [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md).

## Adjacent guides

[Human supervision](human-supervision.md) · [Context](context.md) · [Orchestration](orchestration.md) · [Verification](verification.md)
