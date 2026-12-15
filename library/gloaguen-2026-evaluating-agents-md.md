+++
id = "gloaguen-2026-evaluating-agents-md"
title = "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"
source = "Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., Vechev, M. Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? arXiv:2602.11988, v3 2026-09-29. https://arxiv.org/abs/2602.11988"
kind = "preprint"
date = "2026-02-12"
topics = ["context", "information-organization", "cost-and-models"]
related = ["ganeriwal-2026-meta-precomputed-context-files", "houck-2026-cafes-context-quality"]
+++

# Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?

## Scope and currency

- Source date: v1 2026-02-12; this record uses v3, revised 2026-09-29.
- Last checked: 2026-12-15, abstract page and HTML full text up to the
  appendices.
- Version, model, harness, task and environment: Claude Code with Sonnet-4.5;
  Codex with GPT-5.2 and GPT-5.1 mini; Qwen Code with Qwen3-30b-coder.
  SWE-bench Lite (300 tasks, 11 repositories) with LLM-generated context
  files, and the authors' CTXbench (138 instances, 12 repositories) with
  developer-committed files. Python only.
- Stale triggers: later versions; evaluations in other languages or on
  proprietary code.
- Topics: [Context](../TOPICS.md#context),
  [Information organization](../TOPICS.md#information-organization),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Context files did not significantly improve task success

- Author's claim, source and locator: context files "generally" do not improve
  task success (abstract). LLM-generated files changed success by about −0.5
  points on SWE-bench Lite and −2 on CTXbench on average; developer-written
  files by about +2.4; none of these differences against no file was
  significant (section 4.2, table 3). Developer-written files did better than
  LLM-generated ones (p = 0.038, table 3).
- Evidence and conditions: the same agents and tasks with and without context
  files, across four agent and model pairs.
- Source quality and rationale: moderate; a controlled comparison with
  significance tests, not yet peer-reviewed.
- Independent reproduction: unknown; code and data availability was not
  confirmed in the text read.
- Applicability: direct for coding agents on Python repositories; partial
  elsewhere.
- Limitations and unknowns: Python only, where models' prior knowledge of
  popular repositories may offset the files' value; only task resolution is
  measured (section 5).
- If an evaluation: target is the combined system; acceptance is passing the
  benchmark tests; human review and merge are not measured.
- Relations: qualifies
  [Meta's 40% cost reduction](ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-in-preliminary-tests)
  — measures success, which Meta does not report, on different code; the two
  do not measure the same outcome, so they are not a contradiction.

### Context files raised cost

- Author's claim, source and locator: context files raise inference cost by
  "over 20%" on average (abstract); LLM-generated files increased steps and
  cost in every setting, and developer-written files added about 3.3 steps on
  average (section 4.2, table 2).
- Evidence and conditions: as above.
- Source quality and rationale: moderate, as above.
- Independent reproduction: unknown.
- Applicability: as above.
- Limitations and unknowns: cost per accepted result is not reported directly.
- Relations: none.

### Agents follow context-file instructions, but overviews do not speed up finding files

- Author's claim, source and locator: agents follow the files' instructions,
  for example using a tool mentioned in the file far more often; repository
  overviews, present in 8 of 12 developer files, did not speed up discovery of
  the files a fix touched (section 4.3). The authors conclude that files are
  useful mainly for non-standard practices.
- Evidence and conditions: tool-use and navigation traces from the runs above.
- Source quality and rationale: moderate.
- Independent reproduction: unknown.
- Applicability: as above.
- Limitations and unknowns: as above.
- Relations: none.

## Findings

On public Python repositories, always-loaded context files cost more and did
not significantly improve success; their instructions were followed.
