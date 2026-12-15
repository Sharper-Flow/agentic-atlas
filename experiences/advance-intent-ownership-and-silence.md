# Advance: ownership and silent intent

Topics: [Intent](../TOPICS.md#intent), [Decision governance](../TOPICS.md#decision-governance)

## Context

These ownership questions belong to the [December 2026 Advance v2 redesign](advance-foundation.md#context), not the earlier Advance-to-Concord transition.

In December 2026, Advance explored how a coding agent should handle a material choice not settled by an Intent Contract. Advance's approved principle [P1](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L91) reserves to the project owner any contract-silent choice that changes outcome, cost or risk. A later [clarification](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L116-L122) says whoever owns the domain decides, with ownership set by responsibility, and calls for extensive up-front elicitation of owner decisions. It leaves unclear or straddling domains, and how ownership is recorded, to proposals.

## Choices and rationale

The [class-7 proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L13-L42) suggests applying existing constraints, then matching decision scope to ownership records. Agents would decide in agent-owned areas; an uncovered user-owned matter would be reserved for the owner, with reversible work continuing unpromoted and irreversible work denied. It proposes scoped records and short elicitation contexts to reconcile broad coverage with low peak context.

The proposal reads ownership as shrinking P1's silent-choice reservation to a small residue, but the agreement still states the broader P1 wording, and no Advance record shows that narrowing approved. Unknown ownership, inseparable cross-domain decisions, conflicting records and uncertain matches remain [open design cases](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L56-L65), not adopted rules.

The author proposes an [ownership pass, repository investigation, coverage grid and saturation signal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L29-L42), with an owner declaration. For an unowned area, the author suggests asking who owns it while reversible work proceeds unpromoted on a branch; a model judging an uncertain match may only add a reservation flag ([residue handling](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/reserved-class-7-contract-silent-decisions.md#L61-L64)). The cited clarification did not approve these mechanisms. The [Charcoal source read](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/charcoal-intent-elicitation/03-how-charcoal-elicits.md#L24-L29) cautions that recorded dispositions cannot prove every concern was identified.

## Outcome and uncertainty

This is documented design, not evidence of use or an accepted implementation. The proposal states that no study measures later contract silence and gives no expected rate; actual acceptance, effort, costs and independent reproduction are unknown. A revised agreement or a pilot could change the interpretation. The [Charcoal research record](../library/advance/intent/advance-intent-charcoal.md#evidence) supplies related background, not independent validation of this design.

## Derived lessons

None yet: an untested proposal, whose narrowing of P1 Advance never approved, cannot support a general lesson. The case does not bear on the [scope-change lesson](../lessons/advance-scope-changes.md): it matches decisions to ownership records but reports no case of a recorded set missing a later change.
