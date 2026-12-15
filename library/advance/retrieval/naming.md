+++
id = "advance-retrieval-naming"
title = "Advance review of naming and hierarchy evidence"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/02-naming-grouping-and-hierarchy-evidence.md"
kind = "research report"
date = "2026-12-11"
topics = ["information-organization"]
related = ["advance-retrieval-graph-retrieval", "charcoal-architecture-documentation"]
+++

# Advance review of naming and hierarchy evidence

## Scope and currency

Advance review dated 2026-12-11, checked 2026-12-14; it applies to the cited code and navigation tasks rather than all agent work. New primary studies or corrections would change the assessment. Topic: [Information organization](../../../TOPICS.md#information-organization).

## Evidence

### Names and navigation aids have different evidence

The Advance author reports studies in which misleading identifiers hurt code summarization, completion and code search more than anonymous names did. Separately, always-loaded repository context files raised cost and did not shorten the path to relevant files, while a short description per file improved file localization. The review finds no evidence that grouping by feature beats technical layers, or that tests kept beside their code improve agent outcomes. [Reported results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/02-naming-grouping-and-hierarchy-evidence.md#L7-L20), [gaps](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/02-naming-grouping-and-hierarchy-evidence.md#L29-L38).

For context files, the review reports Gloaguen et al.: cost up to 19–23% higher and about three more steps; model-written files lowered success by 0.5–2%, developer-written files raised it by about 4% except with Claude Code. It reports Lulla et al.: a root AGENTS.md cut median wall time 28.6% and output tokens 16.6%, with input tokens unchanged and correctness not measured.

supports: [Context-file costs and speed are different outcomes](../../charcoal/06-architecture-documentation.md#context-file-costs-and-speed-are-different-outcomes) — Advance review, lines 12–13; both are secondary accounts of the same Gloaguen et al. and Lulla et al. studies, not independent evidence. The Lulla figures match. For Gloaguen, Charcoal reports a 20–23% cost increase for generated files and a 2.4% developer-written gain that was not significant; Advance reports about 4%. Charcoal read Gloaguen's primary text; Advance read summaries.

This is secondary evidence. The author read about half the studies through a summarizing fetch tool and took the rest from an earlier round's file; nobody read the original papers line by line. Independent reproduction and artifact status are unknown. The author's explanation, that on-demand per-unit pointers help while always-loaded prose does not, is a hypothesis, not a controlled comparison. The [graph retrieval review](graph-retrieval.md#retrieval-families-have-different-failure-modes) shares some underlying studies and is not independent confirmation.
