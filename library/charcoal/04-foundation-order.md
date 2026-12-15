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

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Adoption](../../TOPICS.md#adoption), [Decision governance](../../TOPICS.md#decision-governance), [Orchestration](../../TOPICS.md#orchestration).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Order decisions by dependency

Charcoal proposes starting with product intent and hard limits, refining domain meaning with acceptance examples, and establishing writers and consumers before others depend on shared contracts. Record consequential decisions when made and plan detection, rollout and recovery before release. This is a proposed sequence of dependencies, not an experimentally established order of documents.

[Charcoal, lines 3–13](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L3-L13).

### Data recovery can precede the first slice

Retention, deletion and recovery choices can constrain schemas before any feature ships. Shared data needs a writer and owner; live migrations may require old and new clients to coexist. Tenant isolation and external service limits can also determine the first viable slice. Charcoal draws on operational examples, not measured agent rework costs.

[Charcoal, lines 17–25](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L17-L25).

qualifies: [Deferring detail can also go too far](03-greenfield-context.md#deferring-detail-can-also-go-too-far) — If storage or access decisions foreclose recovery, treating them as reversible implementation details is unsafe.

### A walking skeleton tests integration

Charcoal uses Cockburn’s walking skeleton to mean tested production code connecting the main components. A disposable prototype resolves an isolated uncertainty; it need not survive into the product. Practitioner descriptions explain the difference but do not compare agent failure rates under these approaches.

[Charcoal, lines 27–27](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L27-L27); [Cockburn's account](https://codeclimate.com/legacy/kickstart-your-next-project-with-a-walking-skeleton); [Fowler](https://martinfowler.com/articles/programs-in-product-mode.html).

### Require evidence when the next choice needs it

Charcoal proposes resolving scope before commitment, behavior-changing ambiguity before implementation, ownership before shared use, affected behavior before merge and recovery before risky rollout. Ambig-SWE shows agents can miss ambiguity, not that every project needs sequential approvals. Field reports describe extra planning and review effort alongside perceived reliability, not measured reliability gains.

[Charcoal, lines 31–39](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L31-L39).

### Adjust scaffolding without changing acceptance

Charcoal favors narrow slices, adjacent examples and short feedback loops for weaker agents rather than speculative service splits, exhaustive diagrams or a master plan. The recommendation draws on practice, not a tested threshold for model size or task breadth. The proposed gates have not been compared as a package.

[Charcoal, lines 41–47](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md#L41-L47); [C4](https://c4model.com/diagrams); [Shape Up](https://basecamp.com/shapeup/3.2-chapter-11).
