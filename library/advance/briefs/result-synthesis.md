+++
id = "advance-briefs-result-synthesis"
title = "Advance research on synthesizing agent results"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md"
kind = "research overview"
date = "2026-12-09"
topics = ["orchestration", "verification", "information-organization"]
related = []
+++

# Advance research on synthesizing agent results

## Scope and currency

This 2026-12-09 Advance brief surveys how a parent agent merges, deduplicates and reconciles child-agent output. This record checked the pinned brief on 2026-12-14. The brief's author obtained every figure through a page fetcher that summarizes, not by reading the papers. New aggregation methods, paper revisions or evaluations of partial-result merging could change the conclusions. Topics: [orchestration](../../../TOPICS.md#orchestration), [verification](../../../TOPICS.md#verification), [information organization](../../../TOPICS.md#information-organization).

## Evidence

### Selection evidence does not settle partial-result merging

The brief reports a study by Maryanskyy et al. (arXiv 2603.20324) of 210 runs over 42 tasks. Against a single-call baseline, a diverse-model team with judge selection reached a bias-corrected win rate of 0.810; single-round synthesis reached 0.179. A same-family team with a judge scored 0.512, near chance, and majority vote on the diverse team scored 0.496. Rescoring by an independent judge cut win rates by 53–67% but kept their order. The brief grades the evidence moderate and notes judge and agent overlap. These are single-round choices among whole answers; the brief says no study it found tests merging partial results from different subtasks. Models, budget, human acceptance and total cost are not stated; independent reproduction and artifact functionality are unknown. [Brief, scope caution and results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L95-L109); [open question](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L307-L308); [read method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L441-L465).

### Similar text does not identify independent evidence

The brief reports a synthetic, single-task study by Bara (arXiv 2609.01873) using a Haiku-class model. Rationale-embedding deduplication changed its cluster count by +1.425 for pure rewording but only +0.040 for a fourfold change in true ancestry. Naive aggregation's 95% interval coverage fell from 0.94 to 0.26 when 32 reports shared one root; provenance-aware aggregation restored about 0.94–0.95. A separate study by Gao et al. (arXiv 2610.06192) found four models gave a forwarded copy 0.06–0.42 of the weight of a new reading; only its abstract was read. The brief grades the first study weak and the second moderate. These results motivate tracking evidence ancestry rather than counting agreement between agents as independent support. How to obtain reliable provenance from agents that may misreport sources remains open; independent reproduction and artifact functionality are unknown. [Brief, summary figures](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L11-L14); [strength grades](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L48-L57); [findings](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L110-L121); [open questions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L298-L306).
