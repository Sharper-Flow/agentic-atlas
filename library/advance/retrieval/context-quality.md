+++
id = "advance-retrieval-context-quality"
title = "Advance context-quality implications"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md"
kind = "research report"
date = "2026-12-13"
topics = ["context", "information-organization"]
related = ["advance-retrieval-naming", "charcoal-context-quality-cafes"]
+++

# Advance context-quality implications

## Scope and currency

Written 2026-12-13 with its two source reviews, the [CAFE(S) review](cafes-review.md) and the [context-inertia review](context-inertia.md); checked 2026-12-14. This is the Advance author's interpretation of those sources for Advance's design, not an experiment. New evidence about context quality or navigation may change the interpretation. Topics: [Context](../../../TOPICS.md#context), [Information organization](../../../TOPICS.md#information-organization).

## Evidence

### Smaller context must still be sufficient and faithful

The report proposes CAFE(S)'s five properties (clarity, actionability, fidelity, efficiency and security) as the meaning of "correct" in Advance's "cost of correct context", and warns that minimizing tokens can omit constraints. It left adoption to the project owner; Advance later approved this as a [working proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L168), an Advance decision with provisional mechanisms. The report treats short opt-in pointer files and always-loaded overviews as different interventions, so their opposite results are not a contradiction. [Interpretation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md#L5-L11), [comparison](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md#L29).

The comparison rests on a [Meta vendor report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/context-quality-and-context-engineering/01-cafes-acm-queue.md#L40): 59 opt-in files of about 1,000 tokens cut tool calls and tokens about 40% in preliminary tests on six tasks, with no baseline, model or variance stated. The Advance author opened Meta's post. Because the interventions differ, no controlled comparison is possible. Artifact status and independent reproduction are unknown. It **qualifies** [the naming review's account of navigation aids](naming.md#names-and-navigation-aids-have-different-evidence): placement and loading conditions matter as well as length.

supports: [Vendor case studies are not independent benchmarks](../../charcoal/17-context-quality-cafes.md#vendor-case-studies-are-not-independent-benchmarks) — Advance CAFE(S) review, line 40; both accounts report the same Meta precomputed-context case study, not independent evidence. Advance read Meta's post and reports six tasks and opt-in files; Charcoal reports it as cited in CAFE(S), describing a pipeline spanning multiple repositories and over 4,100 files. Both give about 40%.

This **extends** [Charcoal's account of the five CAFE(S) properties](../../charcoal/17-context-quality-cafes.md#five-properties-are-review-prompts-not-a-score) to Advance's proposed context design. The [Advance interpretation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md#L5-L11) and [Charcoal chapter](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#the-five-properties) interpret the same position paper, not independent evidence.
