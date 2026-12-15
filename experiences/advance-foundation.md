# Advance's foundational harness design

Topics: [Intent](../TOPICS.md#intent), [Context](../TOPICS.md#context), [Information organization](../TOPICS.md#information-organization), [Decision governance](../TOPICS.md#decision-governance)

## Context

In December 2026, the Advance v2 TurboGoost redesign attempted to define a successor
agentic engineering harness before choosing its implementation. The
[core index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/README.md#L5-L35)
separated agreements from proposals, hypotheses, open questions and living
synthesis. The [foundation index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/foundation/README.md#L1-L8)
identified the foundational consolidation as the project's authority and the
project-settings mirror as subordinate to the settings. These are historical
design records, not runtime evidence or decisions for Atlas.

This design came after [Concord's July–August design and bootstrap](advance-to-concord.md#context) and Advance's [October recommendation of Concord](advance-to-concord.md#outcome-and-cost). The [earlier replacement history](../syntheses/why-we-replaced-our-harnesses.md#from-advances-repair-burden-to-concord) does not establish why the later redesign began. The v2 [agreements](advance-agreements.md#choices-and-rationale) identify Concord as a comparison and TurboGoost as an intended successor, not a selected base.

## Choices and rationale

The [foundational consolidation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/foundation/foundational-conversation-2026-12-10.md#L3-L24)
reconstructed three interacting concerns: intent and governance, adaptive
engineering, and verification and learning. It cautioned that the names were
not verified as the original framework. It separated a user-governed [Intent
Contract](../concepts/glossary.md#intent-contract) from an agent-governed [Engineering Plan](../concepts/glossary.md#engineering-plan), and separated authority,
durability, enforcement, scope and change control. Git could record evolution
but could not itself enforce approval. Agents could investigate and suggest
changes without silently overriding protected intent.

The same design made durable information independent of transient model
context. Mandatory constraints would be delivered by scope rather than
relying only on semantic retrieval; fresh contexts could replace irrelevant
context without assuming selective erasure. The minimum had to remain
sufficient, including exceptions and dependencies. Tiered routing through
deterministic logic, smaller models, stronger reasoning and human judgment
was a hypothesis, not a selected architecture.

## Example: a stale permission in the instruction mirror

The [instructions mirror](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/foundation/project-instructions-draft.md#L1-L16)
described a theoretical design, a provisional base harness and an earlier
experiment clearance. The mirror itself marks that clearance superseded.
The [replacement-lines proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/foundation/project-instructions-replacement-lines-2026-12-12.md#L1-L14)
recorded the later no-pilot position but said the settings owner had to make
the change. The [resume record](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/foundation/conversation-resume.md#L8-L18)
also warned that the live instructions retained the older permission. Its
current-state counts, 94 open and 18 answered decisions, predate the
[decision list's](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/open-questions/decisions-for-jon.md#L3-L3)
later 74 open and 38 answered, so the resume record was itself a dated
snapshot.

This documents a conflicting instruction mirror and a proposed reconciliation,
not proof the live settings were corrected. The [agreements experience](advance-agreements.md#later-answers-and-working-proposals)
tracks the resulting design status and further revisions.

## Outcome and cost

The source records a design direction and unresolved questions, including
mandatory-rule completeness, stale information, promotion, enforcement and
context cost; it does not report a completed harness or an accepted operational
result. Attempts, acceptance criteria applied in practice, human effort and
total cost are unknown. See the [open questions and evidence boundary](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/foundation/foundational-conversation-2026-12-10.md#L26-L37).

## Uncertainty and follow-up

These contemporaneous, internally authored notes are strong evidence of the
documented design and weak evidence of adoption or effectiveness. Independent
reproduction and operational outcomes are unknown. Revisit when later
implementation, settings history or independent evaluation is available; the
links above refer to the fixed source revision, not current project authority.

## Derived lessons

The [lesson on stale instructions](../lessons/recovery-does-not-correct-instructions.md#observations-and-explanation)
distinguishes reporting a mismatch from correcting it. The mirror marked the
permission as superseded; the proposal does not show that the settings owner
changed the live instructions.
