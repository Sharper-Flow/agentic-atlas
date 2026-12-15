# Advance: finding gaps in elicited intent

Topics: [Intent](../TOPICS.md#intent), [Verification](../TOPICS.md#verification)

## Context and choices

This proposal belongs to the [December 2026 Advance v2 redesign](advance-foundation.md#context), not the earlier Advance-to-Concord transition.

The December 2026 [gap-finder proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/elicitation-gap-finder-proposal-2026-12-11.md#L1-L14) responds to an interest in comparing answers and understandings. Its author argues that similarity cannot expose an absent concern without a reference set, and that similarity can confuse opposing statements. The associated [research report](../library/advance/intent/advance-intent-gap-analysis.md#evidence) reports limited, often simulated evidence and no direct comparison with a checklist plus independent reviewer.

The [proposed design](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/elicitation-gap-finder-proposal-2026-12-11.md#L16-L37) layers a concern catalogue, implication map, vector matching, divergent readings, reference examples and critique. A service could raise candidates but could not close a gap, assign ownership or suppress a question. The author suggests comparing it with a catalogue and independent reviewer on seeded omissions before further investment.

The [analysis of gap kinds](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/02-what-vectors-can-and-cannot-reveal.md#L10-L21) distinguishes missing catalogue concerns, implied concerns, ambiguous interpretations and contradictions. A genuinely novel concern absent from all references remains invisible. Divergent readings can produce false splits from harmless paraphrases, and independent interpretation calls multiply total token cost even when each request is small ([options and costs](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/elicitation-gap-analysis/03-options-costs-and-service-shape.md#L5-L28)).

## Outcome and uncertainty

Advance records vector analysis as the owner's [strong inclination, not a selected method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L130). The proposal's decision-rule thresholds are suggested defaults, not measured results. Advance decision [D-18, "No pilot yet"](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L140) superseded the earlier clearance to run the seeded-omission experiment; nothing ran. Actual accuracy, acceptance, cost and independent reproduction remain unknown.

## Uncertainty and follow-up

Whether the layered gap finder adds anything over a catalogue and an independent reviewer is untested, as are its false splits and token cost. Revisit if the seeded-omission comparison runs or the owner selects a gap-finding method.

## Derived lessons

None yet. This is one unrun proposal; its limit, that a concern absent from every reference stays invisible, concerns requirement discovery rather than recorded dependency sets, so it does not bear on the [scope-change lesson](../lessons/advance-scope-changes.md). A lesson would need the proposed comparison or another case.
