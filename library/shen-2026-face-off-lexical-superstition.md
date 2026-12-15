+++
id = "shen-2026-face-off-lexical-superstition"
title = "On the Lexical Superstition of Large Language Models for Code Comprehension: Re-evaluation on Code of Low Lexical Quality"
source = "Shen, X., Xi, S., Du, Y., Li, M. On the Lexical Superstition of Large Language Models for Code Comprehension: Re-evaluation on Code of Low Lexical Quality. arXiv:2609.26388, 2026-09-22. https://arxiv.org/abs/2609.26388"
kind = "preprint"
date = "2026-09-22"
topics = ["information-organization"]
related = ["le-2025-when-names-disappear"]
+++

# On the Lexical Superstition of Large Language Models for Code Comprehension

## Scope and currency

- Source date: 2026-09-22.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  discussion and threats to validity; the HTML has no appendix.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup). Snippet-level tasks, not agents in
  repositories.
- Publication status: the arXiv comment says the manuscript was submitted to
  an ACM journal in September 2025 and is under review.
- Stale triggers: a revised version, or a repository-level agent study that
  manipulates names.
- Topics: [Information organization](../TOPICS.md#information-organization).

## Evaluation setup

Shared by the claims below (sections 3.3 to 3.6).

- Evaluation target: the model alone (prompted large models and fine-tuned
  small ones), on one snippet at a time.
- Framework ("Face/Off"): consistent renaming of eligible local identifiers
  under four conditions: original; perturbative (similar natural names);
  anonymous (`func0`, `var0`); and confusing (names taken, by type and order,
  from an unrelated donor snippet). External identifiers are left unchanged.
- Tasks and data: code-document matching, code search and summarization on
  600 CodeSearchNet samples; code completion on a filtered, truncated
  HumanEval subset with the problem description withheld.
- Models: GPT-3.5-turbo, GPT-4o-mini, LLaMA3-70B-Instruct and
  DeepSeek-Coder-V2 by prompting; CodeBERT, GraphCodeBERT, CodeT5 and
  DeepSeek-Coder-1.3B fine-tuned; OpenAI text-embedding-3 for search.
- Measures: accuracy with true-positive and true-negative rates (matching),
  mean reciprocal rank (search), ROUGE-L and other overlap metrics
  (summarization), Pass@1 (completion).
- Not reported in the text read: runs per item and confidence intervals for
  the main tables; cost.
- Source quality: limited for the main tables, which report point values
  without uncertainty; the design is controlled and the authors address
  construct and ecological validity at length (section 8). Authors are from
  Nanjing University; no product interest is stated.
- Artifacts and reproduction: no code or data link found in the text
  read. Independent reproduction: unknown; no direct replication checked.

## Evidence

### Names taken from unrelated code lowered performance most on four tasks

- Author's claim, source and locator: across the evaluated models and four
  tasks, performance generally fell from original to perturbative to
  anonymous names and fell most under confusing names (section 4.4,
  figure 5). Examples: code-search mean reciprocal rank fell 60% for CodeBERT
  (93.05 to 37.06) and 48% for text-embedding-3 (table 3); matching accuracy
  fell from 93.96% to 70.61% for LLaMA3-70B, mostly through missed true
  matches (table 2); completion Pass@1 fell 17% to 34% relative to original
  for the four prompted models (table 5).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial. Snippet-level tasks with the surrounding context
  deliberately withheld; the authors state the conditions are stress tests,
  not estimates of how often such names occur in practice (section 8.4).
- Limitations and unknowns: summarization uses lexical-overlap metrics; the
  authors argue reference-text coupling is small (2 of 600 descriptions name
  the function) but not eliminated (section 8.2).
- Relations: supports
  [Le et al.'s summary-score drop without names](le-2025-when-names-disappear.md#removing-descriptive-names-lowered-class-level-summary-scores-by-11-to-29-points)
  — table 4; an independent run in which anonymous names also lowered every
  summarization score, on different data, models and metrics.

### Placeholder names did not always hurt code completion

- Author's claim, source and locator: completion is the exception to the
  ordering: anonymous names sometimes did better than perturbative names, and
  DeepSeek-Coder-V2 improved slightly over original under anonymous names
  (86.22 to 89.37 Pass@1). The authors offer, as a hypothesis, that neutral
  placeholders avoid the misleading associations of substitute names
  (section 4.1.4, table 5).
- Evidence and conditions: [evaluation setup](#evaluation-setup); renamed
  identifiers are a small part of the supplied prefix.
- Source quality and rationale: limited; single point values.
- Independent reproduction: unknown.
- Applicability: partial; snippet-level stress tests with wider context
  withheld (section 8.4).
- Limitations and unknowns: the explanation is untested.
- Relations: none.

### Misleading names pulled outputs toward the donor code's meaning

- Author's claim, source and locator: when asked to choose between the
  correct and the donor description, models chose less accurately under
  confusing names (GPT-3.5-turbo 92.84% to 52.39%, near chance; the others
  fell 20% to 26% relative), while anonymous names changed little except for
  GPT-3.5-turbo (section 5.1, table 9). Summaries under confusing names were
  more similar to the donor snippet's reference than random pairs were. In
  a single-identifier test, replacing the function name gave the lowest
  summary score (section 5.2, table 10).
- Evidence and conditions: donor comparisons in selection and summarization,
  and one completion case study.
- Source quality and rationale: limited; output-similarity analysis, not
  access to internal causes (section 8.2).
- Independent reproduction: unknown.
- Applicability: partial; snippet-level stress tests with wider context
  withheld (section 8.4).
- Limitations and unknowns: the authors treat the identifier-role result as
  an association, because role, position and scope are not separated
  (section 5.2); the completion evidence is a single case.
- Relations: none.

### Prompting and fine-tuning narrowed but did not close the gap

- Author's claim, source and locator: representative prompt-based and
  fine-tuning interventions improved some lexically modified conditions, but
  none removed the gap (section 6.3). The authors do not establish
  anonymization as a safeguard: it removes misleading names and also useful
  information.
- Evidence and conditions: section 6 interventions.
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: the interventions are representative, not
  exhaustive.
- Relations: none.

### A control found smaller naming effects when the answer was locally recoverable

- Author's claim, source and locator: in a type-inference control where the
  answer could be inferred without the target name, naming effects were
  smaller and directionally inconsistent (section 4.3).
- Evidence and conditions: a conservatively screened subset with 15 type
  labels, mostly primitive types, and a different model set.
- Source quality and rationale: limited; the authors present it as a
  supplementary control, not a confirmatory estimate (section 8.1).
- Independent reproduction: unknown.
- Applicability: a boundary on the main claims.
- Limitations and unknowns: easier task by construction.
- Relations: none.

## Findings

On snippet-level code tasks, names taken from unrelated code lowered
performance more than neutral placeholders did, and placeholders usually hurt
more than natural substitutes. Completion was the exception: placeholders
sometimes did no harm. Where structure alone determined the answer, naming
mattered less. The tests withhold the wider context an agent would have, so
they show sensitivity to names, not a rate of failure in real repositories.
