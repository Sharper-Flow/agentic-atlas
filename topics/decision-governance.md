# Decision governance

[Subject map](../TOPICS.md#decision-governance) — Who decides, and how do rules and knowledge change?

Start with [planning decisions](../library/charcoal/07-planning-decisions.md) for ownership of unanswered questions and [foundation order](../library/charcoal/04-foundation-order.md) for constraints that can invalidate later work.

Terms: [Approval](../concepts/glossary.md#approval) · [Decision](../concepts/glossary.md#decision) · [Decision governance](../concepts/glossary.md#decision-governance) · [Enforcement](../concepts/glossary.md#enforcement) · [Promotion gate](../concepts/glossary.md#promotion-gate) · [Reserved decision](../concepts/glossary.md#reserved-decision) · [Invalidation](../concepts/glossary.md#invalidation)

## How do decisions become durable guidance?

- The [agentic development lifecycle](../patterns/agentic-development-lifecycle.md#verbs-and-transitions) proposes owner approval, reviewed promotion and explicit supersession.
- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Plans versus durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- [Continual harness evolution](../library/orchestration/zhao-2026-continual-harness-evolution.md#most-of-the-loss-came-from-task-specific-checks-the-harness-added-for-submissions) traces lost performance to task-specific rules a self-evolving harness promoted.
- For deciding which rules to retain, see the [agent rules synthesis](../syntheses/which-agent-rules-help.md) and the [repository instruction design proposal](../patterns/designing-agents-md.md).
- Lessons: [retire duplicate controls](../lessons/retire-duplicate-controls.md) and [controls accumulate unless removal is as easy to justify as addition](../lessons/controls-accumulate.md).
- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md#proposals) proposes a human-approved verification contract fixed before implementation, with release left to a human; its study tests neither.
- Lesson: [task recovery does not correct stale instructions](../lessons/recovery-does-not-correct-instructions.md).
- Who repairs a stale instruction after a workaround? [Separate recovery from instruction repair](../patterns/repair-stale-instructions.md) proposes an authorized correction and verification route; the procedure is untested.
- Keeping standing rules current: the [rule lifecycle synthesis](../syntheses/rule-lifecycle.md) compares how corrections are kept followed, current and retired. [Stale instruction files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md) cost agent behaviour without changing test outcomes, and agents never repaired them; [lessons outliving failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md) followed one personal harness's rule growth, drift and replay against a newer model.
- Vendor rationale: the [OpenCode V1 migration guide](../library/opencode-v1-migration-guide.md#administered-restrictions-belong-in-policies-because-settings-cannot-stop-users-adding-things) puts administered restrictions in a separate policy layer, because ordinary settings cannot stop users adding providers, servers, agents or plugins.
- [Schema precedents](../library/advance/governance/schema-precedents.md) compare rule-loading, provenance and verification formats, read as summaries. No source combines the proposed fields, and transfer to a new record store is unvalidated.
- A [promotion and staleness review](../library/advance/governance/promotion-and-staleness.md) distinguishes revoking authority from invalidating dependent work; its proposed mechanisms remain untested.
- A [stale instruction mirror](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror) kept a superseded experiment permission; the record shows a proposed correction, not proof that live settings changed.
- [Stale architecture views](../experiences/advance-architecture-design.md#contradictions-and-stale-views) show dated snapshots conflicting with later decisions; some conflicts, such as the trusted checkpoint mechanism, remain unresolved.
- Concord report: [Obligation bands](../library/concord/obligation-bands.md) separates an accepted rigor policy from evidence that it works.
- Concord report: [Binding goals to outcomes](../library/concord/goal-to-outcome-binding.md) records outcome-proxy and revision risks.
- Concord report: [Architecture reference and architectural plans](../library/concord/architecture-docs-model.md) proposes where architectural decisions become lasting reference.
- Concord's [urgency and provenance report](../library/concord/expedited-parallel-work.md#expedite-treatment-is-not-the-same-as-impact-or-rank) distinguishes urgent treatment from impact and rank; acceptance of its proposed vocabulary does not establish a coordination benefit.
- Removing controls: first-hand cases of [Advance's mechanism culls](../experiences/advance-mechanism-culls.md), [Concord's subtraction wave](../experiences/concord-subtraction-wave.md) and [host removal records](../experiences/host-removal-records.md) record reasons and successor criteria; none shows that a recorded reason prevented a revival. [Safety clutter](../library/rae-2018-safety-clutter.md) describes controls that are easier to add than to remove.
- Anti-pattern: [proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md).
- Synthesis: [what the harness evolution selected for](../syntheses/what-the-harness-evolution-selected-for.md) traces what Goost, Advance, Concord and their host layer added, removed and kept.

## Who decides, and how is authority bounded?

- Which transitions reserve operator approval? [Name operator checkpoints](../patterns/operator-checkpoints.md) proposes locally defined boundaries; their decision quality is unmeasured.
- A [design history of bounded authority and promotion](../experiences/advance-agreements.md#example-bounded-authority-and-promotion) records owner-approved directions and provisional mechanisms, not an operational result.
- [Who decides when a contract leaves a choice open?](../experiences/advance-intent-ownership-and-silence.md) Advance proposed letting agents decide in areas they owned. The records show no approval for that change and leave disputed ownership unresolved.
- The [governance design case](../experiences/advance-governance-design.md) examines authority, schema inconsistencies and untested joins. Its examples are design artifacts, not implementation evidence.
- [MemoSync](../library/decision-governance/zhang-2026-memosync.md) let developers review and scope what a coding agent remembered; reviewed memory did better than automatic memory in one short study.
- [Decision rounds and status](../experiences/advance-questions.md#decision-rounds-and-status) distinguish approved working proposals from validation and a later proposed reclassification.
- Which decisions stay with the operator? Concord's [approval boundary case](../experiences/concord-approval-boundary.md) names six reserved classes and a host session whose rules the owner tightened; the lesson [name the operator's checkpoints and let agents work between them](../lessons/keep-autonomy-between-checkpoints.md) bounds failures in both directions without measuring decision quality. See the [approval-class question](../questions/questions.md#does-narrowing-operator-approval-to-a-few-classes-preserve-oversight-quality-or-does-familiarity-erode-it).

## How can guidance and review be checked?

- A [source-based review of Concord](../library/advance/harness/concord-review.md) distinguishes review records from independent review; the assessment was not a runtime test and may not describe current Concord.
- [Constraint-delivery research](../library/advance/governance/constraint-delivery.md) separates delivery, correct scope and obedience. Its checks are proposals, not implemented guarantees; most adjacent evidence came from summaries.
- In real commits, measurable context-file instructions were mostly followed always or never ([context-file adherence](../library/decision-governance/voria-2026-context-file-adherence.md)). Learned rules checked at run time ([TellOnce](../library/decision-governance/zhou-2026-tellonce.md)) or injected when their trigger fired ([Decision Context](../library/decision-governance/vahdat-2026-decision-context.md)) were followed more than rules or corrections given as text, in simulated-user and non-coding benchmarks.
- First-hand case: Concord made [plan review insertable before implementation](../experiences/concord-planning-store-choice.md#example-retain-the-authority-and-repair-the-planning-path), without making it mandatory for every item.

## Adjacent guides

[Intent](intent.md) · [Information organization](information-organization.md) · [Verification](verification.md) · [Security and trust](security-and-trust.md)
