+++
id = "charcoal-foundation-order"
title = "Foundation order: settle constraints before they invalidate work"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md"
kind = "research synthesis"
date = ""
topics = ["adoption", "decision-governance", "orchestration"]
related = ["charcoal-greenfield-context"]
+++

# Foundation order: settle constraints before they invalidate work

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas also checked the primary Ambig-SWE text for the linked claim; other underlying studies remain secondary reports here. Atlas did not reproduce the runs. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Adoption](../../TOPICS.md#adoption), [Decision governance](../../TOPICS.md#decision-governance), [Orchestration](../../TOPICS.md#orchestration).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Order decisions by dependency

Charcoal proposes starting with product intent and hard limits, refining domain meaning with acceptance examples, and establishing writers and consumers before others depend on shared contracts. Build a walking skeleton with exact setup and check commands early enough for the check loop to guide development. Record consequential decisions when made and plan detection, rollout and recovery before release. This is a proposed sequence of dependencies, not an experimentally established order of documents.

[Charcoal, lines 3–13](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L3-L13).

### Some constraints can shape the first slice

Charcoal names counterexamples to a rigid “build first, decide later” rule. With persistent customer data, retention, deletion and undelete choices can constrain schemas before any feature ships; Google SRE, reviewer-reported, describes soft deletion with an undeletion interface and reports that most account-hijack deletion incidents surface within 60 days. Shared data needs a writer and owner; live migrations may require old and new clients to coexist. Tenant isolation, authorization and external service limits can also determine the first viable slice. Charcoal limits two cases: a project without persistent customer data need not design undeletion before its first slice, and a repository without users need not adopt a multi-release migration routine. Storage, tenancy, authorization and public APIs can be hard to reverse in a particular project, not universally. Charcoal draws on operational examples, not measured agent rework costs.

[Charcoal, lines 17–25](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L17-L25); [Google SRE data integrity](https://sre.google/sre-book/data-integrity/).

qualifies: [Defer speculative detail, not binding constraints](03-greenfield-context.md#defer-speculative-detail-not-binding-constraints) — Charcoal lines 17–25; if storage or access decisions foreclose recovery, treating them as reversible implementation details is unsafe.

### A walking skeleton tests integration

Charcoal uses Cockburn’s walking skeleton to mean tested production code connecting the main components. A disposable prototype resolves an isolated uncertainty; it need not survive into the product. Practitioner descriptions explain the difference but do not compare agent failure rates under these approaches.

[Charcoal, line 27](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L27); [Cockburn's account](https://codeclimate.com/legacy/kickstart-your-next-project-with-a-walking-skeleton); [Fowler](https://martinfowler.com/articles/programs-in-product-mode.html).

### Require evidence when the next choice needs it

Charcoal proposes resolving scope before commitment, behavior-changing ambiguity before implementation, ownership before shared use, affected behavior before merge and recovery before risky rollout. In [Ambig-SWE's first-three-turn detection comparison](../vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others), miss rates varied across three prompts and six models. GPT-4o supplied the user proxy; this does not establish that every project needs sequential approvals. Reviewer-reported field research describes extra planning and review costs alongside perceived reliability, not measured reliability gains.

[Charcoal, lines 31–39](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L31-L39); [Ambig-SWE](https://arxiv.org/html/2502.13069v3#S4.T2); [field research](https://arxiv.org/abs/2608.25202v5).

### Adjust scaffolding without changing acceptance

Charcoal defers speculative service splits, generic abstractions, exhaustive diagrams, a master implementation plan and future-phase specifications. Separately, it gives weaker models smaller slices, a concrete neighboring example and faster feedback; stronger models may explore more without relaxing acceptance. The recommendation draws on practice, not a tested threshold for model size or task breadth. Charcoal calls its sequence and gates a synthesis, not a controlled comparison.

[Charcoal, lines 41–47](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L41-L47); [C4](https://c4model.com/diagrams); [Shape Up](https://basecamp.com/shapeup/3.2-chapter-11).
