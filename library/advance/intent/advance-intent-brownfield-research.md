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

This multipart research report considers existing repositories and empty projects. Checked 2026-12-14 at the pinned Advance revision; new recovery studies, changed repository practices or a real bring-up could change the assessment. Topics: [Intent](../../../TOPICS.md#intent), [Adoption](../../../TOPICS.md#adoption), [Security and trust](../../../TOPICS.md#security-and-trust).

## Evidence

### Repository evidence needs evaluation before becoming intent

The [evidence review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L17-L24) reports that a nine-project Java benchmark omitted 49–64% of user-goal use cases. A separate enterprise report extracted 1,612 business rules from 14 services using static analysis and model-assisted wording, but reported no precision or recall and missed runtime-only behavior. The evidence favors using recovered behavior as a lead rather than assuming a complete intent inventory.

### Existing checks can guide incremental adoption

The [review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L42-L57) describes code-review findings on changed code and promoting checks to compile errors after existing instances were fixed. The reported practice comes from one large organization, not a trial of first-touch agent adoption. CODEOWNERS and authorship are maintenance signals, not established decision ownership; their applicability varies.

Most external evidence was read through summaries. The [carry-over analysis](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/02-concord-carry-over.md#L1-L20) used an earlier partial Concord read and leaves product-repository contents unverified. This qualifies [the bring-up design](../../../experiences/advance-intent-brownfield-start.md#context-and-choices): discovered behavior does not establish intended behavior. The [review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/brownfield-and-cold-start/01-evidence.md#L69-L76) found no first-touch-versus-inventory comparison. Functional artifact status and independent reproduction are unknown.
