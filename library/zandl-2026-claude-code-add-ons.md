+++
id = "zandl-2026-claude-code-add-ons"
title = "Add-ons that promise to make Claude Code cheaper: I measured them on 84 runs"
source = "Zandl, P. Add-ons that promise to make Claude Code cheaper: I measured them on 84 runs. Vibecoding.cz, 2026-10-20. https://www.vibecoding.cz/en/add-ons-that-promise-cheaper-claude-code-measured-on-84-runs/"
kind = "practitioner experiment"
date = "2026-10-20"
topics = ["cost-and-models", "context"]
related = ["weinberger-2026-token-reduction-not-cost-reduction", "shiryaev-2026-ponytail-claude-code", "shiryaev-2026-rtk-claude-code", "shiryaev-2026-caveman-claude-code"]
+++

# Claude Code cost add-ons measured on 84 runs

## Scope and currency

- Source date: 2026-10-20; the author measured on 2026-10-19 and 2026-10-20.
- Last checked: 2026-12-24, the English article and the public
  [harness, data and Czech report](https://github.com/tangero/prompt-compresor-benchmark/tree/b88b9e8301474c7c880254d52262699fc939ec5c)
  at commit `b88b9e8`. The article and report describe one study.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: new add-on versions, prices or cache rules, another model,
  or work whose large outputs the agent cannot filter.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Context](../TOPICS.md#context).

## Evaluation setup

Shared by the claims below (article; `REPORT.md`, sections "Metodika" and
"Omezení").

- Evaluation target: the combined system, Claude Code 2.1.303 with Sonnet 5.5
  at medium effort, non-interactive, with one add-on or none.
- Arms: no add-on; Caveman 4.0.1 (terse replies only; its input-shortening
  and model-picking features were not active); Ponytail 5.3.2 (write less
  code); RTK 1.0.1 (shortens shell output); Context Mode 1.0.169 (tools that
  keep large outputs out of context); Headroom 0.41.0 (compressing proxy,
  limited to lossless compression because the runs used a subscription).
- Tasks: four from one private TypeScript monorepo: a short bug fix, a
  refactoring, a new feature and a data-extraction fix over about 40 MB of
  files.
- Runs: 72 in the main test (four tasks, six arms, three runs each) and 12 in
  a separate `CLAUDE.md` size test, run after the main test rather than mixed
  with it. The report, not the article, also says that 34 earlier data-task
  runs were discarded because two runners had interfered with each other.
- Cost measure: "cold price", a list-price cost recalculated as if each run
  began with an empty cache. It is a model, not a bill. Changes compare the
  median of three runs with the no-add-on median.
- Acceptance: hidden tests, plus blinded review by one other model. No human
  acceptance or merge.
- Source quality: limited. Random order within each set, pinned versions,
  checks that each add-on was active, hidden tests and public run data are
  strengths. Limits: three runs per cell, one project, one model and a cost
  correction adopted during the analysis, once the unadjusted costs proved
  distorted. With three runs against three, the report notes that no single
  cell can reach p below 0.1. The hidden test
  for the data task was revised after its first runs, and all its results were
  rechecked with the final test.
- Interests: the author trains teams in Claude Code; no interest in an add-on
  is stated.
- Artifacts and reproduction: the task repository and transcripts are not
  public, so the runs cannot be repeated as they were. On 2026-12-24 Atlas
  recomputed medians from the published `analysis/out/runs.csv` with separate
  code; the per-task cold-price changes and hidden-test counts matched the
  report. This checks the arithmetic, not the experiment. Independent
  reproduction: unknown.

## Evidence

### Four of five add-ons left average cost about where it was

- Author's claim, source and locator: averaged over the four tasks, cold price
  changed by +5% with Caveman, −4% with RTK, −1% with Context Mode and −2%
  with Headroom (article, "Promises versus measurements").
- Evidence and conditions: per-task changes ran from −17% to +24%. The author
  does not distinguish them from noise. See
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown for this study; other tests of these
  tools appear under relations.
- Applicability: work where the agent filters its own output. On the data task
  at most 60,000 characters of the 40 MB entered context, so output-shortening
  tools had little to shorten. The author did not test output that an agent
  cannot filter, such as browser snapshots or crash dumps.
- Limitations and unknowns: "did not change" means no difference this small
  test could detect, not equal cost. The result depends on the correction:
  without it, the average changes were +17.3% for RTK, +38.2% for Context Mode
  and +18.0% for Headroom (`REPORT.md`, "Souhrn přes úlohy").
- Relations: supports
  [JetBrains's RTK result](shiryaev-2026-rtk-claude-code.md#rtk-did-not-lower-cost-at-either-effort-level)
  — neither found a clear saving; versions, model and tasks differ. Qualifies
  [Weinberger and Hozez's Headroom result](weinberger-2026-token-reduction-not-cost-reduction.md#the-most-aggressive-compression-cut-tool-output-38-and-raised-billed-cost-68)
  — they billed a 48.4% increase with Headroom 0.27.0; this is a later version,
  in lossless mode, under a modelled price.

### Ponytail cost less on three of four tasks

- Author's claim, source and locator: cold price fell by 18% on the
  refactoring, 21% on the feature and 38% on the data task, and by about 2% on
  the short fix (article; `REPORT.md`, "Úloha × konfigurace").
- Evidence and conditions: the agent wrote 21% to 62% fewer changed lines of
  code. In the published runs, the three-run cost ranges do not overlap on the
  refactoring and data tasks and do overlap on the feature.
- Source quality and rationale: limited; a repeated direction with a plausible
  mechanism, not a precise size.
- Independent reproduction: a separate test found a smaller saving; see
  relations.
- Applicability: tasks that produce much new code.
- Limitations and unknowns: all twelve runs passed hidden tests, but review
  reported a fault in one data-task run that the tests missed: adjacent
  definition sections were skipped. The author did not confirm it by running
  the result.
- Relations: supports
  [JetBrains's Ponytail result](shiryaev-2026-ponytail-claude-code.md#ponytail-lowered-the-typical-task-cost-by-about-10)
  — a different team, model version, add-on version and task set, also finding
  a saving.

### Most vendor promises measured something other than the bill

- Author's claim, source and locator: the promises of 20% to 98% count
  different things, such as reply tokens, shell output or data kept out of
  context, while most of the measured cost was cache writes (45% to 76%) and
  reads (10% to 29%) (article, "What you pay for in Claude Code").
- Evidence and conditions: the add-on READMEs at the tested commits, read
  2026-12-24, support the distinction and qualify two of the article's
  comparisons:

  | Add-on | README statement at the tested version | Measured cold price |
  |---|---|---|
  | [Caveman](https://github.com/JuliusBrussee/caveman/blob/d262ab3882952a59312ff3537cd86d894523c5ab/README.md) | One example reply, 63 to 20 tokens; also 3% shorter at the median than "Be concise", measured on version 3.1.0 rules; cites a paper for costs 1.4 to 2.4 times lower with this style | +5% |
  | [Ponytail](https://github.com/DietrichGebert/ponytail/blob/16352ac229eb08a9598dcae48fe9f2b342567d86/README.md) | −26% cost on 39 tasks with Opus 5.5 | −20% |
  | [RTK](https://github.com/rtk-ai/rtk/blob/4ef8730cf3a0dea11c8d64a9b90bc0616fe52100/README.md) | Shell output up to 90% smaller, "not the same as cutting your bill by the same amount" | −4% |
  | [Context Mode](https://github.com/mksglu/context-mode/blob/589d8214d56740a28b5f7bf63167743d586b0b40/README.md) | 98% less data in context (315 KB to 5.4 KB) | −1% |
  | [Headroom](https://github.com/chopratejas/headroom/blob/76133cff59b71284399bf760c5578dc373c97231/README.md) | 21% to 57% fewer tokens in four example workloads | −2% |

- Source quality and rationale: limited; the vendor figures are vendor
  measurements that Atlas did not check.
- Independent reproduction: unknown.
- Applicability: only Ponytail's README gives the vendor's own cost figure for
  the feature tested here. Caveman's cost figure for terse replies comes from
  [another paper](https://arxiv.org/abs/2606.24083), which Atlas did not read;
  its "54% cheaper" is for the model-picking feature.
- Limitations and unknowns: the article says Caveman "promises around 68%
  fewer output tokens". That figure matches the README's single 63-to-20-token
  example, not a benchmark. RTK's README already disclaims an equal cut in the
  bill, so the result does not contradict it.
- Relations: supports
  [Weinberger and Hozez's cost breakdown](weinberger-2026-token-reduction-not-cost-reduction.md#prompt-cache-writes-and-reads-were-about-80-of-the-billed-cost)
  — cache traffic dominated in both; shares vary by task.

### Two add-ons' own savings counters did not match measured cost

- Author's claim, source and locator: on the data task RTK credited itself
  with 5,600 to 11,000 tokens saved per run while cost was 5% higher; Headroom
  credited itself with 6.5% to 26% of cost against a measured average of −2%
  (article, "What each add-on actually did").
- Evidence and conditions: tool output in context did not shrink with RTK on
  that task (115,000 characters against 107,000 without it).
- Source quality and rationale: limited; the counters and costs come from the
  same runs, but the cost differences are within noise.
- Independent reproduction: JetBrains reports the same mismatch for RTK; see
  relations.
- Applicability: evaluating any add-on that reports its own savings.
- Limitations and unknowns: whether the counters are accurate for the
  quantity they define was not tested.
- Relations: supports
  [JetBrains on RTK's counter](shiryaev-2026-rtk-claude-code.md#rtks-counter-reported-large-savings-while-measured-cost-rose)
  — a different version and task set.

### An installed tool server was never called but lengthened every session

- Author's claim, source and locator: the agent made no calls to Context
  Mode's tools in twelve runs, including the 40 MB task, while the add-on
  added about 14,500 tokens to each session's start (article, "What each
  add-on actually did").
- Evidence and conditions: installation was verified, and on three tasks a
  hook suggested the tools 8 to 24 times per run. The author's explanation,
  that the model prefers the built-in tools it was trained with, is untested.
- Source quality and rationale: limited; a direct count in one setting.
- Independent reproduction: unknown.
- Applicability: optional tools that duplicate built-in ones.
- Limitations and unknowns: cost was 24% higher on the short fix and 4% to 17%
  lower on the others, which the author cannot separate from noise.
- Relations: none.

### A shorter instruction file cut the cost of a short task, and the article omits a failed counterpart

- Author's claim, source and locator: replacing a 67 KB `CLAUDE.md` with a
  7 KB one lowered the short fix's cold price by about a third, from $0.36 to
  $0.24 (article, "The savings sitting in your own CLAUDE.md").
- Evidence and conditions: three runs each, compared with the main test's
  runs without an add-on. In the opposite direction, the
  67 KB file changed the refactoring by +9% and the feature by +1%. The report
  adds a fourth comparison that the article does not mention: on the data task
  the 67 KB file cost 18% less, but only one of three runs passed the hidden
  tests, against three of three with the 7 KB file.
- Source quality and rationale: limited; one short task supports the saving.
- Independent reproduction: unknown.
- Applicability: short sessions, where writing the starting context is most of
  the cost.
- Limitations and unknowns: the files differ in content as well as size; only
  the shorter one asks for documentation. The report did not investigate the
  two failures, so they do not show that a long file lowers correctness. The
  size of the saving depends on the cache correction: without it, Atlas's
  recomputation gives 11% on the short fix.
- Relations: none.

## Findings

In this small test, only the add-on that made the agent write less code
lowered modelled cost repeatedly. Tools that shortened replies or outputs, or
that kept data out of context, showed no detectable average saving. Their own
counters and their advertised percentages described other quantities.
