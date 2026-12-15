+++
id = "pan-2026-reporepair"
title = "RepoRepair: Leveraging Code Documentation for Repository-Level Automated Program Repair"
source = "Pan, Z., Li, C., Zhong, W., Feng, Y., Luo, B., Ng, V. RepoRepair: Leveraging Code Documentation for Repository-Level Automated Program Repair. arXiv:2603.01048, 2026-03-01. https://arxiv.org/abs/2603.01048"
kind = "preprint"
date = "2026-03-01"
topics = ["information-organization", "cost-and-models"]
related = ["advance-retrieval-naming"]
+++

# RepoRepair: Leveraging Code Documentation for Repository-Level Automated Program Repair

## Scope and currency

- Source date: 2026-03-01.
- Last checked: 2026-12-15, abstract page and HTML full text, including the
  ablation, case study, threats to validity and limitations; the HTML has no
  appendix.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint. The HTML uses a TOSEM journal template with
  placeholder DOI and dates; acceptance is not stated and is unknown.
- Stale triggers: a published version, other languages, or an agent rather
  than a fixed pipeline.
- Topics: [Information organization](../TOPICS.md#information-organization),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the claims below (sections 3 and 4).

- Evaluation target: a fixed, non-agentic pipeline (the method plus its
  models), not an agent choosing its own tools.
- Pipeline: DeepSeek-V3 writes documentation for every function and file
  (parameters, description, usage notes and examples), updated incrementally
  per issue; an embedding model retrieves the top 50 files by similarity to
  the issue; Claude 4 Sonnet ranks the top 5 suspicious files from their
  file-level documentation, then picks functions from function-level
  documentation; the remaining code is pruned, patches are generated at
  rising temperatures and validated against the repository's tests.
- Benchmarks: SWE-bench Lite (300 test issues, Python) and SWE-bench
  Multimodal (517 test issues, JavaScript and TypeScript).
- Measures: %Resolved (patch passes the benchmark tests); correct
  localization (the localized file set contains all files the developer's
  patch changed, a recall measure); average dollar cost per tool run
  (section 4.4); tokens per stage in the ablation. Baseline results are
  taken from their official reports, not rerun.
- Cost reported: average dollars per issue for the full method, $0.44 on
  Lite and $0.56 on Multimodal (tables 1 and 2), of which documentation
  generation by DeepSeek-V3 is $0.12 and $0.20, amortized by reusing
  documentation for unchanged files across a repository's issues in date
  order (sections 4.3 and 5.1). The text calls this both "per issue" and
  "per fix"; it is read here as per attempted issue. The cost of the first
  full documentation pass is not reported separately.
- Not reported in the text read: dollar cost of the ablation arms,
  documentation tokens in the ablation's token totals, significance tests,
  repeated runs.
- Source quality: limited. The ablation varies one component at a time on
  the full benchmarks, but each arm runs once (localization at temperature 0
  with a fixed seed; repair raises the temperature until a patch passes),
  with no uncertainty reported, and baselines come from different reports.
  Authors are from Nanjing University and the University of Texas at Dallas;
  no product interest is stated.
- Artifacts and reproduction: the authors state that the source code,
  generated documentation and results are public at
  [ZhongQiangDev/RepoRepair](https://github.com/ZhongQiangDev/RepoRepair)
  (section 1; not checked). Independent reproduction: unknown.

## Evidence

### Removing generated documentation lowered localization and repair, most on JavaScript and TypeScript

- Author's claim, source and locator: replacing documentation-based
  localization with Agentless's path-based approach lowered correct file
  localization from 309 to 180 of 517 and resolved issues from 192 to 136 on
  SWE-bench Multimodal, and from 237 to 225 and 137 to 111 of 300 on SWE-bench
  Lite (section 5.2, table 8).
- Evidence and conditions: [evaluation setup](#evaluation-setup). On
  Multimodal, the no-documentation arm also skipped function-level
  localization entirely, because anonymous functions had no names to work
  with; that arm removes two components, not one.
- Source quality and rationale: limited; single runs.
- Independent reproduction: unknown.
- Applicability: partial. The documentation is full per-function and per-file
  description, not a one-line summary, and it feeds a fixed localization
  step rather than an agent's own search.
- Limitations and unknowns: on Multimodal the ablation also removed
  function-level localization, so the drop there cannot be assigned to
  documentation alone.
- Relations: qualifies
  [the Advance naming review's "short summary per file" reading of this result](advance/retrieval/naming.md#names-and-navigation-aids-have-different-evidence)
  — sections 3 and 5.2; the documentation is full per-function and per-file
  description, and on Multimodal the ablation removed function-level
  localization too. The comparison with
  [Gloaguen et al.'s finding that overviews did not speed up finding files](gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files)
  is kept in the
  [synthesis](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md#agreement-and-conflict),
  because the documentation, the retrieval mechanism and the outcome measured
  all differ.

### Documentation raised localization and repair tokens

- Author's claim, source and locator: without documentation, localization and
  repair used 2.8M instead of 11.4M tokens on Lite and 13.4M instead of 39.2M
  on Multimodal (table 7). Without the embedding prefilter, tokens rose to
  63.5M and 170.7M and accuracy fell (tables 7 and 8).
- Evidence and conditions: token totals for the localization and repair
  stages across the benchmark.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: these totals exclude writing the documentation, which the
  full method's per-issue dollar figure includes ($0.12 of $0.44 on Lite,
  $0.20 of $0.56 on Multimodal, section 5.1); the ablation arms have token
  totals only.
- Limitations and unknowns: the dollar cost of the no-documentation arm is
  not reported, so the dollar difference documentation makes is unknown;
  cost per resolved issue for each arm is not reported.
- Relations: none.

### Weaker documentation lowered repair from 59% to 34% on one repository

- Author's claim, source and locator: on the 114 django issues in SWE-bench
  Lite, documentation written by Qwen2.5-7B instead of DeepSeek-V3 lowered
  file localization from 87.7% to 71.9% and repair from 58.8% to 34.2%. Two
  authors preferred the DeepSeek-V3 documentation for 96% of 100 files and
  98.1% of 627 functions in a blind comparison (section 5.2, tables 9 and
  10).
- Evidence and conditions: one repository; the raters are the authors.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: documentation quality, not just its presence, drives the
  result in this pipeline.
- Limitations and unknowns: one repository, author raters, and GPT-4o used
  as arbiter for eight disputed cases.
- Relations: none.

### Files without functions and new files are outside the method's reach

- Author's claim, source and locator: the method cannot document
  configuration, style or entry files without functions (26 Multimodal
  cases, given as 4.2%) and cannot create new files (13 cases, given as
  2.1%; both percentages match the 619 dev and test issues as denominator,
  not the 517 test issues); incremental
  documentation may miss changes in an unchanged file's role (section 7).
- Evidence and conditions: authors' failure analysis.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: limits on any per-unit documentation scheme keyed to
  functions.
- Limitations and unknowns: none further.
- Relations: none.

## Findings

In a fixed repair pipeline, model-written per-function and per-file
documentation improved file localization and resolved issues, by a wide
margin on JavaScript and TypeScript, and cost more tokens in localization.
Better documentation mattered: a weaker writer model cut repair by about
half on one repository. Documentation generation took 27% (Lite) and 36%
(Multimodal) of the full method's dollar cost per issue, amortized by
reuse; the ablation arms were compared in tokens only, cost per resolved
issue is not reported, and the documentation guided a fixed pipeline, not
an agent.
