+++
id = "advance-execution-parallel-merging"
title = "Advance research on parallel agents and merging"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md"
kind = "research report"
date = "2026-12-11"
topics = ["orchestration", "state-concurrency-and-recovery", "verification"]
related = ["xia-2026-passes-alone-fails-together", "subramanian-2026-mergegym-lineage"]
+++

# Advance research on parallel agents and merging

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L15) dates this report series to 2026-12-11. The individual publication date is unknown.

Checked 2026-12-14 at the pinned revision. The report [reads sources as targeted summaries](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L3) unless it states otherwise, and mixes human-team studies with agent benchmarks. Revisit when execution data from parallel agents before review is available. Topics: [Orchestration](../../../TOPICS.md#orchestration), [State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [Verification](../../../TOPICS.md#verification).

## Evidence

### Clean text merges do not establish a working integration

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L5-L16) describes merge queues and speculative gating that test each change against the base it will land on. It summarizes Brun et al.'s 2013 study of human developers across nine open-source systems, grading it M. The report says a third of textually clean merges still broke the build or tests. Its breakdown of 5,355 merges in three systems (76% clean, 1% build failures, 6% test failures) does not yield that share, so the denominator is unclear. The evidence supports testing the combined state; it does not estimate agent failure rates. Methods and data were not independently checked; reproduction is unknown.

### Semantic interference rates cannot be transferred between samples

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L27) summarizes *Passes Alone, Fails Together* (arXiv 2609.25396). Constructed tasks on 12 Django helpers showed interference in 105 of 108 runs; mined Django pull-request pairs showed 1 event in 834 runs on 417 pairs. The authors say the constructed rate does not estimate practice and that review may hide collisions. Neither sample measures unreviewed parallel agent work. Separately, [MergeGym](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L22) (arXiv 2610.04779, abstract only) found that 47.3% of the textual conflicts among 715 real pull-request pairs occurred although the authored file sets were disjoint. The report grades both M to L; independent reproduction is unknown. Atlas reads both papers directly: [Xia et al.](../../xia-2026-passes-alone-fails-together.md#constructed-interface-changes-on-real-django-helpers-caused-interference-in-97-of-runs), whose figures match this summary, and [MergeGym](../../subramanian-2026-mergegym-lineage.md#nearly-half-of-textual-conflicts-occurred-between-pull-requests-with-disjoint-authored-files), from the full text. Each is the same study as summarized here, not independent evidence.
