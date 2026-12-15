+++
id = "advance-intent-gap-analysis"
title = "Advance research: elicitation gap analysis"
source = "https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis"
kind = "research report"
date = "2026-12-11"
topics = ["intent", "verification"]
related = []
+++

# Advance research: elicitation gap analysis

## Scope and currency

This multipart Advance report examines whether vector similarity can find gaps in elicited requirements; it describes no deployed service. Checked 2026-12-14 at the pinned Advance revision; new studies, reference sets or evaluations could change its conclusions. Topics: [Intent](../../../TOPICS.md#intent), [Verification](../../../TOPICS.md#verification).

## Evidence

### Similarity needs a reference and can mislead

The Advance [evidence review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/01-external-evidence.md#L15-L25) reports that Luitel et al. masked terms in 40 specifications with simulated omissions and recovered about 40% of withheld terms at 12.1% accuracy for the 50–50 split. A 57-student quasi-experiment on REVV-Light reported recall of 0.25 with the similarity tool against 0.37 by hand; the tool's incompleteness view was not evaluated. These are different tasks, not a head-to-head test of the proposed service. Every method found relied on some reference: withheld text, seeded omissions, a corpus or user roles.

The [review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/01-external-evidence.md#L39-L47) also reports that on NevIR, bi-encoder retrievers scored 6.8–11.1% on pairs differing by a negation, below the 25% random baseline. So an answer that is near a concern, such as an undecided retention question, can look covered without settling it. External papers were read through fetch summaries or abstracts; several figures were not cross-checked.

### Seeded omissions would compare the added value

The [experiment design](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/04-experiment.md#L3-L25) proposes removing 10–20% of user-owned clauses, freezing the catalogue, and comparing catalogue plus reviewer with and without ranked gap candidates. It would measure unique finds, precision, peak context and the owner's triage time. The design itself warns that [seeded gaps may be easier than real omissions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/04-experiment.md#L43-L44); nothing ran. Its stated clearance to run was later withdrawn by Advance decision [D-18, "No pilot yet"](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L140).

The report qualifies the [proposed gap finder](../../../experiences/advance-intent-gap-finding.md#context-and-choices) for the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md): candidate matches cannot establish completeness or authority. Independent reproduction, artifact status, service accuracy and real-user cost are unknown.
