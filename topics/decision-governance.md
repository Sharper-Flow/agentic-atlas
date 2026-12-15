# Decision governance

[Subject map](../TOPICS.md#decision-governance) — Who decides, and how do rules and knowledge change?

Start with [planning decisions](../library/charcoal/07-planning-decisions.md) for ownership of unanswered questions and [foundation order](../library/charcoal/04-foundation-order.md) for constraints that can invalidate later work.

## How do decisions become durable guidance?

- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Plans versus durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- [Continual harness evolution](../library/orchestration/zhao-2026-continual-harness-evolution.md#most-of-the-loss-came-from-task-specific-checks-the-harness-added-for-submissions) traces lost performance to task-specific rules a self-evolving harness promoted.
- For deciding which rules to retain, see the [agent rules synthesis](../syntheses/which-agent-rules-help.md) and the [repository instruction design proposal](../patterns/designing-agents-md.md).
- Lesson: [retire duplicate controls](../lessons/retire-duplicate-controls.md).
- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md#proposals) proposes a human-approved verification contract fixed before implementation, with release left to a human; its study tests neither.
- Lesson: [task recovery does not correct stale instructions](../lessons/recovery-does-not-correct-instructions.md).
- Vendor rationale: the [OpenCode V1 migration guide](../library/opencode-v1-migration-guide.md#administered-restrictions-belong-in-policies-because-settings-cannot-stop-users-adding-things) puts administered restrictions in a separate policy layer, because ordinary settings cannot stop users adding providers, servers, agents or plugins.
- [Schema precedents](../library/advance/governance/schema-precedents.md) compare rule-loading, provenance and verification formats, read as summaries. No source combines the proposed fields, and transfer to a new record store is unvalidated.
- A [promotion and staleness review](../library/advance/governance/promotion-and-staleness.md) distinguishes revoking authority from invalidating dependent work; its proposed mechanisms remain untested.
- A [stale instruction mirror](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror) kept a superseded experiment permission; the record shows a proposed correction, not proof that live settings changed.
- [Stale architecture views](../experiences/advance-architecture-design.md#contradictions-and-stale-views) show dated snapshots conflicting with later decisions; some conflicts, such as the trusted checkpoint mechanism, remain unresolved.
- Concord report: [Obligation bands](../library/concord/obligation-bands.md) separates an accepted rigor policy from evidence that it works.
- Concord report: [Binding goals to outcomes](../library/concord/goal-to-outcome-binding.md) records outcome-proxy and revision risks.
- Concord report: [Architecture reference and architectural plans](../library/concord/architecture-docs-model.md) proposes where architectural decisions become lasting reference.

## Who decides, and how is authority bounded?

- A [design history of bounded authority and promotion](../experiences/advance-agreements.md#example-bounded-authority-and-promotion) records owner-approved directions and provisional mechanisms, not an operational result.
- [Who decides when a contract leaves a choice open?](../experiences/advance-intent-ownership-and-silence.md) Advance proposed letting agents decide in areas they owned. The records show no approval for that change and leave disputed ownership unresolved.
- The [governance design case](../experiences/advance-governance-design.md) examines authority, schema inconsistencies and untested joins. Its examples are design artifacts, not implementation evidence.
- [Decision rounds and status](../experiences/advance-questions.md#decision-rounds-and-status) distinguish approved working proposals from validation and a later proposed reclassification.

## How can guidance and review be checked?

- A [source-based review of Concord](../library/advance/harness/concord-review.md) distinguishes review records from independent review; the assessment was not a runtime test and may not describe current Concord.
- [Constraint-delivery research](../library/advance/governance/constraint-delivery.md) separates delivery, correct scope and obedience. Its checks are proposals, not implemented guarantees; most adjacent evidence came from summaries.
- First-hand case: Concord made [plan review insertable before implementation](../experiences/concord-planning-store-choice.md#example-retain-the-authority-and-repair-the-planning-path), without making it mandatory for every item.

## Adjacent guides

[Intent](intent.md) · [Information organization](information-organization.md) · [Verification](verification.md) · [Security and trust](security-and-trust.md)
