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
- User-owned intent and an agent-owned engineering plan were kept as separate records in [Advance's foundation design](../experiences/advance-foundation.md#choices-and-rationale), a recorded design rather than an implemented system.
- Behavior recovered from an existing repository is a lead, not a complete intent inventory, according to an [existing-repository research review](../library/advance/intent/advance-intent-brownfield-research.md) that read most sources through summaries. A related [bring-up proposal](../experiences/advance-intent-brownfield-start.md) was not tested; its effort estimates are illustrative.
- Concord report: [Binding goals to outcomes](../library/concord/goal-to-outcome-binding.md) separates an objective, its checks and revisable candidates.

## Who resolves uncertainty?

- [Planning decisions and unanswered questions](../library/charcoal/07-planning-decisions.md)
- [Elicitation methods and checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) measures missed clarification; [SWE-Clar](../library/li-2026-swe-clar.md) compares when to finish clarification in simulated greenfield work.
- Synthesis: [When should a coding agent clarify?](../syntheses/when-to-clarify.md)
- First-hand cases: [inferred check results](../experiences/goost-contract-checks.md) and [Goost to structured work](../experiences/goost-to-advance.md).
- Lesson: [replace the boundary](../lessons/replace-the-boundary.md).
- Recording a disposition for each concern and ordering questions by dependency are recommended in a [source read of Charcoal](../library/advance/intent/advance-intent-charcoal.md) that did not run the system; its benchmark account is secondary, not independent confirmation.
- An Advance [elicitation proposal](../experiences/advance-intent-contract-elicitation.md) combines drafting, investigation and explicit dispositions; the combined workflow has not been evaluated.
- Covering a reference question set does not replace owner judgment, and survey results may not transfer to software decisions, according to a [question-flow research review](../library/advance/intent/advance-intent-question-research.md). A related [question-flow proposal](../experiences/advance-intent-question-flow.md) has no measured session.
- Who decides when the brief leaves a choice open? In one [ownership case](../experiences/advance-intent-ownership-and-silence.md), the team proposed giving agents more authority but recorded no approval or test of that change. See also the [open questions about intent and authority](../experiences/advance-questions.md#foundational-questions-crosswalk).

## How can missing requirements be found?

- Similarity-based gap finding needs a reference, such as withheld text or seeded omissions, and can mistake a nearby answer for a settled concern, according to secondary evidence in a [gap-analysis review](../library/advance/intent/advance-intent-gap-analysis.md); its seeded-omission experiment did not run.
- A related [gap-finding proposal](../experiences/advance-intent-gap-finding.md) describes candidate gaps and false splits, not a measured service or established completeness.

## How do goals hold over a long task?

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): a stronger goal statement reduced drift under pressure. Some drift remained after a goal switch with the strong prompt, but switching had no weak-prompt control; inaction drift scores exceeded action scores.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): contrary examples in hardcoded chat histories drew tested models away from explicit instructions in some conditions, with substantial differences by model and task.
- Synthesis: [Which agent rules help?](../syntheses/which-agent-rules-help.md#availability-is-not-compliance)
- A [design walkthrough](../experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points) explores keeping the required outcome fixed while changing how agents split and order the work. It illustrates a proposal, not a successful run.


## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [Orchestration](orchestration.md)
