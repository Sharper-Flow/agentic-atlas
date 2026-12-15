+++
id = "advance-intent-charcoal"
title = "Advance research: Charcoal and intent elicitation"
source = "https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation"
kind = "research report"
date = "2026-12-11"
topics = ["intent", "context"]
related = ["charcoal-research-and-elicitation-loops", "charcoal-greenfield-context", "chen-2026-reqclarifybench"]
+++

# Advance research: Charcoal and intent elicitation

## Scope and currency

This multipart Advance report reads Charcoal's specifications, skills, server code and research at a pinned revision; it does not select a technology. Checked 2026-12-14 against the Advance revision above. A new Charcoal revision or an evaluation of either tool could change its claims. Topics: [Intent](../../../TOPICS.md#intent), [Context](../../../TOPICS.md#context).

## Evidence

### Research recommends dispositions and dependency-ordered questions

The Advance [source read](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/03-how-charcoal-elicits.md#L5-L40) describes how Charcoal elicits requirements: a draft with explicit gaps, facts investigated rather than asked, dependency-ordered questions, and a required disposition for every catalogue concern. Charcoal's server checks that dispositions are recorded and acceptance checks exist. It cannot judge whether a dependency is real, whether coverage is complete or whether a check is good. Charcoal's specification allows grouping independent questions; its skills ask one at a time. The Advance author read these Charcoal files directly but ran nothing; independent reproduction is unknown.

### Better questions do not ensure better requirements

The Advance [summary of Charcoal's research](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/02-research-findings-and-evidence.md#L5-L18) reports that in Chen et al.'s ReqClarifyBench, the model with the lowest effective-question rate (0.196) produced the best requirement alignment (0.727). It also reports that a requirements draft improved generated code before any answer, and clarified requirements improved it further. The benchmark used simulated users, greenfield tasks and one coding model. The Advance author did not reread the papers; the figures come through Charcoal's research, which calls itself a synthesis, not a systematic review. Charcoal records ReqClarifyBench as read in full.

supports: [Question quality and final alignment can diverge](../../charcoal/08-research-and-elicitation-loops.md#question-quality-and-final-alignment-can-diverge) — Advance synthesis, lines 5–18; both accounts report the same Chen et al. ReqClarifyBench study, not independent evidence. Both give 0.196 and 0.727; Charcoal also names the models and reports that a model judge scored alignment.

supports: [Better questions did not guarantee a better requirements document](../../chen-2026-reqclarifybench.md#better-questions-did-not-guarantee-a-better-requirements-document) — Advance synthesis, lines 5–18; Advance is a secondary read via Charcoal of the same study, not independent evidence. Both report 0.196 and 0.727.

supports: [Drafting helped before the first answer](../../charcoal/08-research-and-elicitation-loops.md#drafting-helped-before-the-first-answer) — Advance synthesis, lines 5–18; both accounts report the same ReqClarifyBench study, not independent evidence. Charcoal's record gives the per-benchmark scores and notes the one-coding-model limit.

supports: [A requirements draft helped before clarification](../../charcoal/03-greenfield-context.md#a-requirements-draft-helped-before-clarification) — Advance synthesis, lines 5–18; both accounts summarize the same ReqClarifyBench result, not independent evidence. Charcoal also cautions that the result does not establish an optimal specification length.

This qualifies [Advance's elicitation design](../../../experiences/advance-intent-contract-elicitation.md#context-and-choices): question quality alone does not validate the resulting contract. The report finds [no outcome-tested stopping rule and no human-user replication](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/02-research-findings-and-evidence.md#L43-L47) of the clarification benchmarks. Charcoal's README reports that `/coal` and `/sear` ran on OpenCode but not on Claude Code; the Advance author did not run either ([source read](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/01-what-charcoal-is.md#L9)). Independent reproduction and Advance outcomes are unknown.
