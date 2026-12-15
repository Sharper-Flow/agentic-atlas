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
  Independent matched-budget evidence across 13 tasks; qualifies the talk's
  attribution of shrinking edits to Cai rather than Tan.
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
- [Anthropic, self-replicating AI](https://www.anthropic.com/research/self-replicating-ai):
  deferred. Memento uses a workspace and notes; the 1.5-hour iteration timeout
  is specific to the serving experiment in appendix A, not a reset comparison.

## Knowledge changes

- [Breunig's context-inertia claim](../library/breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  now links the primary papers and distinguishes the slide's best replicate
  from Tan's mean.
- New synthesis:
  [Do context resets help long-running agents?](../syntheses/do-context-resets-help-long-running-agents.md)
- New question:
  [When should an agent clear its context, and what must carry over?](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over)
- Glossary: no change needed.
- Remaining gaps: code availability and independent reproduction for Cai et
  al. remain unknown; the end of Arike et al. could not be read.
