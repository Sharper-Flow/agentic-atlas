+++
id = "gloaguen-2026-evaluating-agents-md"
title = "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"
source = "Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., Vechev, M. Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? arXiv:2602.11988, v3 2026-09-29. https://arxiv.org/abs/2602.11988"
kind = "preprint"
date = "2026-02-12"
topics = ["context", "information-organization", "cost-and-models"]
related = ["ganeriwal-2026-meta-precomputed-context-files"]
+++

# Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?

## Scope and currency

- Source date: v1 2026-02-12; this record uses v3, revised 2026-09-29.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendices B and C and the figure 12 image.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup). Python only.
- Stale triggers: later versions; evaluations in other languages, on
  proprietary code, or with opt-in loading.
- Topics: [Context](../TOPICS.md#context),
  [Information organization](../TOPICS.md#information-organization),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by every claim below (section 4.1).

- Agents and models: Claude Code with Sonnet-4.5; Codex with GPT-5.2 and
  GPT-5.1 mini; Qwen Code with Qwen3-30b-coder.
- Benchmarks: SWE-bench Lite (300 tasks, 11 repositories) with LLM-generated
  context files; the authors' CTXbench (138 instances, 12 repositories with
  developer-committed files), which uses generated tests. The authors report
  manually editing 25 of the 138 instances to remove over-specified tests
  (appendix C, "CTXbench instances are better specified than SWE-bench").
- Runs: one sampled completion per agent per instance and setting.
- Acceptance: a task counts as resolved when all benchmark tests pass. Human
  review and merge are not measured; a passing patch is not a reviewed or
  merged change.
- Cost: inference USD per instance (table 2). Locally hosted Qwen is priced at
  the average OpenRouter API price.
- Unknown or unreported: budgets, accepted counts as distinct from pass rates,
  human effort and the total cost of all attempts.
- Source quality: limited. The methods are described publicly and suit the
  claims: a controlled with-and-without comparison with significance tests.
  Under the [claim rubric](../docs/evidence.md#claim-rubric), the grade is
  limited because no code or data release is linked in the paper. Other
  limits: one sample per instance, and no peer review yet. Affiliations, from
  the paper's author list: three authors at ETH Zurich and two at
  LogicStar.ai, a company. Whether LogicStar has a commercial interest in this
  result was not assessed.
- Artifacts and reproduction: no code or data release is linked in the HTML
  full text (checked 2026-12-15); independent reproduction unknown.

## Evidence

### Context files did not significantly improve task success in the main comparison

- Author's claim, source and locator: context files "generally" do not improve
  task success (abstract). Against no file, LLM-generated files changed
  success by about −0.5 points on SWE-bench Lite and −2 on CTXbench on average,
  and developer-written files by about +2.4 on CTXbench; none of these was
  significant (section 4.2, table 3). Developer-written files did better than
  LLM-generated ones (p = 0.038, table 3).
- Evidence and conditions: [evaluation setup](#evaluation-setup), with each
  repository's other documentation left in place. The developer-file average
  hides a decline for Claude Code with Sonnet-4.5, from 73.2% to 70.3%
  (table 5).
- Source quality and rationale: limited, as in the
  [evaluation setup](#evaluation-setup); the averages are small relative to
  the reported spread.
- Independent reproduction: unknown.
- Applicability: direct for these agents on Python repositories with their
  usual documentation; partial elsewhere.
- Limitations and unknowns: Python only; the authors suggest models' prior
  knowledge of Python tooling may offset the files' value, as a hypothesis
  (section 5). Only task resolution is measured.
- Relations: none.

### Generated files improved success when other documentation was removed

- Author's claim, source and locator: after generating the context files, the
  authors deleted the repositories' other documentation (Markdown files,
  example code and `docs/` contents) and re-ran CTXbench. The authors write
  that LLM-generated files then "consistently improve performance by 2.7% on
  average" and outperformed developer-written files (appendix B, figure 12).
  The authors suggest generated files mostly duplicate existing documentation.
- Unit of the 2.7%: not stated in the text. Read from the figure 12 bars
  (approximate, not reported values), success with generated files against no
  file is about 70.3% against 65.9% for GPT-5.2, about equal near 50% for
  GPT-5.1 mini, and about 47.1% against 46.4% for Qwen3-30b-coder. That is an
  average of about 1.7 percentage points, or about 2.7% as a mean relative
  change, so the reported figure appears to be a relative change. It should
  not be compared directly with the point differences in the
  [main comparison](#context-files-did-not-significantly-improve-task-success-in-the-main-comparison).
  The bars also show no visible change for GPT-5.1 mini, and the error bars
  overlap for every model.
- Evidence and conditions: [evaluation setup](#evaluation-setup), except that
  Claude Code was excluded for cost reasons: three agents, CTXbench only.
- Source quality and rationale: limited, as in the
  [evaluation setup](#evaluation-setup); weaker than the main comparison, as an
  appendix experiment with no significance test reported in the text.
- Independent reproduction: unknown.
- Applicability: evidence about information redundancy. It does not show that
  opt-in loading or private repositories cause better results, and it does
  not report accepted results per dollar.
- Limitations and unknowns: three of the four agents; CTXbench only.
- Relations: none.

### Success did not differ consistently before and after model knowledge cutoffs

- Author's claim, source and locator: the authors split CTXbench instances by
  whether each pull request predates the model's knowledge cutoff. Pre-cutoff
  instances were 17% for Sonnet-4.5, 40% for GPT-5.2 and 12% for GPT-5.1 mini
  and Qwen3-30b-coder. They report "no significant or consistent difference
  between pre- and post-cutoff instance success rates" across the no-file,
  generated-file and developer-file settings, and conclude that contamination
  does not affect their conclusions (appendix B, "Contamination does not
  influence our results", figure 14).
- Evidence and conditions: [evaluation setup](#evaluation-setup), CTXbench
  only.
- Source quality and rationale: limited, as in the
  [evaluation setup](#evaluation-setup); the pre-cutoff subsets are small for
  three of the four models.
- Independent reproduction: unknown.
- Applicability: issue timing is a proxy for whether a model could have seen
  the fix. It does not measure how familiar a model is with a repository, so
  it neither confirms nor rules out Meta's familiarity hypothesis.
- Limitations and unknowns: the test statistics are not given in the text
  read; repository familiarity from earlier code remains unmeasured.
- Relations: qualifies
  [Meta's authors argue a contrary evaluation reflects models already knowing public code](ganeriwal-2026-meta-precomputed-context-files.md#metas-authors-argue-a-contrary-evaluation-reflects-models-already-knowing-public-code)
  — appendix B, figure 14; a contamination check on issue dates found no
  consistent difference, but it tests a proxy, not repository familiarity.

### Context files raised inference cost per instance

- Author's claim, source and locator: context files raise inference cost by
  "over 20%" on average (abstract). LLM-generated files raised cost in every
  setting, by about 20% on SWE-bench Lite and 23% on CTXbench on average;
  developer-written files by at most 19%, adding about 3.3 steps on average
  (section 4.2, table 2). Units are inference USD per instance.
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited, as in the [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: per-instance inference cost, not cost per accepted result.
- Limitations and unknowns: total cost of all attempts and human effort are
  not reported.
- Relations: none. The comparison with
  [Meta's report of fewer tool calls and tokens](ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)
  is kept in the
  [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md#agreement-and-conflict),
  because the units, files and conditions differ.

### Agents follow context-file instructions, but overviews do not speed up finding files

- Author's claim, source and locator: agents follow the files' instructions,
  for example using a tool far more often when the file mentions it;
  repository overviews, present in 8 of 12 developer files, did not speed up
  discovery of the files a fix touched (section 4.3). The authors conclude
  that files are most useful for non-standard practices.
- Evidence and conditions: tool-use and navigation traces from the runs in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited, as in the [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: Python repositories with their usual documentation.
- Limitations and unknowns: behaviour traces, not outcomes.
- Relations: none.

## Findings

With documentation in place, context files on public Python repositories cost
more per instance and did not significantly improve success. With other
documentation removed, generated files improved average success on CTXbench
for three agents, by about 2.7% (apparently a relative change), with no
significance test reported. Interpretation, not a source claim: the evidence
points to whether a file adds otherwise unavailable information.
