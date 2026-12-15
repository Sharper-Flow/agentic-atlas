# Context batch 2: resets and drift

- Origin: supplied. Sources deferred from
  [Context batch 1](2026-12-context-batch-1.md) as cited in Breunig's talk, plus
  two sources on drift and compaction from the same earlier research notes.
  Not a search; no query to report.
- Selection: primary sources on whether long histories degrade agent
  behaviour and whether clearing context helps.

## Dispositions

- [Tan et al., Scaling Discovery Requires Forgetting, arXiv 2610.20563](https://arxiv.org/abs/2610.20563):
  curated as [tan-2026-scaling-discovery-requires-forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md).
  Introduces matched-budget evidence for resets and measures edits shrinking.
- [Cai et al., Fork-and-Flush, arXiv 2610.07447](https://arxiv.org/abs/2610.07447):
  curated as [cai-2026-fork-and-flush](../library/cai-2026-fork-and-flush.md).
  Independent matched-budget evidence across 13 tasks; corrects an
  attribution in Breunig's slide.
- [Camassa and Shiller, Do as I Say, Not as I Do, arXiv 2605.20382](https://arxiv.org/abs/2605.20382):
  curated as [camassa-2026-instruction-induction-conflict](../library/camassa-2026-instruction-induction-conflict.md).
  Introduces controlled chat evidence that history can override instructions.
- [Arike et al., Evaluating Goal Drift in Language Model Agents, arXiv 2505.02709](https://arxiv.org/abs/2505.02709):
  curated as [arike-2025-goal-drift](../library/arike-2025-goal-drift.md).
  Introduces agent goal-drift measurements; pattern-matching evidence is
  suggestive only.
- [Rajasekaran et al., Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents):
  curated briefly as [rajasekaran-2025-effective-context-engineering](../library/rajasekaran-2025-effective-context-engineering.md).
  A vendor recommendation with no measurements.
- [Zhou and Freeman, "AI models may be capable of self-replicating without access to a datacenter", Anthropic, 2026-10-12](https://www.anthropic.com/research/self-replicating-ai):
  deferred as a record. It is the primary source for Memento, linked from
  Breunig's transcript, and describes what survives a restart (the workspace
  and a short set of notes). It is cited in the synthesis and question for
  carry-over, but its description of a harness is not a controlled
  comparison of reset policies.

## Knowledge changes

- [Breunig's context-inertia claim](../library/breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  now links the primary papers and notes that the slide values are best
  replicates.
- New synthesis:
  [Do context resets help long-running agents?](../syntheses/do-context-resets-help-long-running-agents.md)
- New question:
  [When should an agent clear its context, and what must carry over?](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over)
- Glossary: no change needed.
- Revised after review on 2026-12-15: the full texts, including Cai et al.'s
  appendices A, B, D and E, were read once arxiv.org was reachable. Changes:
  Tan et al.'s headline corrected (the team with forgetting led on all four
  tasks); reset-only tests separated from combined strategies; Cai et al.'s
  schedule evidence, LWE-rec exception and flush-only per-task losses added;
  Arike et al.'s prompt condition and two drift measures described;
  Camassa and Shiller's condition families and workshop-poster status stated.
- Remaining gaps: no code release confirmed for Tan et al., Cai et al. or
  Camassa and Shiller; which reset timing rule generalizes is untested.
