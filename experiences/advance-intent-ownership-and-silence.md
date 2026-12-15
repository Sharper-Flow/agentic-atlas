# Advance: ownership and silent intent

Topics: [Intent](../TOPICS.md#intent), [Decision governance](../TOPICS.md#decision-governance)

## Context

In December 2026, Advance explored how a coding agent should handle a material choice not settled by an Intent Contract. The [agreement](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L89-L98) reserves contract-silent choices affecting outcome, cost or risk. A later [clarification](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L110-L123) says responsibility determines domain ownership and calls for extensive early elicitation; the handling of unclear or straddling domains remained proposed.

## Choices and rationale

The [class-7 proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L13-L42) suggests applying existing constraints, then matching decision scope to ownership records. It would have agents decide in agent-owned areas, ask about uncovered user-owned matters, and keep irreversible work on hold. It proposes scoped records and short elicitation contexts to reconcile broad coverage with low peak context.

The proposal interprets ownership as narrowing the earlier silent-choice reservation; the agreement still states the broader P1 wording. The record does not establish approval of that narrowing. Unknown ownership, inseparable cross-domain decisions, conflicting records and uncertain matches remain [open design cases](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L56-L65), not adopted rules.

The author proposes an [ownership pass, repository investigation, coverage grid and saturation signal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L29-L42), with an owner declaration. For an unowned area, the author suggests asking who owns it while reversible work remains unpromoted; an uncertain match may only add a reservation flag. These mechanisms were not approved by the cited clarification. The [Charcoal source read](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/03-how-charcoal-elicits.md#L24-L29) cautions that recorded dispositions cannot prove every concern was identified.

## Outcome and uncertainty

This is documented design, not evidence of use or an accepted implementation. The proposal acknowledges no measured rate for later contract silence; actual acceptance, effort, costs and independent reproduction are unknown. A revised agreement or a pilot could change the interpretation. The [Charcoal research record](../library/advance/intent/advance-intent-charcoal.md#evidence) supplies related background, not independent validation of this design. No derived lesson is warranted from an untested case alone.
