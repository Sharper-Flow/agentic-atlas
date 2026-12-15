+++
id = "concord-expedited-parallel-work"
title = "Concord: urgency and provenance for parallel work"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R7-expedited-parallel-work.md"
kind = "research report"
date = "2026-08-12"
topics = ["orchestration", "state-concurrency-and-recovery", "decision-governance"]
related = []
+++

# Concord: urgency and provenance for parallel work

## Scope and currency

Report dated 2026-08-12; last checked 2026-12-15. Concord surveyed work trackers and service-management practices to design vocabulary, not to measure outcomes. Tracker documentation and later decision amendments may change. Topics: [Orchestration](../../TOPICS.md#orchestration), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery), [Decision governance](../../TOPICS.md#decision-governance).

## Evidence

### Expedite treatment is not the same as impact or rank

[Concord](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R7-expedited-parallel-work.md#L121-L148) distinguishes Kanban's expedite service policy from ordinary rank, and notes that Concord had no work-in-progress limit for an expedite override. The current [Kanban guide](https://kanban.university/kanban-guide/) describes explicit policies, service classes and work-in-progress limits; its current web excerpt does not verify the report's historical override wording. [Atlassian](https://www.atlassian.com/incident-management/kpis/severity-levels) distinguishes severity as impact from priority as urgency, with examples where they diverge. Vendor and method guidance explains concepts, not measured effectiveness in Concord. Independent reproduction is unknown.

### Provenance need not imply blocking or decomposition

[Concord](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R7-expedited-parallel-work.md#L150-L194) surveys tracker relationship types and proposes a queryable non-blocking edge for work raised during other work. Its inference that the surveyed absence reflects human-first design is speculative, not proof of novelty across all trackers. The cited Linear relations URL now redirects to a general issue-properties page that mentions related, blocking and blocked issues; it does not verify the report's three-kind list. The report says whether a separate stopgap relation is needed remains unmeasured ([limitations](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R7-expedited-parallel-work.md#L255-L288)). No implementation effect or independent reproduction is established.

## Decisions

The operator accepted `standard` and `expedite` bands and a directional non-blocking `raised_from` relation in [the decision](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0018-declared-urgency-and-provenance.md#L50-L90). The pinned decision records a later amendment to parallel-safety treatment. Acceptance is not evidence that the design improved coordination.
