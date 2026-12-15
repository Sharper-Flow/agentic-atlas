+++
id = "advance-intent-charcoal"
title = "Advance research: Charcoal and intent elicitation"
source = "https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation"
kind = "research report"
date = "2026-12-11"
topics = ["intent", "context"]
related = []
+++

# Advance research: Charcoal and intent elicitation

## Scope and currency

The multipart report describes a source read of Charcoal at a pinned revision, not a technology selection. Checked 2026-12-14 against the Advance revision above; a new source revision or evaluation could change its claims. Topics: [Intent](../../../TOPICS.md#intent), [Context](../../../TOPICS.md#context).

## Evidence

### Research recommends dispositions and dependency-ordered questions

The [source read](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/03-how-charcoal-elicits.md#L5-L29) describes a draft with explicit gaps, a distinction between discoverable facts and user decisions, dependency ordering and a disposition for every catalogue concern. The server checks recorded dispositions and the presence of acceptance checks; it cannot establish true dependency, semantic completeness or check quality. Charcoal permits independent questions to be grouped in its specification, while its skills ask one at a time.

### Better questions do not ensure better requirements

The [research synthesis](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/02-research-findings-and-evidence.md#L5-L18) reports that ReqClarifyBench's model with the lowest effective-question rate produced the best requirement alignment. It also reports improvements from drafted and clarified requirements, but used simulated users, greenfield tasks and one coding model. The Advance author did not reread the external papers: the findings pass through Charcoal's non-systematic synthesis, whose own source checks vary.

This qualifies [Advance's elicitation design](../../../experiences/advance-intent-contract-elicitation.md#context-and-choices): question quality alone does not validate the resulting contract. The report notes no tested outcome-based stopping rule or human-user replication of the clarification benchmarks. Charcoal's README reports that two commands ran on OpenCode but not Claude Code; the Advance researcher did not independently run them ([source read](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/01-what-charcoal-is.md#L5-L13)). Independent reproduction and actual Advance outcomes are unknown.
