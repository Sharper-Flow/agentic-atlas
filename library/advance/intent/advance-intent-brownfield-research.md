+++
id = "advance-intent-brownfield-research"
title = "Advance research: brownfield and cold start"
source = "https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start"
kind = "research report"
date = "2026-12-11"
topics = ["intent", "adoption", "security-and-trust"]
related = []
+++

# Advance research: brownfield and cold start

## Scope and currency

This multipart research report for the December 2026 Advance v2 redesign considers how an agent harness should start on an existing repository or an empty project. Checked 2026-12-14 at the pinned Advance revision; new recovery studies, changed repository practices or a real bring-up could change the assessment. Topics: [Intent](../../../TOPICS.md#intent), [Adoption](../../../TOPICS.md#adoption), [Security and trust](../../../TOPICS.md#security-and-trust).

## Evidence

### Repository evidence needs evaluation before becoming intent

The Advance [evidence review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L17-L24) reports that, on the UCRBench benchmark of nine Java projects, models omitted 49–64% of user-goal use cases. A separate enterprise report extracted 1,612 business rules from 14 services with static analysis and model-assisted wording. It reported no precision or recall and missed runtime-only behavior. The review concludes that recovered behavior is a lead for drafting, not a complete intent inventory. Both sources were read as fetch summaries.

### Existing checks can guide incremental adoption

The [review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L42-L57) cites Sadowski et al.'s account of Google's static analysis: findings shown only on changed code in review, and a check promoted to a compile error only after existing instances were fixed. That is one large organization's practice, read as a summary, not a trial of agent adoption on first touch. The review treats CODEOWNERS entries and authorship as maintenance signals, not evidence of who owns a decision; their applicability varies.

The cited work is Sadowski et al., “Lessons from building static analysis tools at Google” ([review, line 53](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L53)), not the distinct Sadowski et al. study “Modern code review: a case study at Google.” The shared author and organization do not establish a shared study.

Most external evidence was read through summaries. The [carry-over analysis](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/02-concord-carry-over.md#L1-L20) relies on an earlier read of about 13 of Concord's 113 decision records and leaves product-repository contents unverified. This qualifies [the bring-up design](../../../experiences/advance-intent-brownfield-start.md#context-and-choices): discovered behavior does not establish intended behavior. The [review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L73-L76) found no study comparing adoption on first touch with an up-front inventory. Artifact status and independent reproduction are unknown.
