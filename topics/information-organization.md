# Information organization

[Subject map](../TOPICS.md#information-organization) — How do naming and hierarchy support navigation?

Start with [repository structure](../library/charcoal/05-repository-structure.md) and the [comparison of repository context files](../syntheses/do-repository-context-files-help-coding-agents.md). The related [research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) remains under investigation.

Terms: [Context file](../concepts/glossary.md#context-file) · [Skill](../concepts/glossary.md#skill) · [Source record](../concepts/glossary.md#source-record) · [Scope predicate](../concepts/glossary.md#scope-predicate) · [Working set](../concepts/glossary.md#working-set)

## Where should knowledge live?

- [Architecture documentation](../library/charcoal/06-architecture-documentation.md)
- [Plans versus durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [Context quality and placement](../library/charcoal/17-context-quality-cafes.md)
- [Meta's precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- A folder can trigger rule delivery without granting authority, argues a [folder, role and task responsibility comparison](../library/advance/retrieval/folder-responsibility.md); its proposed mechanism is not a demonstrated security boundary.
- Separating agreements from proposals, hypotheses and open questions was a record-keeping choice in [Advance's foundation design](../experiences/advance-foundation.md#context); the labels document design history, not implementation or effectiveness.
- Logical stores can be named before their physical arrangement is chosen: a proposed [architecture](../experiences/advance-architecture-design.md#components-stores-and-boundaries) distinguishes seven stores and boundaries but leaves their layout open.
- Concord report: [Architecture reference and architectural plans](../library/concord/architecture-docs-model.md) proposes routing lasting outputs without making plans permanent reference.
- Practitioner advice: [Liao](../library/context/liao-2026-agents-need-documentation.md#liao-limits-documents-to-what-the-code-cannot-say) keeps requirements, decisions and constraints in agent-maintained Markdown, and [loads maps first](../library/context/liao-2026-agents-need-documentation.md#operator-loads-maps-at-session-start-and-leaves-document-bodies-on-disk). Neither choice was measured.
- First-hand case: Concord kept Linear and repaired plan readback, structure and review sequencing in its [planning store choice](../experiences/concord-planning-store-choice.md).

## How does a reader find and assess the right material?

- [Skill metadata before body instructions](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions)
- Proposal: [choosing a skill](../patterns/capability-design.md#skill).
- Proposal: [when the relevant skill instruction is never loaded](../patterns/agent-pitfalls.md#skill-the-relevant-instruction-is-never-loaded).
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- [Charcoal's source register and verification limits](../library/charcoal/sources.md)
- First-hand case: [manual cleanup](../experiences/advance-manual-cleanup.md).
- [Skill Retrieval Augmentation](../library/su-2026-skill-retrieval-augmentation.md) evaluates skill retrieval separately from application.
- Concord's [instruction review](../library/concord/instruction-effectiveness.md#skill-discovery-and-application-are-separate-uncertainties) considers skill discovery separately from application; its proposed catalog experiment was not run.
- Misleading identifiers hurt code tasks more than anonymous names, and no evidence shows that grouping by feature beats technical layers, according to a secondary [naming review](../library/advance/retrieval/naming.md); some reported figures remain unresolved.
- Findability and fitness matter beyond brevity. The [CAFE(S) review](../library/advance/retrieval/cafes-review.md) offers a conceptual lens, not a validated score, and a [context-quality review](../library/advance/retrieval/context-quality.md) warns that short context can omit necessary information.
- [AX](../library/fu-2026-agent-experience-context-health.md#ax-rates-observed-session-friction-in-four-dimensions-but-does-not-assess-security) proposes rating task context for clarity, actionability, fidelity and efficiency; this does not establish an optimal knowledge layout.
- Static index paths do not measure agent lookup: a [static index demonstration](../library/advance/retrieval/static-organization.md) estimates paths in one snapshot. Advance's [organization hypotheses](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) propose comparisons, not established outcomes.
- Provenance and verification links have precedents but no integrated, validated schema, according to a [schema precedents review](../library/advance/governance/schema-precedents.md). A [schema design case](../experiences/advance-governance-design.md#example-a-schema-developed-an-internal-inconsistency) documents inconsistent schema counts and illustrative token estimates.
- Similar text did not reliably identify shared evidence ancestry in a synthetic study, as summarized secondhand by a [result-synthesis review](../library/advance/briefs/result-synthesis.md).
- Concord report: [Impact propagation](../library/concord/impact-propagation.md) distinguishes declared reverse dependencies from complete knowledge of impact.

## Does organizing code and records change agent cost or correctness?

Start with the [synthesis](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md) and its [open question](../questions/questions.md#when-does-reorganizing-code-or-records-lower-cost-per-accepted-result-without-losing-correctness).

- [When Names Disappear](../library/le-2025-when-names-disappear.md): single-call summaries of intent-rich code depend on names.
- [Face/Off](../library/shen-2026-face-off-lexical-superstition.md): names from unrelated code hurt more than placeholders on snippet tasks.
- [Code cleanliness and coding agents](../library/trivedi-2026-code-cleanliness-coding-agents.md): no pass-rate change, fewer pooled tokens, mixed per task.
- [Progressive disclosure for a wiki](../library/cochran-2026-progressive-disclosure-wiki.md): summaries and a retrieval tool cut answer cost; quality held overall but was not shown to hold under preloading.
- The [wiki maintenance question](../questions/questions.md#how-is-an-agent-maintained-wiki-kept-accurate-as-code-changes) asks how accuracy and maintenance cost change as code evolves; the wiki evaluation used a frozen corpus.
- [RepoRepair](../library/pan-2026-reporepair.md): per-unit documentation improved a repair pipeline's localization at higher token cost.

## How do retrieval methods compare?

- Agents sometimes never open benchmark-relevant files, a [retrieval survey](../library/advance/briefs/retrieval-errors.md) reports, and a [graph retrieval review](../library/advance/retrieval/graph-retrieval.md) finds that no retrieval family wins across tasks. The two reviews share some underlying studies, so they are not independent confirmation.
- A graph was not cheaper than disciplined search in a [small graph-search comparison](../library/advance/briefs/decision-ready-evidence.md), which measured exploration cost and missed facts, not accepted engineering outcomes. A separate [code-map measurement](../library/advance/retrieval/code-map-measurement.md) covers three symbols in one repository and no agent tasks.
- Choosing a code map rested on selection reasoning and an unrun pilot in an Advance [code-map design case](../experiences/advance-retrieval-organization-and-code-map.md), not on evidence that the map improves results.
- First-hand case: Concord's [law-lookup measurement](../experiences/concord-law-lookup-measurement.md) found route defects and incomplete agent searches; it did not establish that a replacement format would help.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [The landscape](the-landscape.md) · [Cost and models](cost-and-models.md)
