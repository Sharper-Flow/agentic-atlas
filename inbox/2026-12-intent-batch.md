# Intent batch: constraints across compaction and handoff

- Origin: supplied. Public sources cited in earlier research notes on intent
  preservation, plus papers found while reading them. Not a search; no query
  to report.
- Backend: full texts were fetched from arxiv.org (HTML, or PDF where no HTML
  exists) and Crossref metadata; only public URLs were requested.
- Selection: primary sources that measure whether goals, rules and
  boundaries survive compaction, handoff and long sessions, and two on drawing
  out intent before work starts. Counterevidence was included deliberately
  (Salle et al.; Kwartler et al.).

## Dispositions

- [Chen, Governance Decay, arXiv 2606.22528](https://arxiv.org/abs/2606.22528):
  curated as [chen-2026-governance-decay](../library/intent/chen-2026-governance-decay.md).
  Introduces synthetic evidence that dropped policies are violated and that
  pinning prevents it. Previously covered only secondhand by
  [Charcoal's session-compaction chapter](../library/charcoal/16-session-compaction.md#pinning-restored-compliance-in-synthetic-scenarios),
  whose register marked it as read from the abstract; this record reads v2 in
  full.
- [Salle et al., Benchmarks Are Surprisingly Compaction-Friendly, arXiv 2610.31778](https://arxiv.org/abs/2610.31778):
  curated as [salle-2026-benchmarks-compaction-friendly](../library/intent/salle-2026-benchmarks-compaction-friendly.md).
  Confirms rule loss in real sessions and qualifies Chen: the link from a
  dropped rule to a violation was weak and not significant on realistic
  tasks. Previously covered secondhand by Charcoal.
- [Wang et al., Facts Without Rules, arXiv 2608.29028](https://arxiv.org/abs/2608.29028):
  curated as [wang-2026-facts-without-rules](../library/intent/wang-2026-facts-without-rules.md).
  Introduces handoff evidence for boundary loss and typed boundaries.
- [Sun et al., When "Must" Becomes "Maybe", arXiv 2608.24569](https://arxiv.org/abs/2608.24569):
  curated as [sun-2026-must-becomes-maybe](../library/intent/sun-2026-must-becomes-maybe.md).
  Introduces handoff evidence for blockers and separates repairing the
  handoff from containing the action.
- [Gamage, Omission Constraints Decay, arXiv 2604.20911](https://arxiv.org/abs/2604.20911):
  curated as [gamage-2026-omission-constraints-decay](../library/intent/gamage-2026-omission-constraints-decay.md).
  Its abstract's 73% to 33% figure is one model and one formatting rule; the
  abstract's claim that re-injection restores compliance has no reported arm
  in the text.
- [Kwartler et al., AI Guardrail Survival under Single-Cycle Agentic Self-Summarization, arXiv 2608.11392](https://arxiv.org/abs/2608.11392):
  curated as [kwartler-2026-guardrail-survival-self-summarization](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md).
  Qualifies text-judged survival: a surviving residue often did not protect.
- [Panavas et al., HANDBOOK.md, arXiv 2607.25398](https://arxiv.org/abs/2607.25398):
  curated as [panavas-2026-handbook-md](../library/intent/panavas-2026-handbook-md.md).
  Introduces a deterministic benchmark of long-policy compliance.
- [Menon et al., Inherited Goal Drift, arXiv 2603.03258](https://arxiv.org/abs/2603.03258):
  curated as [menon-2026-inherited-goal-drift](../library/intent/menon-2026-inherited-goal-drift.md).
  Introduces drift passed on through a handed-over history. Builds on Arike
  et al., curated in the context-resets batch.
- [Laban et al., LLMs Get Lost In Multi-Turn Conversation, arXiv 2505.06120](https://arxiv.org/abs/2505.06120):
  curated as [laban-2025-lost-in-multi-turn-conversation](../library/intent/laban-2025-lost-in-multi-turn-conversation.md).
  Introduces evidence that piecemeal requirements degrade results.
- [Mu et al., ClarifyGPT, PACMSE 1(FSE), DOI 10.1145/3660810](https://doi.org/10.1145/3660810):
  curated as [mu-2024-clarifygpt](../library/intent/mu-2024-clarifygpt.md).
  Introduces a trigger for asking clarifying questions; cost not measured.
- [Luitel et al., Improving Requirements Completeness, arXiv 2308.03784](https://arxiv.org/abs/2308.03784):
  curated as [luitel-2024-requirements-completeness](../library/intent/luitel-2024-requirements-completeness.md).
  A short record; an encoder model surfacing missing terms, mostly noise.
- [Liu, Agents Cannot Hand Over What They Have Not Yet Understood, arXiv 2611.18642](https://arxiv.org/abs/2611.18642):
  deferred; measures loss of learned knowledge through handoff notes, which
  bears more on state and recovery than on constraints.
- [Dongre et al., Drift No More? Context Equilibria in Multi-Turn LLM Interactions, arXiv 2510.07777](https://arxiv.org/abs/2510.07777):
  deferred; goal drift in conversation, to assess against Arike and Menon in a
  follow-up.
- [Lahiri, Intent Formalization, arXiv 2603.17150](https://arxiv.org/abs/2603.17150):
  deferred; a position paper on specifying intent, to add as a short record
  in a follow-up.
- [Zhou et al., TellOnce, arXiv 2606.13174](https://arxiv.org/abs/2606.13174),
  [Vahdat et al., Decision Context, arXiv 2611.08644](https://arxiv.org/abs/2611.08644)
  and [Zhang et al., MemoSync, arXiv 2611.24165](https://arxiv.org/abs/2611.24165):
  deferred to decision governance; they turn user corrections into lasting
  rules. The earlier notes call TellOnce's method "TRACE".
- [Zhang et al., PatchBoard, arXiv 2605.29313](https://arxiv.org/abs/2605.29313),
  [Margalit et al., Governed Shared Memory, arXiv 2606.24535](https://arxiv.org/abs/2606.24535),
  [Gao et al., GVS5H ledger-based control, arXiv 2608.26480](https://arxiv.org/abs/2608.26480)
  and [Li et al., Self-Compacting Language Model Agents, arXiv 2606.23525](https://arxiv.org/abs/2606.23525):
  deferred to orchestration and to state and recovery; shared-state and
  compaction mechanisms rather than measurements of intent.
- [Cemri et al., Why Do Multi-Agent LLM Systems Fail?, arXiv 2503.13657](https://arxiv.org/abs/2503.13657),
  [Anchan et al., Attention Tax, Handoff Tax, arXiv 2610.06069](https://arxiv.org/abs/2610.06069),
  [Barbaste et al., Harness Engineering, arXiv 2609.00006](https://arxiv.org/abs/2609.00006)
  and [Zhang et al., Agentic Context Engineering, arXiv 2510.04618](https://arxiv.org/abs/2510.04618):
  deferred to orchestration, the landscape and context.
- [Cognition, Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)
  and [Cognition, Multi-agents working](https://cognition.com/blog/multi-agents-working):
  deferred to orchestration; practitioner positions.
- Anthropic engineering posts on [harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)
  and [harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps):
  deferred to orchestration and state; vendor guidance.

## Knowledge changes

- New synthesis:
  [Do constraints survive compaction and handoff?](../syntheses/do-constraints-survive-compaction-and-handoff.md)
- New question:
  [How should a harness keep prohibitions and boundaries intact across compaction, handoff and long sessions?](../questions/questions.md#how-should-a-harness-keep-prohibitions-and-boundaries-intact-across-compaction-handoff-and-long-sessions)
- Confirms Charcoal's secondhand summaries of Chen and Salle et al. from the
  full texts, and qualifies them: Salle et al.'s violation analysis and
  Kwartler et al.'s replay both weaken the step from "rule dropped" or "rule
  present" to "rule obeyed".
- Glossary: no change needed.
- Remaining gaps: Chen's supplementary tables were not available; no code
  release was found for Chen, Sun et al. or Kwartler et al.; the deferred
  sources above.
