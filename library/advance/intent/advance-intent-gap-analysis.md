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

This multipart report examines requirement-gap detection, not a deployed service. Checked 2026-12-14 at the pinned Advance revision; new studies, reference sets or evaluations could change its conclusions. Topics: [Intent](../../../TOPICS.md#intent), [Verification](../../../TOPICS.md#verification).

## Evidence

### Similarity needs a reference and can mislead

The [evidence review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/01-external-evidence.md#L15-L25) reports a masked-term experiment on 40 specifications with simulated omissions: about 40% coverage at 12.1% accuracy for the 50–50 split. A 57-student quasi-experiment reported ambiguity-detection recall of 0.25 with a similarity tool versus 0.37 manually; the tool's incompleteness view was not evaluated. These are different tasks, not a head-to-head evaluation of the proposed service.

The [review](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/01-external-evidence.md#L39-L47) also reports poor bi-encoder performance on negation pairs. Nearness can map an undecided answer to a concern without settling it. External papers were read through summaries or abstracts; several figures were not cross-checked.

### Seeded omissions would compare the added value

The [experiment design](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/04-experiment.md#L8-L25) proposes removing 10–20% of user-owned clauses, freezing the catalogue, and comparing catalogue plus reviewer with and without ranked gap candidates. It would measure unique finds, precision, peak context and human triage time. Seeded gaps may be easier than genuine omissions; the source says nothing ran. The later [no-pilot decision](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L138-L140) supersedes its stated clearance.

The report qualifies [Advance's proposed gap finder](../../../experiences/advance-intent-gap-finding.md#context-and-choices): candidate matches cannot establish completeness or authority. Independent reproduction, functional artifact status, service accuracy and real-user cost are unknown.
