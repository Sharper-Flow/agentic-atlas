+++
id = "concord-architecture-docs-model"
title = "Concord: architecture reference and architectural plans"
source = "https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md"
kind = "research report"
date = "2026-11-03"
topics = ["information-organization", "context", "decision-governance"]
related = ["charcoal-architecture-documentation", "charcoal-plans-versus-durable-docs", "charcoal-sources"]
+++

# Concord: architecture reference and architectural plans

## Scope and currency

Report dated 2026-11-03; last checked 2026-12-15. The report explicitly says it is [not adopted](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md#L1-L17) and changes no law or runtime. No acceptance or effectiveness follows from publication. Check later decisions separately. Topics: [Information organization](../../TOPICS.md#information-organization), [Context](../../TOPICS.md#context), [Decision governance](../../TOPICS.md#decision-governance).

## Evidence

### Architecture reference describes the delivered system

[Concord](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md#L62-L126) proposes a short overview and optional domain references for real reader questions. [C4](https://c4model.com/diagrams) advises using only diagram levels that add value, usually context and containers. [Diátaxis](https://diataxis.fr/reference/) describes reference as neutral system-led description; Concord deliberately keeps concise rationale near boundaries rather than separating explanation ([report](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md#L143-L152)). This is a design choice, not a measured gain. The report says agent reliance, retrieval cost and maintenance cost are [unmeasured](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md#L39-L41); independent reproduction is unknown. It **extends** [Charcoal's architecture guidance](../charcoal/06-architecture-documentation.md#connect-architecture-invariants-to-owners-and-checks) with a proposed authority boundary, not independent efficacy evidence.

### Route lasting plan outputs before delivery

[Concord](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md#L199-L257) proposes keeping plans temporary while routing obligations, delivered structure, rationale and vocabulary to their respective enduring homes. [arc42](https://faq.arc42.org/questions/B-16/) distinguishes volatile project documents from long-lived system documentation. Concord cites MADR for decision context and options, and a practitioner account of design docs for goals, non-goals and alternatives; Atlas did not check those two sources here. The routing and the report's [editorial word targets](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/architecture-docs-model.md#L154-L173) are judgment, not tested thresholds; no loss or improvement was measured. This **supports** [Charcoal's plan distinction](../charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics) as a similar proposal, not an independent outcome study.
