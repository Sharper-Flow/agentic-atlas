# Intent

[Subject map](../TOPICS.md#intent) — How do goals and constraints survive discovery and handoffs?

Start with [task briefs](../library/charcoal/01-task-briefs.md) for outcomes and proof, then follow [research and elicitation](../library/charcoal/08-research-and-elicitation-loops.md) for carrying answers into a specification.

## What should a brief communicate?

- [Outcomes, proof and what agents may not ask](../library/charcoal/02-communicating-with-agents.md)
- [Greenfield context before the first slice](../library/charcoal/03-greenfield-context.md)
- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Charcoal's guide to coding context](../library/charcoal/README.md)
- [CAFE(S) context quality](../library/houck-2026-cafes-context-quality.md)
- Drafting before coding: [ReqClarifyBench](../library/chen-2026-reqclarifybench.md), [NL2Repo-Bench](../library/ding-2026-nl2repo-bench.md) and [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md) use different tasks and graders.
- Acceptance in one Java service: [Are Harnesses Worth the Cost?](../library/jain-2026-harness-cost.md) pairs a detailed brief and a guidance-and-feedback bundle with external tests.

## Who resolves uncertainty?

- [Planning decisions and unanswered questions](../library/charcoal/07-planning-decisions.md)
- [Elicitation methods and checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) measures missed clarification; [SWE-Clar](../library/li-2026-swe-clar.md) compares when to finish clarification in simulated greenfield work.
- First-hand cases: [inferred check results](../experiences/goost-contract-checks.md) and [Goost to structured work](../experiences/goost-to-advance.md).
- Lesson: [replace the boundary](../lessons/replace-the-boundary.md).

## How do goals hold over a long task?

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): a stronger goal statement reduced drift under pressure. Some drift remained after a goal switch with the strong prompt, but switching had no weak-prompt control; inaction drift scores exceeded action scores.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): contrary examples in hardcoded chat histories drew tested models away from explicit instructions in some conditions, with substantial differences by model and task.

## Advance v2 (December 2026)

The [Advance v2 batch](../inbox/advance-v2.md) brings together research and first-hand design history, not Atlas decisions.

Research: [similarity and seeded omissions](../library/advance/intent/advance-intent-gap-analysis.md);
[brownfield evidence before intent](../library/advance/intent/advance-intent-brownfield-research.md);
[question coverage and owner judgment](../library/advance/intent/advance-intent-question-research.md);
[dispositions and question ordering](../library/advance/intent/advance-intent-charcoal.md).

First-hand design history: [Intent Contract elicitation](../experiences/advance-intent-contract-elicitation.md);
[gap finding](../experiences/advance-intent-gap-finding.md);
[brownfield start](../experiences/advance-intent-brownfield-start.md);
[ownership and silence](../experiences/advance-intent-ownership-and-silence.md);
[question flow](../experiences/advance-intent-question-flow.md);
[Intent Contract versus Engineering Plan](../experiences/advance-foundation.md#choices-and-rationale);
[foundational questions](../experiences/advance-questions.md#foundational-questions-crosswalk);
[intent through proposed act points](../experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points).


## Concord research reports (August–November 2026)

Start the batch at [Concord research intake](../inbox/concord-research.md).

These public reports record research Concord used for its own decisions. Acceptance into Concord law is Concord's decision, not evidence that a mechanism works.

- [Binding goals to outcomes](../library/concord/goal-to-outcome-binding.md) separates an objective, its checks and revisable candidates.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [Orchestration](orchestration.md)
