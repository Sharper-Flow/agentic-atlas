# Cost and models

[Subject map](../TOPICS.md#cost-and-models) — How do budgets, model choice and system design interact?

Start with [accepted outcomes versus passing checks](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks) and the [human-supervision synthesis](../syntheses/human-supervision.md). The latter does not establish a delegation threshold: the [question of human time per independently accepted change](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) remains open.

## Delegation and operator effort

- First-hand case: [delegation cutoff and coordination cost](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope). One workflow replaced a line-count rule with a scope test. The report does not say how much time, if any, that saved.
- Lesson: [count operator work](../lessons/count-operator-work.md).
- First-hand case: [registry cost](../experiences/concord-registry-cost.md).
- Research: [cross-model review cost and regressions](../library/code-review/xiang-2026-cross-model-code-review.md).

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

## Resets and spend

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend): over the same 30 proposals on one task, forgetting gained more and spent less than continuing; matched on proposals, not spend.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) matches budgets in credits, which meter model tokens, not time.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): susceptibility to contrary history varies by model and tracks capability benchmarks only loosely.

## Cache accounting and harness upgrades

- Vendor sources: [Anthropic API rate limits](../library/anthropic-api-rate-limits.md) and [subscription usage guidance](../library/anthropic-usage-limit-best-practices.md) describe different meters.
- Source reading: [OpenCode v2.5.1 placement and compaction](../library/opencode-v2-5-1-source.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lessons: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md) and [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md).

## Adjacent guides

[Human supervision](human-supervision.md) · [Context](context.md) · [Orchestration](orchestration.md) · [Verification](verification.md)
