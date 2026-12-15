+++
id = "lin-2026-agentic-harness-engineering"
title = "Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses"
source = "Lin, J., Liu, S., Pan, C., Lin, L., Dou, S., Xi, Z., Huang, X., Yan, H., Han, Z., Gui, T., Jiang, Y.-G. Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses. arXiv:2604.25850v5, 2026. https://arxiv.org/abs/2604.25850"
kind = "preprint"
date = "2026-11-22"
topics = ["orchestration", "verification", "cost-and-models"]
related = ["zhao-2026-continual-harness-evolution", "lee-2026-meta-harness"]
+++

# Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses

## Scope and currency

- Source date: arXiv v5, 2026-11-22 (v1 2026-04-28). No venue is given, so
  refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v5, including limitations and
  appendix A on metrics.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: evolution on a split held out from evaluation; a repeat of
  the loop at other operating points; independent reimplementation (one
  exists: [Zhao et al.](zhao-2026-continual-harness-evolution.md) ran AHE
  across task types).
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by all claims below.

- Evaluation target: whether a loop that exposes each harness component as a
  file, distills trajectories into layered evidence and makes every edit
  carry a prediction checked next round can evolve a better coding-agent
  harness than human-designed and prompt-only self-evolving baselines.
- Method (§3): a debugger agent condenses rollouts; an evolve agent edits the
  system prompt, tools, middleware and long-term memory of the authors'
  NexAU framework and writes a change manifest naming tasks it expects to fix
  and to break; ineffective edits are rolled back by file.
- Task and models (§4.1): evolution on all 89 Terminal-Bench 2 tasks, one
  hour per task; all three agents use GPT-5.4 at high reasoning. Ten
  iterations from a bash-only seed took about 32 hours. Transfer to
  SWE-bench Verified (500 tasks) and five other model settings, without
  further evolution.
- Metric: pass@1 averaged over k rollouts per task, with infrastructure
  failures counted as failures; the value of k for each table was not found
  in the text read.
- Source quality: limited. Evolution and the headline result use the same 89
  tasks; transfer tests are held out; ablations by component. The title page
  lists Fudan University, the Shanghai Innovation Institute, Peking
  University and Shanghai Qiji Zhifeng Co., Ltd, a company: one of the two
  corresponding authors is there, and the three first authors did the work
  as interns there. The harness substrate is NexAU, published by
  Nex-AGI (github.com/nex-agi/NexAU), so product interest is possible.
- Artifacts and reproduction: the authors' repository is
  github.com/china-qijizhifeng/agentic-harness-engineering (appendix B
  reproduces its prompts); whether it runs was not checked. Zhao et al. reimplemented AHE to study evolution across task
  types, a different question from the results below.

## Evidence

### Ten rounds of evolution raised Terminal-Bench 2 from 69.7% to 77.0% on the same tasks

- Author's claim, source and locator: AHE reached 77.0% against 69.7% for
  the seed, 71.9% for Codex, 62.9% for Terminus-2, 47.2% for OpenCode, and
  68.9% and 72.3% for the prompt-level self-evolving baselines ACE and
  Training-Free GRPO started from the same seed (§4.2, table 1).
- Evidence and conditions: on the 30 hard tasks AHE scored 53.3% against
  Codex's 56.7%. One AHE campaign is reported.
- Source quality and rationale: limited; selection and report on the same
  tasks, one campaign.
- Independent reproduction: unknown.
- Applicability: partial; terminal tasks with one frontier model.
- Limitations and unknowns: the authors say step budget and timeout were
  fitted to GPT-5.4 high during evolution (Limitations).
- Relations: none.

### The frozen harness held its success rate on SWE-bench Verified with 12% fewer tokens

- Author's claim, source and locator: on SWE-bench Verified the evolved
  harness solved 75.6% against 75.2% for the seed, 74.6% for ACE and 74.2%
  for Training-Free GRPO, using 461k tokens per trial against 526k, 679k and
  582k (§4.3, table 2). It fell below the seed on scikit-learn, pydata and
  astropy (87.5% against 93.8%, 72.7% against 77.3%, 50.0% against 54.5%).
- Evidence and conditions: across five other model settings on
  Terminal-Bench 2, gains over the seed ranged from 2.3 to 10.1 points, larger
  for other model families than within GPT-5.4 (fig. 3).
- Source quality and rationale: limited; the SWE-bench success difference is
  0.4 points and no significance test is reported in the text read; the
  token reduction is the clearer result.
- Independent reproduction: unknown.
- Applicability: direct to whether evolved harness components transfer:
  here they did not lose success elsewhere, and saved tokens.
- Limitations and unknowns: the authors attribute the uneven gain across
  reasoning settings to timeouts fitted during evolution.
- Relations: none.

### Evolved tools, middleware and memory carried the gain; the evolved system prompt alone hurt

- Author's claim, source and locator: swapping one evolved component into the
  seed gave 75.3% (memory), 73.0% (tools), 71.9% (middleware) and 67.4%
  (system prompt) against 69.7% for the seed; the three positive gains sum to
  11.1 points against the full system's 7.3, so components "interact
  non-additively" (§4.4.1, table 3).
- Evidence and conditions: memory alone scored above full AHE on hard tasks (63.3%
  against 53.3%); the authors attribute the shortfall to memory, middleware
  and prompt all adding similar completion checks that spend turns on
  redundant re-checks.
- Source quality and rationale: limited; single-component swaps on the
  evolution tasks.
- Independent reproduction: unknown.
- Applicability: direct to where harness lessons should live: as code and
  memory rather than prompt text.
- Limitations and unknowns: interaction effects were not tested beyond
  single swaps.
- Relations: none.

### The evolving agent could predict what an edit would fix far better than what it would break

- Author's claim, source and locator: across nine rounds, the evolve agent's
  predicted fixes had 33.7% precision and 51.4% recall against random
  baselines of 6.5% and 10.6%; its predicted regressions had 11.8% precision
  and 11.1% recall against 5.6% and 5.4% (§4.4.2, fig. 4). "Most upcoming
  regressions go unforeseen."
- Evidence and conditions: predictions from each round's change manifest
  compared with the next round's task outcomes over the 89 tasks.
- Source quality and rationale: limited; one campaign, one model.
- Independent reproduction: unknown.
- Applicability: direct to whether a self-modifying harness can be trusted to
  judge its own edits: its regression forecasts were about twice the random
  baseline but still missed nearly nine in ten regressions.
- Limitations and unknowns: the authors list incomplete guardrails and
  long-horizon harness cleanup as open (Limitations).
- Relations: none.

## Findings

- On one benchmark with one model, a harness evolved by editing tools,
  middleware and memory scored above human-designed and prompt-only
  baselines in one campaign, with no significance test reported, and
  transferred to SWE-bench Verified without losing success while using fewer
  tokens. The evolving agent anticipated fixes but not regressions.

## Hypotheses

- Authors' hypothesis (§4.3): weaker or other-family models gain more because
  the evolved harness fixes coordination a stronger model would re-derive.
- Atlas inference: a self-modifying loop needs an outside regression check,
  because its own forecasts of harm are weak. Counterevidence would be a
  loop whose regression predictions are accurate on held-out tasks.
