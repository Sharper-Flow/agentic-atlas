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
- Advance's [foundation design](../experiences/advance-foundation.md#choices-and-rationale) separates user-owned intent from an engineering plan; it records a design, not an implemented system.
- In an [existing-repository research review](../library/advance/intent/advance-intent-brownfield-research.md), recovered behavior is a lead rather than a complete intent inventory. Its sources were mostly read through summaries. The related [bring-up proposal](../experiences/advance-intent-brownfield-start.md) was not tested; its effort estimates are illustrative.

## Who resolves uncertainty?

- [Planning decisions and unanswered questions](../library/charcoal/07-planning-decisions.md)
- [Elicitation methods and checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) measures missed clarification; [SWE-Clar](../library/li-2026-swe-clar.md) compares when to finish clarification in simulated greenfield work.
- First-hand cases: [inferred check results](../experiences/goost-contract-checks.md) and [Goost to structured work](../experiences/goost-to-advance.md).
- Lesson: [replace the boundary](../lessons/replace-the-boundary.md).
- Advance's [Charcoal source read](../library/advance/intent/advance-intent-charcoal.md) describes concern dispositions and dependency-ordered questions without running the system; its benchmark account is secondary, not independent confirmation.
- Its [elicitation proposal](../experiences/advance-intent-contract-elicitation.md) combines drafting, investigation and explicit dispositions; the combined workflow has not been evaluated.
- A [question-flow research review](../library/advance/intent/advance-intent-question-research.md) distinguishes reference-set coverage from owner judgment and cautions that survey results may not transfer to software decisions. A related [question-flow proposal](../experiences/advance-intent-question-flow.md) has no measured session.
- The [ownership and silence case](../experiences/advance-intent-ownership-and-silence.md) records an unresolved distinction between a broader approved reservation and a narrower proposal, not a tested control. Advance's [foundational questions](../experiences/advance-questions.md#foundational-questions-crosswalk) document further unresolved intent and authority questions.

## How can missing requirements be found?

- Advance's [gap-analysis review](../library/advance/intent/advance-intent-gap-analysis.md) reports secondary evidence that similarity needs a reference and can mislead; its seeded-omission experiment did not run.
- The related [gap-finding proposal](../experiences/advance-intent-gap-finding.md) describes candidate gaps and false splits, not a measured service or established completeness.

## How do goals hold over a long task?

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): a stronger goal statement reduced drift under pressure. Some drift remained after a goal switch with the strong prompt, but switching had no weak-prompt control; inaction drift scores exceeded action scores.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): contrary examples in hardcoded chat histories drew tested models away from explicit instructions in some conditions, with substantial differences by model and task.
- Advance's [work-item walkthrough](../experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points) illustrates proposed returns and unresolved joins, not a successful run.

## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [Orchestration](orchestration.md)
