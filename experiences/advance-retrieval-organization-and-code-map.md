# Advance: organizing information and designing a code map

Topics: [Information organization](../TOPICS.md#information-organization), [Context](../TOPICS.md#context)

## Context

In December 2026, Advance investigated how names, hierarchy and navigation could make both a harness and its outputs discoverable. The project distinguished durable material from back-stock and treated the size of context visible in one request as a leading measure, without sacrificing necessary constraints. The agreements also require deterministic delivery of mandatory rules; retrieval is evidence, not authority. [Agreements](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L17-L28), [information architecture](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L54-L67), [measure and tiers](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L101-L114).

## Choices and rationale

The initial [structure proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/structure-as-information-2026-12-11.md#L8-L45) proposed records beside the code and a derived, read-only navigation tool. Its later naming proposal refined that design with shallow, meaning-based grouping, stable identifiers, indexes, predictable paths and a code map returning bounded pointers. It distinguished extracted structural relationships from inferred ones and kept mandatory rule delivery separate from search. These conventions were proposals, not measured results. [Naming and map design](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/naming-placement-and-code-map-2026-12-11.md#L34-L49), [layers and queries](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/naming-placement-and-code-map-2026-12-11.md#L136-L179).

The proposed scope-by-folder mechanism does not make a directory an authority: Advance's P10 separates folder predicates, role capability ceilings and task scope. The later record reconciles the earlier host-protection wording with a local pre-merge gate and a host backstop; the protective mechanism remains a design question, not a proven boundary. [P10](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L97-L99), [protection reconciliation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L137-L155). See also the [folder responsibility report](../library/advance/retrieval/folder-responsibility.md#folder-is-a-predicate-not-an-authority).

## Example: selecting a map without assuming graph traversal is complete

The [build-or-adopt proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/code-map-build-wrap-or-adopt-2026-12-12.md#L8-L25) separated inexpensive name-level indexing from cross-file resolution. A small first-party comparison found uncapped hub results and missed graph call sites; the [measurement record](../library/advance/retrieval/code-map-measurement.md#one-repository-exposed-output-and-resolution-limits) describes the limits. The subsequent [omp-specific proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/code-map-on-omp-2026-12-12.md#L8-L12) revised the lean toward a thin map plus language-server resolution, conditional on omp remaining the base. It proposed capped results and freshness stamps, not an established performance guarantee. [Options and unknowns](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/code-map-on-omp-2026-12-12.md#L49-L78).

## Example: a pilot design, not a pilot result

The [pilot proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/semantic-organization-measures-and-pilot-2026-12-11.md#L61-L107) paired identical tasks and stores, compared default, restricted and oracle briefs, and proposed measuring tokens to locate and peak context subject to correct-location and wrong-item-use gates. A cap ladder would test delivery against uncapped runs rather than treating the correlation between long contexts and failure as causal. It estimated 160–310 million input tokens and acknowledged that one repository and a small paired sample would limit inference. [Costs and threats](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/semantic-organization-measures-and-pilot-2026-12-11.md#L104-L132).

The separate [static demonstration](../library/advance/retrieval/static-organization.md#static-index-paths-do-not-measure-agent-lookup) measured a snapshot, not agent performance. The project subsequently confirmed no pilot during design; neither the planned model-free pilot block nor model runs are authorized by that proposal. [Pilot hold](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L156-L166).

## Outcome and cost

Later decisions approved provisional working proposals for code and records in the map, deferred model-built concept edges until a measured miss, placed intent and rules beside code, and selected name-level-first navigation with exact resolution for relevant task kinds and pinned external tools behind project-owned verbs. Search by meaning when needed and a context-quality lens also became working proposals. These do not establish implementation or effectiveness. [Later decisions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L168-L170).

The [context-quality review](../library/advance/retrieval/cafes-review.md#context-fitness-is-broader-than-brevity) explains the lens; its properties are not a measured score. The [context-inertia review](../library/advance/retrieval/context-inertia.md#resetting-a-context-is-a-hypothesis-not-a-universal-threshold) describes an unvalidated reason to consider fresh contexts within longer tasks.

No acceptance result, total engineering effort, total cost or independent reproduction is reported for this design case. The [retrieval research](../library/advance/retrieval/graph-retrieval.md#retrieval-families-have-different-failure-modes) qualifies any assumption that a graph always improves outcomes; its cited studies are mostly second-hand summaries.

## Uncertainty and follow-up

The design has not established that its conventions reduce effort at equal delivery quality, that name-level edges suffice, or that a chosen protection mechanism meets the boundary. Revisit after authorized matched evaluations or a material change in the design or source revision.

## Derived lessons

None yet: this case records proposals and a small measurement, not enough evidence to claim a transferable outcome.
