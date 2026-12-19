# Adoption

[Subject map](../TOPICS.md#adoption) — How does introducing agentic work differ across projects?

Start with [greenfield context for the first slice](../library/charcoal/03-greenfield-context.md) and [foundation order](../library/charcoal/04-foundation-order.md) for constraints that shape initial work.

Terms: [Greenfield](../concepts/glossary.md#greenfield) · [Foundation order](../concepts/glossary.md#foundation-order) · [Implementation feedback](../concepts/glossary.md#implementation-feedback) · [Context file](../concepts/glossary.md#context-file) · [Brownfield](../concepts/glossary.md#brownfield)

## Feedback and existing context

- [Ramp's rollout](../library/adoption/orosz-2026-ramp-ai-transformation.md) reports widespread use and rising code volume, but flat release counts.
- The [adoption metrics question](../questions/questions.md#do-agent-adoption-metrics-track-independently-accepted-releases) asks whether such measures track independently audited releases and quality.
- [Karpathy's HackerTube](../library/adoption/karpathy-2026-hackertube.md) describes delegating a personal site build and deployment, not a team productivity comparison.

- [Static checks: when diagnostic feedback helps](../library/charcoal/13-static-checks.md)
- [Type-Error Ablation](../library/krishnamurthi-2026-type-error-ablation.md) and [Pyrefly’s vendor report](../library/nilsen-2026-pyrefly-feedback.md) differ in task scale, feedback design and comparability.
- [Meta precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [AutoCommenter randomized rollout](../library/code-review/vijayvergiya-2024-autocommenter.md)
- The [context-file synthesis](../syntheses/do-repository-context-files-help-coding-agents.md) and its [research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) compare evidence under different documentation conditions.

## Starting in an existing repository

- [Brownfield](../concepts/glossary.md#brownfield): a [start proposal for existing projects](../experiences/advance-intent-brownfield-start.md) separates discovered behavior from intent while retaining existing checks. Its first-touch approach, which defers untouched areas until work reaches them, was not piloted; effort estimates are not measurements.
- A [review of existing checks and recovered behavior](../library/advance/intent/advance-intent-brownfield-research.md) treats recovered behavior as a drafting lead, not an intent inventory. It read most sources as summaries and found no study comparing first-touch adoption with an up-front inventory.
- A [base-harness needs inventory](../experiences/advance-architecture-design.md#needs-before-selecting-a-base) lists brownfield bring-up among its 17 need areas. The inventory is design history, not evidence of a successful adoption.

## What does an existing project already hold, and what can be recovered?

Start with the [adoption synthesis](../syntheses/what-can-be-recovered-when-agents-join-an-existing-project.md) and its [open question](../questions/questions.md#should-agent-adoption-on-an-existing-project-start-with-an-inventory-or-per-change).

- Agent configuration in public repositories: [Galster et al.](../library/adoption/galster-2026-harness-engineering-configuration.md)
- Recovering behavior from code: [use cases](../library/adoption/xiao-2025-ucrbench-use-case-recovery.md) and [business rules at one enterprise](../library/adoption/agrawal-2026-business-rules-reverse-engineering.md)
- Declared owners: [CODEOWNERS on GitHub](../library/adoption/lulla-2025-codeowners-review-assignments.md)
- Adopting checks in existing code: [static analysis at Google](../library/adoption/sadowski-2018-static-analysis-lessons.md)

## Adjacent guides

[Context](context.md) · [Intent](intent.md) · [Verification](verification.md) · [The landscape](the-landscape.md)
