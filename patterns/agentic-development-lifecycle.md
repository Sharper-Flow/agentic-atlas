# Agentic development lifecycle

Status: proposal

Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent),
[Decision governance](../TOPICS.md#decision-governance).

## Problem and context

How should people and agents carry project knowledge from deliberation into
software without treating a stale plan as current authority? The proposed
agentic development lifecycle (ADLC) separates working material for a change
from durable product knowledge. It is a small model to test, not a framework,
an implemented system, or a live product plan.

## Mechanism

The model proposes the following principles:

1. Separate planning and durable knowledge by lifetime and authority, not topic.
2. People and agents judge content; deterministic code checks record shape.
3. The domain owner approves a decision; promotion is explicit and reviewed.
4. Remove active planning by default after its obligations are resolved or
   transferred. Audit, legal and retention needs can require a separate archive.
5. Each rule names a test, constraint, check or accountable reviewer.
6. A control names the protection it provides and can be retired when that
   protection is no longer needed or has a verified successor.
7. Keep the model small; tools may change without changing its nouns and verbs.
   Changing the model is a decision, recorded like any other.

Like Git's object model, the nouns and verbs are intended to stay stable while
tools change. This is a design analogy, not evidence that the model works.

### Nouns and authority

| Noun | Meaning and lifetime | Authority |
| --- | --- | --- |
| Spec | Durable product intent, reference, rules and decisions | Current records only |
| Rule | A scoped must-hold statement and its enforcer | While current |
| [Decision](../concepts/glossary.md#decision) | A consequential choice, rationale and rejected alternatives | While current |
| Plan | Options, research, sequencing and questions for one change | None |
| Question | An open item with an owner and its blocking impact | None |
| Zone | A designated home with a stated trust level, such as `spec/` or `planning/` | Depends on zone |
| Mode | A choice of working arrangements for the change | Not applicable |

The spec is not a second copy of the implementation. Descriptive reference
explains the product; current rules and decisions govern their stated scope.
A summary is not another authority. When it conflicts with its source, correct
the summary. A plan may inform a decision
but is not cited as current product truth. A decision may preserve the relevant
rejected options and evidence without making the entire plan authoritative.

### Verbs and transitions

| Verb | Proposed action |
| --- | --- |
| Capture | An agent or person records options, evidence or a question in a non-authoritative draft home. |
| Decide | The domain owner approves a choice and evidence; an accessible durable record captures the approval and the draft links it. |
| Promote | Merge the approved draft into the spec in one reviewed change and apply the [exit rule](#exit-rule-for-planning) to its planning source. The reviewer may be the domain owner; review does not substitute for owner approval. |
| Supersede | The owner approves a new rule or decision; the change links old and new records in both directions and marks only the new one current. |
| Discard | Remove or close completed planning after the [exit rule](#exit-rule-for-planning), subject to retention obligations. |
| Check | Code accepts or rejects a record's structural properties; it never alters, promotes or discards it. |
| Retire | Remove a control after its owner accepts the protection is unnecessary or verifies its successor. |

Approval evidence identifies the owner, approved choice, scope and date in an
accessible durable record. An agent's draft or reviewer approval alone cannot
stand in for the domain owner's decision. A rule or decision's meaning is
immutable: a change in meaning creates a successor, including in Maintenance.
Editorial corrections that do not change meaning may fix the current text.
Retained superseded records are history, not current authority.
Recheck affected dependent work separately; supersession does not invalidate or
verify that work automatically.

### Modes and the planning cut

Choose a mode by the cost of a wrong guess, not by project size alone. Every
mode ends its planning through the [exit rule](#exit-rule-for-planning).

**Foundation** suits a new product or major rewrite when mistakes in early
contracts or data constraints would be expensive. Use a fenced `planning/`
alongside `spec/`. Draft binding requirements and test uncertain assumptions
early with representative data where accessible and permitted. A disposable
prototype can explore a premise without becoming
the product; discard it and promote any lasting findings. Code intended to
survive must satisfy the same review, protection and verification requirements
as other product code. Defer speculation that does not bind the first work.

The **planning cut** applies the exit rule to the whole planning zone. Build is
implementation after the cut, not another mode: each subsequent change uses
Feature or Maintenance as appropriate.

**Feature** suits a large or uncertain change to a working product. Use a
short-lived, non-authoritative feature folder or an external planning space.
Before merge, promote the approved rules and decisions with the implementation
and apply the exit rule to that feature's planning.

**Maintenance** suits a small change whose binding questions are already
answered. Draft externally in an issue or scratch space, not as an authoritative
spec record; owner approval never lives only in scratch. When a rule or
decision's meaning changes, promote its successor in the same reviewed change
as the code; never edit the old record into a different meaning. Unchanged
behavior does not require rewriting the spec. When unsure between Feature and
Maintenance, start in Maintenance; open a Feature planning space when an open
question would otherwise be decided inside code.

A late ambiguity is not ignored because a cut has passed: pause the affected
work, clarify with the owner, and update the current record through the same
approval and supersession route.

### Exit rule for planning

In every mode, check the following before removing or closing a planning source:

1. The domain owner has answered every question that blocks the cut, merge or planned
   implementation. A blocking question cannot be transferred.
2. Each open nonblocking item has a named owner and durable destination. Verify
   that the destination states the item's substance, owner and impact, and
   record the recipient's acknowledgement as its receipt.
3. Any archive that audit, legal or retention obligations require exists and
   has been verified.
4. A reviewed change promotes the approved durable content and removes any
   in-repository planning source. Close an external draft home or mark it
   non-authoritative, and link it to the promoted record. The repository change
   and the external update are not atomic: confirm both after merge and repair
   whichever is missing. Scratch may vanish, so record its disposition in a
   durable place such as the change description.

A receipt shows that a transfer arrived, not that the recipient applied it.
Review later use separately, for example when the destination item closes.

### Typed record shapes

These are proposed fields, not an implemented schema. A draft lives in the
planning zone or a designated external draft home, including in Maintenance.
Only approved and promoted records may be current in the spec.

For example, `spec/` might contain `intent.md`, `glossary.md`, `rules/`,
`data-model/`, `contracts/`, `operations.md` and `decisions/`. These are
illustrative homes, not required tool-specific paths.

```text
rule:
  id: string
  statement: string
  scope: string
  enforced_by: nonempty list of {kind: test | constraint | check | reviewer, ref: string}
  rationale: optional string
  decision: optional decision id
  approval: reference
  status: current | superseded
  supersedes: optional rule id
  superseded_by: required rule id when superseded
decision:
  id: string
  title: string
  choice: string
  rationale: string
  rejected: [{option: string, reason: string}]
  enforced_by: optional list of {kind: test | constraint | check | reviewer, ref: string}
  approval: reference
  status: current | superseded
  supersedes: optional decision id
  superseded_by: required decision id when superseded
planning_note:
  kind: question | research | option | sequence
  title: string
  owner: required for questions
  question fields:
    blocks: [cut | merge | implementation | none, and affected ids]
    status: open | answered | deferred
    answer: required when answered
    target: spec id when the answer is promoted, durable destination when deferred
    receipt: required when deferred; evidence of destination content and acknowledgement
```

Only nonblocking questions may be deferred, under the
[exit rule](#exit-rule-for-planning). Keep rule statements to one sentence,
decision choices to about three sentences and rationales to about five; these
are authoring guidance, not evidence of completeness.

Deterministic checks can validate required fields, unique IDs, allowed status,
reference resolution against a defined registry, and reciprocal same-kind
supersession links. They can reject cycles, invalid status transitions or links,
dangling links, duplicate current successors, deferred questions marked as
blocking, or references from current authority into planning. References to
reviewer roles and external approval evidence need an agreed resolvable registry;
a syntactically valid reference alone proves neither actual approval nor
effective enforcement. Structural rejection has no waiver in this proposal:
repair the record or change the approved schema through its normal review.

People must judge whether a rule is necessary, its scope and enforcer sufficient,
the evidence relevant, an approval genuine, an answer complete, and a successor
actually changes meaning. The reviewer also checks that no unrecorded blocking
question remains at promotion. No schema check proves these semantic claims. An
enforcer may be an accountable reviewer when automation is unsuitable; that
choice needs an explicit review responsibility rather than an implied test.
The [capability-design worked example](capability-design.md#worked-decision-deterministic-code-or-model-judgment)
argues for code at a deterministic boundary; it is a synthetic proposal, not
evidence that this checker works.

### Synthetic example: retention policy

A team drafts a feature decision to delete account data immediately. An agent
copies the decision into the spec citing a reviewer's approval, rewrites the
existing retention rule in place and removes its `approval` field. The agent
leaves open whether an audit entry must remain. The checker rejects the
missing field. Keeping the old reference would pass that structural check.
Review finds that the decision's cited approval is not the
owner's, that the rule's meaning changed, and that the open question blocks the
feature. The example's synthetic obligation is to keep an audit entry for each
deletion for 90 days. The owner approves a scoped decision and a replacement
rule that keeps those entries for 90 days. The new and superseded rules link
both ways; the reviewer confirms the owner's approval, the answer and the
retention test. A nonblocking question about export formats moves to an owned
issue: the reviewer confirms that the issue states the question, owner and
impact, and the recipient acknowledges it. No archive is required. The same
reviewed change promotes the approved records and removes the feature folder.
This illustration is not evidence of an outcome.

## Evidence and counterevidence

None of the sources below tested the ADLC as a whole.

### Separate plans from lasting rules

[Charcoal's distinction](../library/charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics)
between a change plan and continuing product reference motivates the zone
split; it is practitioner judgment, not an outcome comparison.
[Charcoal's architecture guidance](../library/charcoal/06-architecture-documentation.md#connect-architecture-invariants-to-owners-and-checks)
also motivates named enforcers; the two claims are not independent studies.

### Drafting can help without settling every question

[ReqClarifyBench](../library/chen-2026-reqclarifybench.md#a-draft-helped-before-the-first-answer)
reports higher benchmark scores from a draft than bare intent on three
greenfield task sets with one code-generation harness–model pairing. It did
not measure human acceptance or total cost. In
[SWE-Clar](../library/li-2026-swe-clar.md#interleaving-questions-with-coding-did-worse-in-the-tested-protocol),
two models did worse when clarification continued during coding under one
simulated-client protocol. Neither result proves a universal planning cut or
justifies ignoring late questions. Binding storage, retention and deletion
choices can constrain early schemas, but only when they actually apply; see
[foundation order](../library/charcoal/04-foundation-order.md#some-constraints-can-shape-the-first-slice)
and [deferring speculative detail](../library/charcoal/03-greenfield-context.md#defer-speculative-detail-not-binding-constraints).

### A mistaken premise and a lost scenario need different checks

[Asana's account](../library/li-batra-2026-asana-spec-driven.md#a-shared-spec-can-preserve-a-mistaken-design)
describes a mistaken race assumption shared by the spec, code and tests.
An early prototype and independent challenge of the premise may expose this;
agreement among those artifacts alone cannot. The
[spec-workflow synthesis](../syntheses/what-to-keep-from-spec-workflows.md#agreement-and-conflict)
also contrasts an [OpenSpec archive incident](../library/openspec-2025-archive-overwrite.md#archiving-concurrent-changes-replaced-earlier-scenarios)
that overwrote concurrent scenarios. Checking the combined result against each
input addresses a different failure, not the shared-premise problem; the later
fix report is not a reproduction.

### Keeping the outcome need not mean keeping every stage

[Alludium retained intent and evidence](../library/ocallaghan-2026-retiring-spec-pipelines.md#retiring-the-pipeline-retained-intent-and-evidence)
after retiring its pipeline, while [Asana reported easier handoffs](../library/li-batra-2026-asana-spec-driven.md#asana-used-persistent-state-and-scripts-for-handoffs)
with persistent state. Neither compared a short brief and full pipeline on
matched production work; uptake alone does not establish quality.

### Staged specifications cost more in a matched exercise study

[Sacouto et al.](../library/sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost)
report 173 full passes with staged specifications versus 156 with a single
call on 296 matched Python exercise pairs. Staging used 28 times the tokens
and 14.9 times the elapsed time.
[GPT-5.4-mini on hard exercises](../library/sacouto-2026-spec-driven-coding.md#weighted-score-and-full-passes-diverged-for-one-model-and-difficulty)
gained weighted score while full passes fell; subgroup size and uncertainty
are unknown. Neither result measures accepted production changes or their total
cost. Asana reports [spec creation from 30 minutes to several days and review
that blocked one team](../library/li-batra-2026-asana-spec-driven.md#review-and-retention-impose-costs).

### Preventing an action does not repair the handoff

The [constraint-survival synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md)
compares losses across several settings. The [exit rule](#exit-rule-for-planning)'s
destination check and receipt make a transfer inspectable but do not prove
that the recipient will apply every constraint; that is why later use needs
separate review.

In [replays of 64 synthetic handoffs](../library/intent/sun-2026-must-becomes-maybe.md#restoring-the-stop-label-and-fields-restored-the-blocker-an-authorization-check-prevented-the-action-but-left-the-handoff-damaged),
restoring the stop label and fields restored blocker recognition, while an
authorization check could prevent action without repairing the damaged handoff.
Independent reproduction is unknown. Preserve the blocker itself as well as
checking permission.

### Approval and checking dependent work are separate responsibilities

[Concord's approval-boundary case](../experiences/concord-approval-boundary.md#example-investigation-and-coordination-do-not-substitute-for-approval)
records a role change separating coordination from approval, not measured
decision quality. It illustrates why review and owner authority are distinct.
[Advance's staleness review](../library/advance/governance/promotion-and-staleness.md#undoing-authority-differs-from-invalidating-dependent-work)
proposes separately checking work derived from a superseded record. Its supporting
invalidation studies are synthetic and use supplied dependencies; supersession
alone does not establish that dependent work remains valid.

## Alternatives

A short brief with outcome and acceptance evidence avoids a larger staged
process when questions are already settled; a fuller plan may be worth its
cost for consequential uncertainty. Neither choice is established as superior
on matched production work. A shared documentation folder reduces promotion
and migration overhead but needs another way to distinguish current authority.

Removing active plans reduces stale material in the working area, but can lose
rationale or evidence. A separate archive preserves more context at a retrieval
and maintenance cost, and may be mandatory for audit or retention. Git history
is not a guaranteed archive: squash merges, external notes and retention
policies may omit material. Choose and verify an appropriate archive when needed;
archive content is not current authority merely because it is retained.

[Retention practices differ](../library/charcoal/14-plans-versus-durable-docs.md#retention-practices-disagree-without-an-outcome-comparison):
Charcoal proposes discarding plans by default, OpenAI describes keeping
versioned completed plans, and Spec Kit offers four models without a default.
No outcome comparison here establishes which works best.

## Trade-offs and cost per accepted result

Promotion, review, record maintenance and checking all consume time; a
reviewer-only enforcer also consumes attention and can fail silently.
[Controls accumulate](../lessons/controls-accumulate.md) unless removal has a
practical route. The proposed retire verb requires an owner to identify the
protection, verify any replacement, and approve removal rather than delete a
gate merely because it is inconvenient. The
[integration-boundaries synthesis](../syntheses/choosing-integration-boundaries.md)
also cautions against one tool per lifecycle stage without a demonstrated
release or trust need.

Compare [cost per accepted result](cost-per-accepted-result.md), including
human time, tooling, failed attempts and rework, at the same quality standard.
No accepted-result cost for this proposal has been measured.

## Failure modes and boundaries

Fencing is not access control, and a resolved reference does not prove a rule
is followed. An archive can still be retrieved as current unless its authority
is explicit. A check can validate links while missing an incorrect premise;
an owner can approve an incomplete decision. Recheck content against independent
evidence, exercise concurrent changes, and revisit controls as risks change.

## Hypotheses and trial

The first proposed trial is an observational pilot: a production rewrite in
Foundation, followed by Feature and Maintenance after shipping. One product,
no control group and interested observers limit inference. Record observations
as an [experience](../experiences/experiences.md) under the
[retrospective method](../docs/retrospectives.md); derive lessons only from
observed outcomes. The pilot does not itself establish a comparison.

Before measurement, specify the product, tasks, acceptance criteria, independent
evaluator, audit window, cost boundary, matching criteria and material thresholds
for each outcome. Choose thresholds based on the decision the comparison must
inform, not after inspecting results. A later comparison should match work,
models, tools, acceptance standards and observation windows, varying the
mechanism under study where feasible.

| Hypothesis | Prospective comparison and disconfirmer |
| --- | --- |
| H1. A fenced, non-authoritative planning zone reduces stale-context errors. | Compare independently adjudicated defects traced to superseded plans per accepted change with and without the fence; disconfirm if reduction misses the threshold or missing context materially increases defects. |
| H2. Typed record shapes with length guidance keep records shorter without losing facts. | Compare spec size and independently reviewed missing-fact findings with and without the shapes and guidance; disconfirm if size reduction misses its threshold or missing facts exceed the non-inferiority limit. |
| H3. Explicit promotion keeps the spec accurate. | Audit comparable spec statements after the same interval against unmanaged documentation; disconfirm if the false-statement rate misses the improvement threshold. |
| H4. Maintenance mode adds little cost to small changes. | Compare total cost per independently accepted small change and later defects against a matched lighter process; disconfirm if cost exceeds the overhead limit without the required quality gain. |
| H5. The model remains stable as tools change. | Track meaning-changing noun, verb and invariant changes over the chosen interval against a matched alternative facing similar tool changes; disconfirm if changes exceed the stability limit or the alternative is more stable by the chosen margin. |

Count every attempt, failure and rework in total cost, including review and
later defects within the chosen window. If no change is accepted, report total
cost and zero accepted; the ratio is undefined. If acceptance is unassessed,
report it as unknown rather than zero. Small samples and unmatched controls
can make a threshold inconclusive rather than prove equivalence.

## Revisit triggers

Revisit when matched production evidence changes the cost or quality trade-off,
when archive or approval mechanisms fail, or when a tool change requires a
model concept to change. A pilot observation alone does not establish causation.
