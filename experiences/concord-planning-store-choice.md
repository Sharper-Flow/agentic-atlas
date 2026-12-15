# Concord's planning store choice

Topics: [Information organization](../TOPICS.md#information-organization), [Decision governance](../TOPICS.md#decision-governance), [Verification](../TOPICS.md#verification)

## Context

In November 2026, Concord's operator wanted more fully architected plans: work
was still exposing design decisions after planning. The operator asked whether
the requirements and task stores were adequate and whether to consider Beads.
The request noted one observed limit: each prose plan field was capped at
4,096 bytes and each decision at 1,024 characters. Linear was the existing
planning authority, so adding another authority needed an operator decision.
The request and research conclusion are in Concord's private planning record.

## Choices and rationale

On November 27 the operator chose to improve Concord's own planning records
and keep Linear; Beads was not adopted. The research conclusion identified
plan readback, plan structure and review before coding as the gaps, rather
than storage size. It found that any conflict with Concord's planning-authority
law depended on which records Beads would own. The private record reports
this assessment; it does not establish a controlled comparison of the
alternatives.

[Beads' documented dependency graph](../library/beads.md#beads-represents-agent-work-as-a-dependency-graph)
made it a relevant alternative for structured agent work, but its documented
capabilities are not evidence that it would have solved these planning gaps.
The record does not establish the outcome of a Beads implementation or a
comparative trial.

## Example: Retain the authority and repair the planning path

### Situation

The private planning record reports that the stored plan and clarification
answers were not available to implementers and reviewers. A plan also lacked
typed fields for per-outcome checks, dependencies and affected callers, and no
plan review was required before implementation. The documents pull request
adds that diagnosis text was kept only as an exit marker. These were distinct
gaps: a larger store alone would not make a plan readable, structured or
reviewed.

### Action

Concord shipped three changes on November 28:

- [The documents view](https://github.com/Sharper-Flow/concord/pull/2498)
  returns retained plans, clarification answers and newly retained diagnoses
  on demand to authorized readers. Earlier diagnoses read as absent because
  their text was not stored. The default step view remains separate.
- [Typed plans](https://github.com/Sharper-Flow/concord/pull/2500) record
  outcomes with done conditions, evidence and dependencies; paths with roles;
  and decisions with status and applicable approval citations. Approach, merge
  split and risks remain prose. Earlier plans still read back as stored; the
  new input shape is breaking.
- [Step insertion](https://github.com/Sharper-Flow/concord/pull/2501) can make
  eligible not-yet-started steps wait on an inserted review. The driving agent
  chooses when to add a plan review; it is not mandatory for every item. The
  method asks for review before contract approval, but the engine does not
  enforce that ordering.

### Observed consequence

The three pull requests merged. Their authors report regressions that failed
before and passed after the changes, including document readback, older-plan
compatibility and refusal to start implementation while an inserted review
remains incomplete. These tests exercise the mechanisms, not whether agents
now settle every material decision before coding. No gate read typed outcomes
at the time of the typed-plan pull request.

This **extends** [the resume context case](concord-resume-context.md#example-authorized-readers-request-stored-documents-on-demand):
the private planning record supplies the reported reason for restoring
document access, while the public pull requests show the implementation.
It does not establish how often the missing read caused user-visible failures.

## Outcome and cost

The operator accepted the direction; all three delivery pull requests merged.
The record does not show a separate acceptance study of planning quality or
adoption. Total attempts, human effort, total cost and cost per accepted
planning result are unknown. The documents change required a breaking store
upgrade; the typed-plan input change also broke older writers. The review
mechanism adds review when chosen rather than requiring it universally.

## Uncertainty and follow-up

The private planning record is a project account, and the tests are
project-reported, not independently reproduced. The public artifacts support
what shipped, not the original comparative assessment or a reduction in
mid-implementation questions. Revisit with comparable work and accepted
outcomes before claiming that the changes improved planning or that Beads
would perform worse. Record review usage and late decisions as well as
implementation cost.

The typed decision fields **extend**
[Charcoal's proposed separation of decisions and assumptions](../library/charcoal/07-planning-decisions.md#keep-assumptions-separate-from-decisions),
but the field shape does not prove the decisions were settled correctly. The
retained plan concerns a work item, not a replacement for
[durable architecture knowledge](../library/charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics);
the case does not measure promotion or the best retention period.

## Derived lessons

The reported need for access to a stored plan supports
[restoring working state, not just the next step](../lessons/restore-working-state.md#observations-and-explanation).
This case adds the stated reason for the documents view, but does not establish
the frequency or operational impact of missing readback.
