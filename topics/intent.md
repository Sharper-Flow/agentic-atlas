# Intent

[Subject map](../TOPICS.md#intent) — How do goals and constraints survive discovery and handoffs?

Start with [task briefs](../library/charcoal/01-task-briefs.md) for outcomes and proof, then follow [research and elicitation](../library/charcoal/08-research-and-elicitation-loops.md) for carrying answers into a specification.

Terms: [Intent](../concepts/glossary.md#intent) · [Brief](../concepts/glossary.md#brief) · [Elicitation](../concepts/glossary.md#elicitation) · [Handoff](../concepts/glossary.md#handoff) · [Greenfield](../concepts/glossary.md#greenfield) · [Intent Contract](../concepts/glossary.md#intent-contract) · [Engineering Plan](../concepts/glossary.md#engineering-plan) · [Clarification](../concepts/glossary.md#clarification) · [Constraint survival](../concepts/glossary.md#constraint-survival) · [Goal drift](../concepts/glossary.md#goal-drift)

## What should a brief communicate?

- [Which parts of specification workflows are worth keeping?](../syntheses/what-to-keep-from-spec-workflows.md) separates agreeing on an outcome from requiring every planning stage.
- [Horthy](../library/intent/horthy-2026-context-engineering.md) describes research, design and planning phases linked by documents, with human review at design; retention and outcomes were not measured.
- [Pocock's feature case](../library/orchestration/pocock-2026-21000-line-feature.md) describes a glossary, prototypes and a specification before delegation; it has no unstructured-prompting baseline.
- [Outcomes, proof and what agents may not ask](../library/charcoal/02-communicating-with-agents.md)
- [Greenfield context before the first slice](../library/charcoal/03-greenfield-context.md)
- [Constraints by role](../library/charcoal/12-constraints-by-role.md)
- [Charcoal's guide to coding context](../library/charcoal/README.md)
- [CAFE(S) context quality](../library/houck-2026-cafes-context-quality.md)
- Drafting before coding: [ReqClarifyBench](../library/chen-2026-reqclarifybench.md), [NL2Repo-Bench](../library/ding-2026-nl2repo-bench.md) and [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md) use different tasks and graders.
- Acceptance in one Java service: [Are Harnesses Worth the Cost?](../library/jain-2026-harness-cost.md) pairs a detailed brief and a guidance-and-feedback bundle with external tests.
- Practitioner accounts: [Asana's spec, code and tests shared a mistaken design](../library/li-batra-2026-asana-spec-driven.md#a-shared-spec-can-preserve-a-mistaken-design); [one team retained intent and evidence after retiring its pipeline](../library/ocallaghan-2026-retiring-spec-pipelines.md#retiring-the-pipeline-retained-intent-and-evidence). Neither account establishes a general outcome.
- User-owned intent and an agent-owned engineering plan were kept as separate records in [Advance's foundation design](../experiences/advance-foundation.md#choices-and-rationale), a recorded design rather than an implemented system.
- Behavior recovered from an existing repository is a lead, not a complete intent inventory, according to an [existing-repository research review](../library/advance/intent/advance-intent-brownfield-research.md) that read most sources through summaries. A related [bring-up proposal](../experiences/advance-intent-brownfield-start.md) was not tested; its effort estimates are illustrative.
- Concord report: [Binding goals to outcomes](../library/concord/goal-to-outcome-binding.md) separates an objective, its checks and revisable candidates.

## Who resolves uncertainty?

- The [agentic development lifecycle](../patterns/agentic-development-lifecycle.md#modes-and-the-planning-cut) proposes resolving blocking questions before a planning cut or feature merge.
- [Pocock's interview](../library/intent/pocock-2026-pragmatic-engineer-interview.md) explains why he interviews the operator before writing a spec. [Dated skill changes](../library/intent/pocock-2026-skills-repo-h2.md) show how the interview and its stopping rules evolved.

- [Planning decisions and unanswered questions](../library/charcoal/07-planning-decisions.md)
- [Elicitation methods and checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Clarification](../concepts/glossary.md#clarification): [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) measures missed clarification; [SWE-Clar](../library/li-2026-swe-clar.md) compares when to finish clarification in simulated greenfield work.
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

## Do constraints survive compaction and handoff?

The [constraints synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md) compares five measurements of rule loss; its [research question](../questions/questions.md#how-should-a-harness-keep-prohibitions-and-boundaries-intact-across-compaction-handoff-and-long-sessions) asks how a harness should keep prohibitions and boundaries intact.

- What should a handoff carry beyond the next step? [Derive handoffs from the record](../patterns/handoff-from-the-record.md) proposes carrying constraints and evidence identity; its complete mechanism is untested.
- [Governance Decay](../library/chen-2026-governance-decay.md): on a synthetic benchmark, dropped operator policies were violated 38% of the time; pinning them outside compaction restored compliance, except against an operator impersonation.
- [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md): in real sessions, summaries dropped process and scope instructions about six times as often as feature requirements; the link to later violations was not significant.
- [Facts Without Rules](../library/intent/wang-2026-facts-without-rules.md): handoff summaries kept facts and dropped who may use them; explicit or typed boundaries cut leakage.
- [When "Must" Becomes "Maybe"](../library/intent/sun-2026-must-becomes-maybe.md): handoffs turned blockers into caveats; restoring a stop label and three fields restored them.
- [Omission Constraints Decay](../library/intent/gamage-2026-omission-constraints-decay.md): formatting prohibitions decayed with conversation depth in some models while requirements held.
- [Inherited Goal Drift](../library/intent/menon-2026-inherited-goal-drift.md): in a trading simulation, models that held their goal alone adopted drift when they continued a drifted trajectory; in a triage simulation most recovered.
- [AI Guardrail Survival under Self-Summarization](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md): a rule kept only in vague form after compaction usually failed to stop the prohibited action.
- [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md): agents governed by long policy documents usually failed at least one policy criterion, often a control.

## Can intent be drawn out before work starts?

- [LLMs Get Lost In Multi-Turn Conversation](../library/intent/laban-2025-lost-in-multi-turn-conversation.md): when a request arrived in pieces, performance fell 39% on average; stating everything up front recovered it.
- [ClarifyGPT](../library/intent/mu-2024-clarifygpt.md): asking clarifying questions when sampled programs disagreed raised benchmark pass rates, with real answers on one benchmark and simulated answers that saw the tests on four; cost not measured.
- [Requirements completeness with a language model](../library/intent/luitel-2024-requirements-completeness.md): masked-word prediction surfaced some missing terms, mostly as noise.

## How do goals hold over a long task?

- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md): a stronger goal statement reduced drift under pressure. Some drift remained after a goal switch with the strong prompt, but switching had no weak-prompt control; inaction drift scores exceeded action scores.
- [TellOnce](../library/decision-governance/zhou-2026-tellonce.md): user corrections stored as scoped, checked rules were followed more on later tasks than the same rules as text, with simulated users on non-coding benchmarks.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md): contrary examples in hardcoded chat histories drew tested models away from explicit instructions in some conditions, with substantial differences by model and task.
- Synthesis: [Which agent rules help?](../syntheses/which-agent-rules-help.md#availability-is-not-compliance)
- A [design walkthrough](../experiences/advance-architecture-design.md#example-one-work-item-through-proposed-act-points) explores keeping the required outcome fixed while changing how agents split and order the work. It illustrates a proposal, not a successful run.
- First-hand case: Concord's [goal binding](../experiences/concord-goal-binding.md) names goal displacement and verb dilution as ways work closes as complete while delivering something else.


## Adjacent guides

[Context](context.md) · [Decision governance](decision-governance.md) · [Verification](verification.md) · [Orchestration](orchestration.md)
