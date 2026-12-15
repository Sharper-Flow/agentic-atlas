# Information organization

[Subject map](../TOPICS.md#information-organization) — How do naming and hierarchy support navigation?

Start with [repository structure](../library/charcoal/05-repository-structure.md) and the [comparison of repository context files](../syntheses/do-repository-context-files-help-coding-agents.md). The related [research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) remains under investigation.

## Where should knowledge live?

- [Architecture documentation](../library/charcoal/06-architecture-documentation.md)
- [Plans versus durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [Context quality and placement](../library/charcoal/17-context-quality-cafes.md)
- [Meta's precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)

## How does a reader find and assess the right material?

- [Skill metadata before body instructions](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions)
- Proposal: [choosing a skill](../patterns/capability-design.md#skill).
- Proposal: [when the relevant skill instruction is never loaded](../patterns/agent-pitfalls.md#skill-the-relevant-instruction-is-never-loaded).
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- [Charcoal's source register and verification limits](../library/charcoal/sources.md)
- First-hand case: [manual cleanup](../experiences/advance-manual-cleanup.md).
- [Skill Retrieval Augmentation](../library/su-2026-skill-retrieval-augmentation.md) evaluates skill retrieval separately from application.

## Does organizing code and records change agent cost or correctness?

Start with the [synthesis](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md) and its [open question](../questions/questions.md#when-does-reorganizing-code-or-records-lower-cost-per-accepted-result-without-losing-correctness).

- [When Names Disappear](../library/le-2025-when-names-disappear.md): single-call summaries of intent-rich code depend on names.
- [Face/Off](../library/shen-2026-face-off-lexical-superstition.md): names from unrelated code hurt more than placeholders on snippet tasks.
- [Code cleanliness and coding agents](../library/trivedi-2026-code-cleanliness-coding-agents.md): no pass-rate change, fewer pooled tokens, mixed per task.
- [Progressive disclosure for a wiki](../library/cochran-2026-progressive-disclosure-wiki.md): summaries and a retrieval tool cut answer cost; quality held overall but was not shown to hold under preloading.
- [RepoRepair](../library/pan-2026-reporepair.md): per-unit documentation improved a repair pipeline's localization at higher token cost.

## Advance v2 (December 2026)

[Advance v2 batch entry point](../inbox/advance-v2.md).

Advance v2 decisions and proposals are first-hand design history, not Atlas decisions or evidence of an implemented system.

- Research: [missed gold files](../library/advance/briefs/retrieval-errors.md); [similar text versus independent evidence](../library/advance/briefs/result-synthesis.md); [graph search cost and edit outcomes](../library/advance/briefs/decision-ready-evidence.md); [provenance-link precedents](../library/advance/governance/schema-precedents.md); [one-repository code-map limits](../library/advance/retrieval/code-map-measurement.md); [folder predicates and authority](../library/advance/retrieval/folder-responsibility.md).
- Research: [context fitness beyond brevity](../library/advance/retrieval/cafes-review.md); [names and navigation aids](../library/advance/retrieval/naming.md); [static index paths](../library/advance/retrieval/static-organization.md); [sufficient and faithful context](../library/advance/retrieval/context-quality.md); [retrieval failure modes](../library/advance/retrieval/graph-retrieval.md).
- First-hand: [code-map selection and unrun pilot](../experiences/advance-retrieval-organization-and-code-map.md); [separating agreements from proposals](../experiences/advance-foundation.md#context); [naming, graph and static-measure hypotheses (H08, H12–H14)](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers); [governance schema inconsistency](../experiences/advance-governance-design.md#example-a-schema-developed-an-internal-inconsistency); [architecture components and stores](../experiences/advance-architecture-design.md#components-stores-and-boundaries).


## Concord research reports (August–November 2026)

Start the batch at [Concord research intake](../inbox/concord-research.md).

These public reports record research Concord used for its own decisions. Acceptance into Concord law is Concord's decision, not evidence that a mechanism works.

- [Architecture reference and architectural plans](../library/concord/architecture-docs-model.md) proposes routing lasting outputs without making plans permanent reference.
- [Impact propagation](../library/concord/impact-propagation.md) distinguishes declared reverse dependencies from complete knowledge of impact.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [The landscape](the-landscape.md) · [Cost and models](cost-and-models.md)
