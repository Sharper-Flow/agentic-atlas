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

The report surveys merging and reconciling child-agent output, dated 2026-12-09. This record checked the pinned report on 2026-12-14. New aggregation methods, source revisions and evaluations of partial-result merging can change the conclusions. Topics: [orchestration](../../../TOPICS.md#orchestration), [verification](../../../TOPICS.md#verification), [information organization](../../../TOPICS.md#information-organization).

## Evidence

### Selection evidence does not settle partial-result merging

The report describes 210 runs over 42 tasks: a diverse-model team with judge selection achieved a bias-corrected win rate of 0.810 against a single-call baseline, compared with 0.179 for single-round synthesis. Independent-judge rescoring reduced the reported win rates by 53–67% while preserving their ordering. These are single-round whole-answer comparisons with judge and agent overlap, not a demonstration that selecting one answer merges complementary subtasks. Models, budget, human acceptance and total cost are unspecified in the report excerpt; independent reproduction and artifact functionality are unknown. All numbers came through a summarizing fetcher rather than direct PDF reading. [Report, results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L95-L109); [verification gap](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L441-L465).

### Similar text does not identify independent evidence

The report describes a synthetic, single-task study where text-only deduplication could not reliably distinguish rewordings of the same source from independent evidence, while provenance-aware aggregation restored interval coverage. The report also says another study of four models found models gave a forwarded copy 0.06–0.42 of the weight of a new reading, rather than none; its abstract was confirmed but its full text was unread. These results motivate tracking evidence ancestry, not treating agreement between agents as independent replication. Source quality is limited by synthetic data, a small model in the first study, and summary-only access; independent reproduction and artifact functionality are unknown. Reliable provenance from agents remains unresolved. [Report, findings](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L110-L121); [open question](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/09-result-synthesis.md#L288-L308).
