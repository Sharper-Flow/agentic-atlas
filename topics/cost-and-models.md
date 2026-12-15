# Cost and models

[Subject map](../TOPICS.md#cost-and-models) — How do budgets, model choice and system design interact?

Start with [accepted outcomes versus passing checks](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks) and the [human-supervision synthesis](../syntheses/human-supervision.md). The latter does not establish a delegation threshold: the [question of human time per independently accepted change](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality) remains open.

Also start with the [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md), which separates findings from open questions.

## Delegation and operator effort

- First-hand case: [delegation cutoff and coordination cost](../experiences/concord-coordination-scope.md#example-delegation-cutoff-replaced-by-scope). One workflow replaced a line-count rule with a scope test. The report does not say how much time, if any, that saved.
- Lesson: [count operator work](../lessons/count-operator-work.md).
- First-hand case: [registry cost](../experiences/concord-registry-cost.md).
- Research: [cross-model review cost and regressions](../library/code-review/xiang-2026-cross-model-code-review.md).
- Model choice for checks: [Correlated errors](../library/verification/kim-2025-correlated-errors.md) found that different models often chose the same wrong answer on multiple-choice questions; [TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md#higher-reasoning-effort-raised-mutation-score-at-higher-cost) reports one model's mutation score rising with reasoning effort, from $0.45 to $2.40 per instance.

## Context, tools and task setup

- [Task briefs: outcome and proof](../library/charcoal/01-task-briefs.md)
- [Greenfield context: the first slice](../library/charcoal/03-greenfield-context.md)
- [Jain’s Java experiment](../library/jain-2026-harness-cost.md) reports API-equivalent estimates, not billed cost; [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md) compares tokens and elapsed time with a single-call baseline.
- [Agent tooling: selection, feedback and exposure cost](../library/charcoal/10-agent-tooling.md)
- [Charcoal’s tool surface: server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md)
- [Context Rot](../library/hong-2025-context-rot.md)
- Synthesis: [length, position and surrounding material](../syntheses/long-input-position-and-length.md) proposes comparing interventions through accepted outcomes and total cost.
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- Vendor guidance: [Anthropic on feedback, agent cost and stopping](../library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents).
- Proposal: [capability design costs per accepted result](../patterns/capability-design.md#trade-offs-and-cost-per-accepted-result).
- For context-file cost, see the [scoped research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) and its [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md).
- Organization and cost: [code cleanliness](../library/trivedi-2026-code-cleanliness-coding-agents.md), [progressive disclosure](../library/cochran-2026-progressive-disclosure-wiki.md) and [RepoRepair](../library/pan-2026-reporepair.md), compared in the [organization synthesis](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md).

## Resets and spend

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend): over the same 30 proposals on one task, forgetting gained more and spent less than continuing; matched on proposals, not spend.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) matches budgets in credits, which meter model tokens, not time.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): susceptibility to contrary history varies by model and tracks capability benchmarks only loosely.

## Orchestration structure and cost

See the [orchestration structure synthesis](../syntheses/orchestration-structure.md#agreement-and-conflict). Every measured gain below came with more spend, and none is cost per accepted change.

- [GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md#the-scaffold-roughly-tripled-cost-but-some-scaffolded-cheaper-models-matched-a-frontier-single-call-at-lower-cost) roughly tripled cost with its scaffold; [OOPMAS](../library/orchestration/cheng-2026-oopmas.md) cost two to eleven times its baseline; [AFlow](../library/orchestration/zhang-2024-aflow.md) reports inference cost without the search; [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md) scored on a utility that includes cost and spent about $7,000 on one run.
- [Attention Tax, Handoff Tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md) matched per-step budgets, not totals.
- Vendor guidance: Anthropic's [dynamic workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md) warns that workflows often use more tokens and recommends explicit budgets.

## Cache accounting and harness upgrades

- Vendor sources: [Anthropic API rate limits](../library/anthropic-api-rate-limits.md) and [subscription usage guidance](../library/anthropic-usage-limit-best-practices.md) describe different meters.
- Source reading: [OpenCode v2.5.1 placement and compaction](../library/opencode-v2-5-1-source.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lessons: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md) and [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md).
- Vendor rationale: [OpenCode Reloaded](../library/opencode-reloaded.md#the-author-names-hot-reload-without-cache-busting-as-the-goal) names avoiding cache invalidation as a goal of hot reload. The post reports no measurement.

## Advance v2 (December 2026)

[Advance v2 batch entry point](../inbox/advance-v2.md).

Advance v2 decisions and proposals are first-hand design history, not Atlas decisions or evidence of an implemented system.

- Research: [extension load and vendor graph-cost claims](../library/advance/harness/package-audit.md); [omp restricted-tool baseline](../library/advance/harness/baseline.md); [stub-captured first requests, not actual model use](../library/advance/harness/first-requests.md); [promoting model steps to rules](../library/advance/execution/model-slots.md); [generated-workflow cost](../library/advance/execution/dynamic-orchestration.md).
- Research: [controller cost without a pass-rate gain](../library/advance/briefs/controller-cost.md); [context files: runtime versus total tokens](../library/advance/briefs/context-files.md); [forced review and specialist cost](../library/advance/briefs/decision-ready-evidence.md); [stopping savings and the serving regime](../library/advance/briefs/budgets-and-stopping.md); [proposed cost per accepted result](../library/advance/briefs/seeded-constraint-evaluation.md); [missing writer-strategy comparison](../library/advance/briefs/source-verification.md).
- Paper simulations, with estimated context peaks only: [first pass](../library/advance/checks/advance-checks-first-walks.md); [second pass](../library/advance/checks/advance-checks-second-walks.md).
- First-hand: [restricted omp tool set](../experiences/advance-harness-baseline.md); [model tiers per slot](../experiences/advance-execution-design.md#dynamic-route-and-protected-fence); [walkthrough budget exhaustion](../experiences/advance-checks-walkthrough-cases.md#8-search-investigation-exhausts-its-budget); [estimated peak context in design walks](../experiences/advance-checks-design-walks.md#outcome-and-cost); [architecture context budget](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness). The walkthroughs are paper simulations, not observed production failures.
- Lesson: [scope changes](../lessons/advance-scope-changes.md) draws a design-review caution from paper walkthroughs, not a measured failure rate.

## What does plan-first isolation cost?

- Utility and token cost of plan-first isolation: [CaMeL](../library/security-and-trust/debenedetti-2025-camel.md) and [computer-use agents](../library/security-and-trust/foerster-2026-camel-computer-use.md).

## Adjacent guides

[Human supervision](human-supervision.md) · [Context](context.md) · [Orchestration](orchestration.md) · [Verification](verification.md)
