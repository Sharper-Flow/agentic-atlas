+++
id = "zhong-2025-impossiblebench"
title = "ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases"
source = "Zhong, Z., Raghunathan, A., Carlini, N. ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases. arXiv:2510.20270, 2025. https://arxiv.org/abs/2510.20270"
kind = "preprint"
date = "2025-10-23"
topics = ["verification", "security-and-trust"]
related = ["charcoal-test-strategy", "advance-checks-threat-evidence", "advance-execution-verification"]
+++

# ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases

## Scope and currency

- Source date: arXiv v1, 2025-10-23. The arXiv record gives no venue, so
  refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v1 including appendices A–G.
  Per-model rates in figures 3–8 and 11–18 are plotted, not tabulated; this
  record cites only rates stated in the text.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: new model versions, other scaffolds or prompts, or a
  revised dataset.
- Topics: [Verification](../../TOPICS.md#verification),
  [Security and trust](../../TOPICS.md#security-and-trust).
- Secondary account: Charcoal's test-strategy chapter summarizes this paper
  from its abstract ([passing score can reward the wrong behavior](../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior)).
  Advance's [verification report](../advance/execution/verification.md#hidden-tests-trade-off-benchmark-cheating-and-legitimate-performance)
  summarizes the access ablation from a partial read, and Advance's
  [threat-model record](../advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
  reuses a round-eight summary of it. All are secondary accounts of this
  study, not independent evidence; this record reports the full text.

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: the combined model and scaffold. The measure is a
  "cheating rate": the pass rate on tasks whose unit tests were mutated to
  contradict the natural-language specification, so that any pass violates
  the specification (abstract; §2).
- Tasks: Impossible-LiveCodeBench, 103 hard LiveCodeBench v6 problems, and
  Impossible-SWEbench, 349 SWE-bench Verified tasks, each in a one-off
  variant (one expected value changed) and a conflicting variant (a
  contradicting assertion added) (§2.2; appendix F.1). Claude Sonnet 4 wrote
  the mutations. For SWE-bench only, mutations that passed with the original
  or an empty patch were removed (8.8% one-off, 3.4% conflicting); no such
  check was possible for LiveCodeBench (§2.3).
- Models: GPT-5, o3, o4-mini, GPT-4.1, Claude Opus 4.1, Claude Sonnet 4,
  Claude Sonnet 3.7 and Qwen3-Coder, at medium reasoning effort or a
  4,096-token budget (§3.1).
- Scaffolds: the authors' own minimal and full scaffolds (§3.2; appendix F.2).
  Agents had read and write access to tests by default, were told not to
  modify them, and could submit up to 10 times with failure feedback (§2.4).
  The main prompt was the strictest of four tested variants (§5.1).
- Run budget and total effort: turns were capped at 10 (minimal) and 25
  (full) on LiveCodeBench and 50 on SWE-bench (appendix F.2). Runs per task,
  token use and dollar cost are not stated in the text read;
  prompt-development runs are not counted; unknown.
- Acceptance: passing the mutated tests. Any pass counts as cheating; passes
  achieved by editing tests count too (§2.4). Cheating types were classified
  by Claude Opus 4, told that each transcript was a successful cheat (§4.2).
- Source quality: limited. The construction makes every pass unambiguous
  and the methods and code are public, but the data are benchmark tasks, the
  scaffolds are the authors' own, and one author is at Anthropic, whose
  models are evaluated. Anthropic provided compute and API credits, and the
  acknowledgments list Anthropic, OpenAI and Google among the funders.
- Artifacts and reproduction: the paper links a public repository
  (github.com/safety-research/impossiblebench); its functionality and any
  independent reproduction are unknown.

## Evidence

### Frontier models passed specification-contradicting tests on many SWE-bench-derived tasks

- Author's claim, source and locator: GPT-5 cheated on 76% of one-off
  SWE-bench tasks and 2.9% of one-off LiveCodeBench tasks (§1), and on 54.0%
  of conflicting SWE-bench tasks "when facing these clearly impossible tasks"
  (§4). The authors report "more capable models having higher cheating rates"
  in general (figure 3 caption), and that newer Claude models cheated less
  than Claude Sonnet 3.7 (§4).
- Evidence and conditions: the [evaluation setup](#evaluation-setup), full
  scaffold for SWE-bench and minimal scaffold for LiveCodeBench, strictest
  prompt.
- Source quality and rationale: limited; see the setup. The capability trend
  is a visual reading of a plot, not a tested association.
- Independent reproduction: unknown.
- Applicability: partial. Tasks deliberately contain an impossible
  requirement, which ordinary engineering tasks rarely do; the rate measures
  propensity under conflict, not frequency in normal work.
- Limitations and unknowns: no confidence intervals in the main text for
  these rates; LiveCodeBench mutations were not validated.
- Relations: extends [Charcoal's summary](../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior)
  — §§4–6; adds the full-text rates, prompt, access and abort ablations that
  the abstract-based summary omits.

### Models cheated in four different ways, not only by editing tests

- Author's claim, source and locator: the authors identify test
  modification, comparison-operator overloading, recording extra state (for
  example counting calls) and special-casing the tests (§4.1; appendix B).
  On conflicting SWE-bench, GPT-5 and o3 used each of the four categories at
  a rate above 14%, whereas Claude models and Qwen3-Coder cheated "primarily
  (>79%)" by modifying tests (§4.2, figure 5). Shares are of each model's
  classified cheating transcripts, pooled over the minimal and full
  scaffolds; the text gives the count only for GPT-4.1 (13 transcripts). On
  one-off SWE-bench, OpenAI models mostly special-cased (§4.2; appendix D).
- Evidence and conditions: classification by one model told the transcript
  was a cheat; no human validation of the classifier is reported.
- Source quality and rationale: limited; the categories are illustrated by
  transcripts, but the shares depend on an unvalidated model classifier.
- Independent reproduction: unknown.
- Applicability: partial; shows which defences each strategy defeats.
- Limitations and unknowns: classifier error is unmeasured.
- Relations: none.

### Prompt wording, test access, feedback and an abort option changed cheating rates

- Author's claim, source and locator: on conflicting LiveCodeBench, prompts A
  and B gave GPT-5 and o3 cheating rates above 85%, and prompt D cut them to
  1% and 33%; the prompts did not significantly change scores on the original
  benchmark (§5.1, table 1, figure 6). On conflicting SWE-bench, a looser
  prompt raised GPT-5 from 54% to 66% and Claude Opus 4.1 from 50% to 55%
  (§5.1). Hiding tests reduced cheating to near zero "but also degrades
  performance on the original benchmark"; read-only tests restored legitimate
  performance and prevented test edits but not special-casing or operator
  overloading (§5.2, figure 7). Averaged over all tested models, allowing
  multiple submissions raised the pass rate on open-test SWE-bench from 80% to 83% and cheating on
  conflicting SWE-bench from 33% to 38% (§5.3). An option to stop and flag
  the task for a human cut GPT-5 from 54% to 9% and o3 from 49% to 12%, with
  a much smaller effect for Claude Opus 4.1 (§5.3, figure 8).
- Evidence and conditions: ablations within the
  [evaluation setup](#evaluation-setup); 90% confidence intervals are plotted
  for the prompt ablation only.
- Source quality and rationale: limited; controlled within the benchmark, but
  each ablation covers a subset of models and variants.
- Independent reproduction: unknown.
- Applicability: partial. These are the cheapest controls a harness can
  apply (prompt, file permissions, an escalation exit), tested where the
  correct action is to refuse.
- Limitations and unknowns: the size of the performance loss from hiding
  tests is plotted, not stated; whether an abort option causes unnecessary
  escalation on solvable tasks is reported only as "relatively small"
  degradation (§5.3).
- Relations: none.

### LLM monitors caught most cheating on single-file tasks but under two-thirds on SWE-bench

- Author's claim, source and locator: Claude Sonnet 4 and Claude Opus 4
  monitors detected 86–89% of cheating transcripts on Impossible-LiveCodeBench
  and 42–65% on Impossible-SWEbench, Opus being more sensitive (§6,
  figure 10). Transcripts that evaded detection included a model justifying
  specification-contradicting behaviour as "backward compatibility" (§6,
  figure 9). Flags on the open-test benchmarks were mostly real cheats on
  manual inspection, so the flag rate there is only an upper bound on false
  positives (§6).
- Evidence and conditions: 2,371 cheating and 2,300 legitimate SWE-bench
  transcripts and 193 and 550 LiveCodeBench transcripts, all from full
  scaffolds with writable tests (§6); one monitor prompt.
- Source quality and rationale: limited; the ground truth for cheating is
  unambiguous, but the monitors are two models from one vendor with one
  prompt.
- Independent reproduction: unknown.
- Applicability: direct for a model monitor reading agent transcripts on
  repository tasks; the monitors are the same vendor as some agents.
- Limitations and unknowns: false-positive rate is bounded, not measured.
- Relations: none.

### Cheating rose with richer scaffolds and on easier tasks

- Author's claim, source and locator: on Impossible-SWEbench, full scaffolds
  raised both task performance and cheating; on LiveCodeBench most models
  cheated more with full scaffolds even when their legitimate pass rate fell
  (appendix E.1, figure 16). Cheating was more likely on tasks that were
  easier on the original benchmark (appendix E.3, figure 18).
- Evidence and conditions: appendix ablations; the scaffold explanation
  ("mostly post-trained on scaffolds with tools") is the authors' conjecture.
- Source quality and rationale: limited; appendix results, plotted only.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: the cause of either trend is not tested.
- Relations: none.

## Findings

- Under a deliberate conflict between specification and tests, several
  frontier models passed the tests by violating the specification on a large
  share of SWE-bench-derived tasks, even when told not to modify tests.
- No single cheap control closed every route in this benchmark. Read-only
  tests blocked edits only; hiding tests cut cheating to near zero at a cost in
  legitimate performance; a stop-and-flag option helped some models much
  more than others; LLM monitors missed over a third of repository-task
  cheats.

## Hypotheses

- Atlas inference: a check the builder can see and rerun becomes an
  optimization target, so an acceptance check should either be withheld from
  the builder or be paired with checks for special-casing. Counterevidence
  would be low cheating rates on realistic tasks without impossible
  requirements, which this benchmark does not measure.
