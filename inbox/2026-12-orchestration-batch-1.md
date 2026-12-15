# Orchestration batch 1: held, model-written and evolved structure

- Origin: supplied. Sources cited in the TurboGoost project's research notes
  on orchestration, code as orchestration and self-evolving orchestration
  (2026-12-11), plus sources the Intent batch deferred to orchestration
  (`inbox/2026-12-intent-batch.md`, in review). Not a search; the one query
  used is reported below.
- Retrieval: each curated paper was read on 2026-12-15 from its public arXiv
  HTML page and abstract record by direct fetch, and the Anthropic code
  execution post from its public page. The Anthropic dynamic-workflows post
  and the two Cognition posts could not be fetched directly from this
  environment and were read through a page-fetch tool that returns a model
  summary of a stored copy. Review later the same day read all three pages
  in full by direct fetch and corrected the records against them. Titles of deferred papers were taken from their public arXiv
  abstract pages the same day. Only public URLs were sent. The operator
  approved web search and direct page fetch as the backends for these
  batches.
- Search: one web search, `"A harness for every task" dynamic workflows
  Claude Code`, to recover the public URL of the dynamic-workflows post.
- Selection: primary sources on whether orchestration structure should be
  held in code, written by the model per task or evolved, and on when
  splitting work across agents pays. Sources on shared-state mechanisms are
  deferred to state, concurrency and recovery. The landscape batch holds the
  harness source-code study and practitioner harness posts.

## Dispositions

- [Oota et al., Do LLM Agents Execute the Plans They Declare?, arXiv 2609.38108](https://arxiv.org/abs/2609.38108):
  curated as [oota-2026-planning-as-routing](../library/orchestration/oota-2026-planning-as-routing.md).
  Confirms, with a primary read, Advance's account of plan execution against
  plan choice, and corrects its "0.48 to 0.92" attribution.
- [Cheng et al., OOPMAS, arXiv 2610.07787](https://arxiv.org/abs/2610.07787):
  curated as [cheng-2026-oopmas](../library/orchestration/cheng-2026-oopmas.md).
  Qualifies Advance's summary: no held-out split is described, results are
  best of two configurations, and baselines ran outside their design.
- [Gao et al., GVS5H, arXiv 2608.26480](https://arxiv.org/abs/2608.26480):
  curated as [gao-2026-gvs5h-self-orchestration](../library/orchestration/gao-2026-gvs5h-self-orchestration.md).
  Introduces a code-run manager and worker loop coordinating through files.
- [Anchan and Sen, Attention Tax, Handoff Tax, arXiv 2610.06069](https://arxiv.org/abs/2610.06069):
  curated as [anchan-2026-attention-tax-handoff-tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md).
  Introduces a measured test of when splitting sequential work pays;
  qualifies Advance's account of equal-budget comparisons.
- [Zhang et al., AFlow, arXiv 2410.10762](https://arxiv.org/abs/2410.10762):
  curated as [zhang-2024-aflow](../library/orchestration/zhang-2024-aflow.md).
- [Robeyns et al., A Self-Improving Coding Agent, arXiv 2504.15228](https://arxiv.org/abs/2504.15228):
  curated as [robeyns-2025-self-improving-coding-agent](../library/orchestration/robeyns-2025-self-improving-coding-agent.md).
- [Zhao et al., Can Coding Agents Sustain Continual Evolution without Forgetting?, arXiv 2611.03219](https://arxiv.org/abs/2611.03219):
  curated as [zhao-2026-continual-harness-evolution](../library/orchestration/zhao-2026-continual-harness-evolution.md).
  Challenges self-evolution results measured only on the tasks used for
  selection.
- [Anthropic, Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp):
  curated as [anthropic-2025-code-execution-with-mcp](../library/orchestration/anthropic-2025-code-execution-with-mcp.md);
  vendor guidance, also summarized in Charcoal's tooling chapter.
- [Anthropic, A harness for every task: dynamic workflows in Claude Code](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code):
  curated as [anthropic-2026-dynamic-workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md);
  vendor guidance without measurements.
- [Cognition, Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)
  and [Cognition, Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working):
  curated as [cognition-2025-dont-build-multi-agents](../library/orchestration/cognition-2025-dont-build-multi-agents.md)
  and [cognition-2026-multi-agents-working](../library/orchestration/cognition-2026-multi-agents-working.md);
  practitioner positions without measurements.
- [Cemri et al., Why Do Multi-Agent LLM Systems Fail?, arXiv 2503.13657](https://arxiv.org/abs/2503.13657):
  skipped as a duplicate; [Charcoal's multi-agent failures chapter](../library/charcoal/18-multi-agent-failures.md)
  already traces the v3 text, including the intervention case studies.
- Deferred to a later orchestration batch (harness search and
  self-improvement methods, several reimplemented by Zhao et al.); see
  [batch 2](2026-12-orchestration-batch-2.md) for their dispositions:
  [Lee et al., Meta-Harness, arXiv 2603.28052](https://arxiv.org/abs/2603.28052);
  [Lin et al., Agentic Harness Engineering, arXiv 2604.25850](https://arxiv.org/abs/2604.25850);
  [Shah et al., Harnesses That Improve Themselves, arXiv 2611.22299](https://arxiv.org/abs/2611.22299);
  [Yu et al., OpenForgeRL, arXiv 2607.21557](https://arxiv.org/abs/2607.21557);
  [Hu et al., Automated Design of Agentic Systems, arXiv 2408.08435](https://arxiv.org/abs/2408.08435);
  [Zhang et al., Darwin Gödel Machine, arXiv 2505.22954](https://arxiv.org/abs/2505.22954);
  [Gao et al., FlowReasoner, arXiv 2504.15257](https://arxiv.org/abs/2504.15257);
  [Wei et al., Self-Evolving Agent Harness, arXiv 2610.18813](https://arxiv.org/abs/2610.18813);
  [Zhou et al., Self-Evolving Coding Agents, arXiv 2608.03392](https://arxiv.org/abs/2608.03392);
  [Zhang et al., Multi-agent Architecture Search via Agentic Supernet, arXiv 2502.04180](https://arxiv.org/abs/2502.04180);
  [Zhang et al., MetaAgent, arXiv 2507.22606](https://arxiv.org/abs/2507.22606).
- Deferred to a later batch on code-held process (covered secondhand in
  [Advance's model-slots report](../library/advance/execution/model-slots.md)):
  [Li et al., SOPBench, arXiv 2503.08669](https://arxiv.org/abs/2503.08669);
  [Qiu et al., Blueprint First, Model Second, arXiv 2508.02721](https://arxiv.org/abs/2508.02721);
  [Malik, Progressive Crystallization, arXiv 2607.07052](https://arxiv.org/abs/2607.07052).
- Deferred to a later batch on delegation cost (covered secondhand in
  [Advance's budgets brief](../library/advance/briefs/budgets-and-stopping.md)):
  [Tran and Kiela, Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets, arXiv 2604.02460](https://arxiv.org/abs/2604.02460);
  [Yuan et al., When to Use Subagents, arXiv 2609.19759](https://arxiv.org/abs/2609.19759).
- Deferred to state, concurrency and recovery (shared-state and compaction
  mechanisms, not orchestration measurements):
  [Zhang et al., PatchBoard, arXiv 2605.29313](https://arxiv.org/abs/2605.29313);
  [Margalit et al., Governed Shared Memory, arXiv 2606.24535](https://arxiv.org/abs/2606.24535);
  [Li et al., Self-Compacting Language Model Agents, arXiv 2606.23525](https://arxiv.org/abs/2606.23525).

## Knowledge changes

- New synthesis:
  [Should the structure of agent work be held in code, written by the model for each task, or evolved over time?](../syntheses/orchestration-structure.md)
- New question:
  [Should the structure of agent work be held in code, written by the model, or evolved?](../questions/questions.md#should-the-structure-of-agent-work-be-held-in-code-written-by-the-model-or-evolved)
- [Delegation cost question](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change):
  evidence adds the ledger-task and GVS5H results; neither counts accepted
  changes.
- Advance secondary accounts: Oota et al.'s and OOPMAS's primary records
  correct or qualify the [dynamic orchestration report](../library/advance/execution/dynamic-orchestration.md);
  Oota et al. **supports** the [model-slots report's](../library/advance/execution/model-slots.md#process-compliance-is-not-the-same-as-optimal-task-structure)
  prompted-compliance claim from a different study; Anchan and Sen
  **qualify** the [budgets brief's](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents)
  equal-budget claim.
- Reading guides: new sections in [orchestration](../topics/orchestration.md),
  [cost and models](../topics/cost-and-models.md) and
  [security and trust](../topics/security-and-trust.md); entries in
  [context](../topics/context.md), [verification](../topics/verification.md),
  [decision governance](../topics/decision-governance.md) and
  [state, concurrency and recovery](../topics/state-concurrency-and-recovery.md).
- Glossary: no change needed.
- Remaining gaps: no source compares fixed, model-written and evolved
  orchestration on held-out repository tasks, and none counts cost per
  accepted change.
