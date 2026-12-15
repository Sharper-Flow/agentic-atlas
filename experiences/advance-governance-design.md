# Advance's governance design: mechanisms and evidence gaps

Topics: [Decision governance](../TOPICS.md#decision-governance),
[Verification](../TOPICS.md#verification),
[Information organization](../TOPICS.md#information-organization)

## Context

These proposals belong to the [December 2026 Advance v2 redesign](advance-foundation.md#context), not the earlier Advance-to-Concord transition.

In December 2026, Advance turned the intent and governance direction into
candidate mechanisms for TurboGoost. The
[proposal index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/README.md#L1-L15)
distinguishes the approved proposal set and revisable working skeleton from
unapproved additions. The companion
[agreements case](advance-agreements.md#example-bounded-authority-and-promotion)
records the approval scope; this case examines the rationale, alternatives and
unresolved joins. Neither case records an implemented system or Atlas policy.

## Example: authority without self-classification

The [P1–P10 rationale](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/proposals-for-jon-2026-12-11.md#L7-L71)
argued that a small reserved list limits review burden but can miss novel risks
or be gamed. It proposed classifying observable changes outside the proposer,
parking unresolved reserved choices, and making stop easier than resumption.
For exploration, the proposed second implementation pass traded effort for
less prototype carryover; its agent-specific evidence was weak. A short P9
points to the P10 hybrid rather than specifying a separate mechanism.

The authors preferred a folder as a [scope predicate](../concepts/glossary.md#scope-predicate), a role as a [capability
ceiling](../concepts/glossary.md#capability-ceiling), and a task as a declared [working set](../concepts/glossary.md#working-set). They identified cross-folder
work, shell-mediated edits, compaction and writable manifests as challenges.
Independent verification was meant to avoid self-attestation, not to establish
independence merely by adding a second model. The
[transfer-screen research](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence)
corrects the cited model-comparison claim and reports false-block risk.

## Example: a skeleton rather than proven architecture

The [sixteen-piece skeleton](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/recommended-design-proposal-v0.1.md#L9-L27)
connected versioned records, scoped delivery, independent checks, promotion,
conflict handling, orchestration and instrumentation. The rationale separated
mandatory delivery from semantic discovery and put enforcement outside the
model, at the repository host, CI and operating system. The later
[hooks-only D-14 choice](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L138-L138)
ran agents directly on the owner's machine behind hooks instead of the
recommended disposable container or virtual machine per run, so shell commands
can bypass path controls. The skeleton's
semantic-organization piece cited a study in which cleaner repositories
reduced tokens and revisits but left pass rate unchanged. Each piece named
unvalidated dependencies, including scope accuracy,
the actual prompt hook, brief fidelity and tamper resistance. The
[cost discussion](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/recommended-design-proposal-v0.1.md#L36-L49)
did not measure candidate-harness baseline overhead or coding adherence as a
function of rule count. Its validation list was proposed work, not results;
the subsequent no-pilot decision is recorded in the agreements case.

[Constraint-delivery research](../library/advance/governance/constraint-delivery.md#delivery-scope-correctness-and-obedience-are-different-questions)
qualifies the skeleton's manifest: checking what was sent against a calculated
set does not prove the set is correct or that the agent obeyed it.

## Example: joins and invalidation remained proposals

The unapproved [architecture additions](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/architecture-additions-proposals-2026-12-11.md#L5-L28)
proposed N1–N5 as responsibility grouping, a base-harness checklist, record
catalogue, non-mandatory lifecycle map and enforcement placement. N6's
promotion-derived tier was later superseded; N7 tracked joins without
duplicating the gap list. N8 proposed context budgets and guardrails; N9
described a candidate harness configuration with unverified hooks and
inheritance. N10 proposed ownership-first handling of silent intent, while
N11 proposed ownership records and scoped elicitation. N12 pointed to later
join proposals rather than creating another copy. The risks included turning
grouping into fixed services, fixed workflow or insufficient context.

The unapproved [round-eight proposals](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/research-gap-proposals-2026-12-11.md#L5-L37)
proposed clause-level [invalidation](../concepts/glossary.md#invalidation) and re-verification of affected work,
keyed conflict detection, origin taint against laundering, explicit budget
outcomes, claim-root deduplication and bounded verifier returns. They also
proposed host isolation, separate retention and load classes, and measuring
overlap before adding agent awareness. Their host-isolation answer assumed a
container, virtual machine or equivalent wrapper; the owner's later D-14 choice
instead ran agents directly on the development machine behind hooks. The
source's external fetches were summaries, and the proposals leave authority, thresholds and effectiveness
open. The [promotion research](../library/advance/governance/promotion-and-staleness.md#undoing-authority-differs-from-invalidating-dependent-work)
explains why revoking a record and finding everything that depended on it are
different problems.

## Example: a schema developed an internal inconsistency

The unapproved [minimum-schema proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/minimum-record-schema-and-contract-testability-2026-12-11.md#L7-L58)
argued for eleven authored fields, deriving other properties to reduce
inconsistent copies. Its introduction says two harness stamps, but its
table lists three: revision, store sequence and origin. The sequence was added
to detect newly matching records missed by revision checks. The
[decision list's D-25](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/open-questions/decisions-for-jon.md#L48-L49)
still asks for two stamps, and D-26 would fold the agreed promotion stages into
status; both remained open. The inconsistency is in the source, not a choice
resolved here.

The [worked example](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/minimum-record-schema-and-contract-testability-2026-12-11.md#L121-L170)
illustrates elicitation, a scoped clause, independently authored checks and
amendment-driven re-verification. Its token counts are character-based
estimates, not measured model behavior. It gives builders a read-only test
path, while the later D-86 agreement says builders see confirmed examples and
clauses, not executable tests; do not treat the example as the later approved
visibility design. [Schema precedents](../library/advance/governance/schema-precedents.md#provenance-and-verification-links-are-precedents-not-an-integrated-schema)
support individual format analogies, not the integrated envelope's
effectiveness.

## Outcome and cost

The records document approved directions and unapproved or provisional
mechanisms, not a verified deployment. Attempts, acceptance outcomes, human
effort and total cost are unknown. The source research relies substantially on
summaries, synthetic studies and design analogy; independent reproduction is
unknown. The recorded small-study corrections and untested joins limit
transfer.

## Uncertainty and follow-up

Revisit when real prompt serialization, scope mutation, amendment replay and
protected acceptance tests have been evaluated on an actual implementation.
The two-versus-three stamp count and the example's test visibility require
reconciliation before reuse. The linked sources are pinned historical
evidence and do not establish current Advance authority.

## Derived lessons

None yet: the evidence describes a design attempt rather than a tested outcome.
