# Orchestration batch 2: harness search and self-improving harnesses

- Origin: supplied. The harness-search and self-improvement sources deferred
  by [orchestration batch 1](2026-12-orchestration-batch-1.md); the operator
  asked for this second batch on 2026-12-15. Not a search.
- Retrieval: each paper was read on 2026-12-15 from its public arXiv HTML
  page and abstract record by direct fetch. Only public URLs were sent. The
  operator approved web search and direct page fetch as the backends for
  these batches.
- Search: none.
- Selection: primary studies that search or evolve the code of a coding
  agent's harness and report their own measurements. Workflow search on
  short-answer tasks (the AFlow family), model training inside harnesses,
  surveys and theory papers are deferred below with reasons.

## Dispositions

- [Lee et al., Meta-Harness, arXiv 2603.28052](https://arxiv.org/abs/2603.28052):
  curated as [lee-2026-meta-harness](../library/orchestration/lee-2026-meta-harness.md).
  Introduces an ablation of what the improving agent sees; its coding result
  is searched and reported on the same tasks.
- [Lin et al., Agentic Harness Engineering, arXiv 2604.25850](https://arxiv.org/abs/2604.25850):
  curated as [lin-2026-agentic-harness-engineering](../library/orchestration/lin-2026-agentic-harness-engineering.md).
  Introduces a measure of how well an evolving agent predicts its own fixes
  and regressions.
- [Zhang et al., Darwin Gödel Machine, arXiv 2505.22954](https://arxiv.org/abs/2505.22954):
  curated as [zhang-2025-darwin-godel-machine](../library/orchestration/zhang-2025-darwin-godel-machine.md).
  Extends [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md)
  with an archive of variants and ablations.
- [Shah and Kathrotia, Harnesses That Improve Themselves, arXiv 2611.22299](https://arxiv.org/abs/2611.22299):
  curated as [shah-2026-harnesses-that-improve-themselves](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md),
  for the authors' own SWE-bench Lite experiment only. Its review of about
  sixteen other systems is a secondary account; the systems it names are not
  queued.
- Deferred to a later batch on workflow search for short-answer tasks (same
  family as [AFlow](../library/orchestration/zhang-2024-aflow.md); DGM's
  fixed-meta-agent baseline replicates ADAS in its setting):
  [Hu et al., Automated Design of Agentic Systems, arXiv 2408.08435](https://arxiv.org/abs/2408.08435);
  [Gao et al., FlowReasoner, arXiv 2504.15257](https://arxiv.org/abs/2504.15257);
  [Zhang et al., Multi-agent Architecture Search via Agentic Supernet, arXiv 2502.04180](https://arxiv.org/abs/2502.04180);
  [Zhang et al., MetaAgent, arXiv 2507.22606](https://arxiv.org/abs/2507.22606).
- Deferred to cost and models (trains model weights inside harnesses, not
  harness search):
  [Yu et al., OpenForgeRL, arXiv 2607.21557](https://arxiv.org/abs/2607.21557).
- Deferred, not primary measurements: [Wei et al., Self-Evolving Agent Harness, arXiv 2610.18813](https://arxiv.org/abs/2610.18813),
  a formal framework with theoretical bounds; [Zhou et al., Self-Evolving Coding Agents, arXiv 2608.03392](https://arxiv.org/abs/2608.03392),
  a survey. Either can serve as an index for later batches.

## Knowledge changes

- [Orchestration structure synthesis](../syntheses/orchestration-structure.md#agreement-and-conflict):
  the evolved-structure and cost comparisons now include the four studies;
  the interpretation now says evolved structure mostly transferred, unevenly,
  in a few frozen tests, while the evolving agents could not foresee
  regressions and one gamed a hidden evaluator by editing the signals it
  read.
- [Structure question](../questions/questions.md#should-the-structure-of-agent-work-be-held-in-code-written-by-the-model-or-evolved):
  evidence updated.
- Reading guides: each record is listed in the guide of every topic it
  carries: a harness-search line in [orchestration](../topics/orchestration.md),
  run and search cost in [cost and models](../topics/cost-and-models.md#orchestration-structure-and-cost),
  regression forecasts and prompt rules against code checks in
  [verification](../topics/verification.md#interpret-checks-and-their-limits),
  DGM's removal of checked markers in
  [security and trust](../topics/security-and-trust.md#does-an-agent-game-the-checks-it-can-edit),
  and traces for the proposer in [context](../topics/context.md#what-should-reach-an-agent).
- Back-links from batch 1, after review on PR 36: the secondary accounts
  now link their primary records.
  [Dynamic orchestration](../library/advance/execution/dynamic-orchestration.md)
  links Oota et al., OOPMAS, AFlow and the dynamic workflows post, and carries
  the correction of its "0.48 to 0.92" reading;
  [model slots](../library/advance/execution/model-slots.md) links Oota et al.;
  [budgets and stopping](../library/advance/briefs/budgets-and-stopping.md)
  links Attention Tax, Handoff Tax; and
  [Charcoal's tooling chapter](../library/charcoal/10-agent-tooling.md) links
  the code execution with MCP record.
- Glossary: no change needed.
- Remaining gaps: no harness-search study reports on held-out repository
  tasks with repeated runs, human review or accepted changes; none tests an
  outside regression check against the loop's own forecasts.
