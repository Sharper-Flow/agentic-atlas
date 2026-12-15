+++
id = "charcoal-planning-decisions"
title = "Planning decisions: who owns the unanswered questions"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md"
kind = "research synthesis"
date = ""
topics = ["intent", "decision-governance"]
related = ["charcoal-foundation-order"]
+++

# Planning decisions: who owns the unanswered questions

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Decision governance](../../TOPICS.md#decision-governance).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Investigate facts but ask about preferences

Charcoal gives the intent owner responsibility for success and material ambiguity. Engineers translate outcomes into checks; agents can investigate feasibility. In reviewer-reported HumanEvalComm results, over 60% of responses to 762 ambiguous tasks produced code rather than questions. Learning to Ask found key information missing in 56% of 1,000 real queries. Neither study assigns decision rights by job title.

[Charcoal, lines 3–11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md#L3-L11); [HumanEvalComm](https://arxiv.org/abs/2406.00215); [Codex best practices](https://developers.openai.com/codex/learn/best-practices/); [Learning to Ask](https://aclanthology.org/2025.emnlp-main.1104/); [Codex plan template](https://github.com/openai/codex/blob/main/codex-rs/collaboration-mode-templates/templates/plan.md).

### Set risk limits and name the operator

Charcoal recommends recording time or resource limits, exclusions, acceptable risk, escalation boundaries and who will operate or retire the result. A reviewer report on industrial performance requirements found 68% incomplete, including missing context, load, measurement or timing. That observation motivates measurable thresholds but does not test Charcoal’s ownership model.

[Charcoal, lines 13–19](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md#L13-L19).

### Important qualities may go undocumented

In 398 survey responses reported by Robiolo et al., at most 22% of those who considered each of maintainability, reliability, usability or performance important documented that quality. Charcoal also suggests checking empty states, denied access, partial failure, existing data and external consumers. The survey describes reported practice, not defect rates for those omissions.

[Charcoal, lines 23–29](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md#L23-L29); [Robiolo et al.](https://arxiv.org/abs/1909.12716); [Spec Kit checklist](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md); [Spec Kit](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md); [Codex plan template](https://github.com/openai/codex/blob/main/codex-rs/collaboration-mode-templates/templates/plan.md).

### An agent stopping early is not a rollout failure rate

Charcoal proposes naming cost ceilings, monitoring, rollback and stop criteria, and checking whether accessibility, localization and abuse cases apply. MAST identifies missed termination conditions and incomplete verification in agent traces. It does not measure how frequently engineering teams omit production rollout plans.

[Charcoal, lines 31–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md#L31-L35); [Spec Kit](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md); [MAST](https://arxiv.org/abs/2503.13657).

### Keep assumptions separate from decisions

Charcoal’s proposed record ties affected users and goals to checks, scope, risk limits, migration and rollout. It separates what the team decided, what the agent may decide, when to ask and what remains to verify. Omit inapplicable fields. Vendor templates illustrate the practice; no cited study ranks the decisions. Charcoal could not identify a joint Ameller–Eckhardt paper.

[Charcoal, lines 39–56](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md#L39-L56); [Codex plan template](https://github.com/openai/codex/blob/main/codex-rs/collaboration-mode-templates/templates/plan.md); [Kiro specs](https://kiro.dev/docs/specs/).

extends: [Order decisions by dependency](04-foundation-order.md#order-decisions-by-dependency) — The decision record adds ownership and escalation to the timing of each choice.
