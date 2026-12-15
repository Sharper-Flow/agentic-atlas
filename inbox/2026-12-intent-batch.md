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
  duplicate of [chen-2026-governance-decay](../library/chen-2026-governance-decay.md),
  added on main while this batch was in progress. Not overwritten; three
  claims from this batch's full reading were appended (channel and strategy
  effects, framework reproductions, and the impersonation and injection
  results), and the topic Intent was added.
- [Salle et al., Benchmarks Are Surprisingly Compaction-Friendly, arXiv 2610.31778](https://arxiv.org/abs/2610.31778):
  duplicate of [salle-2026-compaction](../library/salle-2026-compaction.md),
  added on main while this batch was in progress. Not overwritten; one claim
  was appended (the dropped-rule violation analysis in §6.13, which qualifies
  Chen), with affiliations, the code link and the topic Intent.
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
  Introduces drift passed on through a handed-over history. Builds on
  [Arike et al.](../library/arike-2025-goal-drift.md), curated in the
  context-resets batch.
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
  Update: curated in the
  [State, concurrency and recovery batch](2026-12-state-concurrency-recovery-batch-1.md)
  as [liu-2026-agents-cannot-hand-over](../library/liu-2026-agents-cannot-hand-over.md).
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
  Update: all three curated in the
  [Decision governance batch](2026-12-decision-governance-batch-1.md) as
  [zhou-2026-tellonce](../library/decision-governance/zhou-2026-tellonce.md),
  [vahdat-2026-decision-context](../library/decision-governance/vahdat-2026-decision-context.md)
  and [zhang-2026-memosync](../library/decision-governance/zhang-2026-memosync.md).
- [Zhang et al., PatchBoard, arXiv 2605.29313](https://arxiv.org/abs/2605.29313),
  [Margalit et al., Governed Shared Memory, arXiv 2606.24535](https://arxiv.org/abs/2606.24535),
  [Gao et al., GVS5H ledger-based control, arXiv 2608.26480](https://arxiv.org/abs/2608.26480)
  and [Li et al., Self-Compacting Language Model Agents, arXiv 2606.23525](https://arxiv.org/abs/2606.23525):
  deferred to orchestration and to state and recovery; shared-state and
  compaction mechanisms rather than measurements of intent.
  Update: GVS5H curated in the
  [Orchestration batch](2026-12-orchestration-batch-1.md) as
  [gao-2026-gvs5h-self-orchestration](../library/orchestration/gao-2026-gvs5h-self-orchestration.md);
  the other three remain uncurated.
- [Cemri et al., Why Do Multi-Agent LLM Systems Fail?, arXiv 2503.13657](https://arxiv.org/abs/2503.13657),
  [Anchan et al., Attention Tax, Handoff Tax, arXiv 2610.06069](https://arxiv.org/abs/2610.06069),
  [Barbaste et al., Harness Engineering, arXiv 2609.00006](https://arxiv.org/abs/2609.00006)
  and [Zhang et al., Agentic Context Engineering, arXiv 2510.04618](https://arxiv.org/abs/2510.04618):
  deferred to orchestration, the landscape and context.
  Update: Attention Tax curated in the
  [Orchestration batch](2026-12-orchestration-batch-1.md) as
  [anchan-2026-attention-tax-handoff-tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md),
  and Harness Engineering in the
  [landscape batch](2026-12-the-landscape-batch-1.md) as
  [barbaste-2026-harness-engineering-eleven-systems](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md);
  Cemri et al. and Agentic Context Engineering remain uncurated.
- [Cognition, Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)
  and [Cognition, Multi-agents working](https://cognition.com/blog/multi-agents-working):
  deferred to orchestration; practitioner positions.
  Update: both curated in the
  [Orchestration batch](2026-12-orchestration-batch-1.md) as
  [cognition-2025-dont-build-multi-agents](../library/orchestration/cognition-2025-dont-build-multi-agents.md)
  and [cognition-2026-multi-agents-working](../library/orchestration/cognition-2026-multi-agents-working.md).
- Anthropic engineering posts on [harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)
  and [harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps):
  deferred to orchestration and state; vendor guidance.
  Update: the first post is curated in the
  [State, concurrency and recovery batch](2026-12-state-concurrency-recovery-batch-1.md) as
  [young-2025-anthropic-long-running-agent-harnesses](../library/young-2025-anthropic-long-running-agent-harnesses.md);
  the second remains uncurated.

## Knowledge changes

- New synthesis:
  [Do constraints survive compaction and handoff?](../syntheses/do-constraints-survive-compaction-and-handoff.md)
- New question:
  [How should a harness keep prohibitions and boundaries intact across compaction, handoff and long sessions?](../questions/questions.md#how-should-a-harness-keep-prohibitions-and-boundaries-intact-across-compaction-handoff-and-long-sessions)
- Extends the main-branch records of Chen and Salle et al. and qualifies
  them: Salle et al.'s violation analysis and
  Kwartler et al.'s replay both weaken the step from "rule dropped" or "rule
  present" to "rule obeyed".
- Glossary: no change needed.
- Remaining gaps: Chen's supplementary tables were not available; no code
  release was found for Chen or Sun et al.; the deferred
  sources above.

## Revision

- 2026-12-15, self-review against the PR 17 review standard: re-read each
  full text and appendix. Corrected Menon et al.'s triage result (the
  conditioning effect largely disappeared there) and added a cross-reference to
  the Arike record. Added Chen's counterfactual-summary and
  summarizer-by-agent ablations, and separated manipulated tests from
  associations in the synthesis. Added deeper-depth and per-model results
  (Gamage, Sun et al.), the low-withholding exception (Luitel et al.), the
  oracle simulated user (Mu et al.), external-annotator agreement and
  compute (Wang et al.), and artifact links (Laban et al.). Replaced
  "as above" cross-references and labelled affiliation interests as
  inferences.
