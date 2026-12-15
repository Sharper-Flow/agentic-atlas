# Decision governance

[Subject map](../TOPICS.md#decision-governance) — Who decides, and how do rules and knowledge change?

Start with [planning decisions](../library/charcoal/07-planning-decisions.md) for ownership of unanswered questions and [foundation order](../library/charcoal/04-foundation-order.md) for constraints that can invalidate later work.

## How do decisions become durable guidance?

- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Plans versus durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- Lesson: [retire duplicate controls](../lessons/retire-duplicate-controls.md).
- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md#proposals) proposes a human-approved verification contract fixed before implementation, with release left to a human; its study tests neither.
- Lesson: [task recovery does not correct stale instructions](../lessons/recovery-does-not-correct-instructions.md).
- Vendor rationale: the [OpenCode V1 migration guide](../library/opencode-v1-migration-guide.md#administered-restrictions-belong-in-policies-because-settings-cannot-stop-users-adding-things) puts administered restrictions in a separate policy layer, because ordinary settings cannot stop users adding providers, servers, agents or plugins.

## Once a correction becomes a standing rule, how is it kept followed, current and retired?

The [rule lifecycle synthesis](../syntheses/rule-lifecycle.md) compares these; the [research question](../questions/questions.md#once-a-correction-becomes-a-standing-rule-how-is-it-kept-followed-current-and-retired) remains open.

- Followed or not: [context-file adherence](../library/decision-governance/voria-2026-context-file-adherence.md) found instructions mostly followed always or never in real commits.
- Delivered and checked: [TellOnce](../library/decision-governance/zhou-2026-tellonce.md) checked learned rules at run time; [Decision Context](../library/decision-governance/vahdat-2026-decision-context.md) injected short rules when their trigger fired.
- Approved by a person: [MemoSync](../library/decision-governance/zhang-2026-memosync.md) let developers review and scope what the agent remembered.
- Stale and retired: [stale instruction files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md) cost behaviour without changing test outcomes; [lessons outliving failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md) followed one harness's rule growth, drift and replay.

## Advance v2 (December 2026)

The [Advance v2 batch](../inbox/advance-v2.md) brings together research and first-hand design history. Its Advance decisions are not Atlas decisions.

Research: [review records versus independent review](../library/advance/harness/concord-review.md);
[provenance-link precedents](../library/advance/governance/schema-precedents.md);
[promotion and stale instructions](../library/advance/governance/promotion-and-staleness.md);
[constraint delivery and checking](../library/advance/governance/constraint-delivery.md).

First-hand design history: [authority and schema inconsistency](../experiences/advance-governance-design.md);
[bounded authority and promotion](../experiences/advance-agreements.md#example-bounded-authority-and-promotion);
[ownership and silence](../experiences/advance-intent-ownership-and-silence.md);
[decision rounds and status](../experiences/advance-questions.md#decision-rounds-and-status);
[stale permission in the instruction mirror](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror);
[architecture contradictions and stale views](../experiences/advance-architecture-design.md#contradictions-and-stale-views).

## Adjacent guides

[Intent](intent.md) · [Information organization](information-organization.md) · [Verification](verification.md) · [Security and trust](security-and-trust.md)
