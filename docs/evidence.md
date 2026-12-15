# Assessing evidence

Use this guide with the [source template](../library/record-template.md) and
[organizing records](organization.md). Assess each material claim separately;
source quality is not proof that every claim is correct.

## Claim rubric

Record the claim and source locator, then give a short rationale for each
dimension. Use **unknown** when evidence is missing; do not combine dimensions
into a score.

- **Source quality:** Strong when methods, data and provenance are accessible
  and suited to the claim; limited when key methods or data are missing, or
  the source has a material conflict of interest. An author assertion without
  supporting method is a claim, not independent verification.
- **Independent reproduction:** Reproduced when a separately conducted attempt
  reports matching results with enough detail to assess independence and scope.
  Report failed or mixed attempts as such; use unknown when no adequate search
  or evidence establishes whether a reproduction exists. Repetition by the
  original authors alone is not independent.
- **Applicability:** State the population, task and conditions supported by the
  evidence and the intended setting. Direct evidence matches the setting;
  partial applicability has material differences; otherwise applicability is
  unknown or unsupported. Explain the differences.
- **Limitations:** Name sample, method, access and other material constraints,
  including conflicts of interest and uncertainty. Say unknown rather than
  assuming no limitations.

## Claim relations

Write a directed relation from the current claim to a specific claim in another
record, using an explicit relative Markdown link to its heading or anchor.
Include the source locator and a reason, including scope differences. The
direction is the current claim **to** the linked claim:

- **supports:** provides evidence consistent with the target.
- **contradicts:** provides evidence inconsistent with the target in an
  overlapping scope; retain both accounts.
- **extends:** adds scope or consequences beyond the target.
- **reproduces:** independently repeats the target's result under stated conditions.
- **supersedes:** replaces the target for a stated scope and reason, without
  deleting its evidence.
- **qualifies:** narrows or conditions the target.

For example, a real relation can be written as
`supports [target claim](relative-path.md#claim-heading) — locator; reason`.
Use this as a shape, not a claim. The TOML `related` array holds existing
source-record IDs only; it neither types nor replaces claim links. Graphify
can navigate Markdown links; do not assume it infers relation labels.

## Time and scope

Distinguish the source publication or release date from the date the evidence
was last checked. Record the version, model, harness, task and environment when
material, or mark them unknown. Name changes that would make a claim stale,
such as a new model, harness or source revision. When later evidence supersedes
a claim, link both directions where practical, explain the affected scope and
retain the earlier evidence and its dates. A changed finding is not an approved
decision; decisions still require the relevant owner's approval.
