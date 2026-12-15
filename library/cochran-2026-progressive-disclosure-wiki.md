+++
id = "cochran-2026-progressive-disclosure-wiki"
title = "Progressive Disclosure for LLM-Maintained Wiki Knowledge Bases: a Preregistered Ablation"
source = "Cochran, T. O. Progressive Disclosure for LLM-Maintained Wiki Knowledge Bases: a Preregistered Ablation. arXiv:2607.04576, v2 2026-10-07. https://arxiv.org/abs/2607.04576"
kind = "preprint"
date = "2026-07-06"
topics = ["information-organization", "cost-and-models"]
related = []
+++

# Progressive Disclosure for LLM-Maintained Wiki Knowledge Bases

## Scope and currency

- Source date: v1 2026-07-06; this record uses v2, revised 2026-10-07, whose
  abstract adds the two limits below.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  threats, limitations and appendix A (cost model and cache sensitivity).
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint, preregistered on OSF
  ([DOI 10.17605/OSF.IO/FEKA7](https://doi.org/10.17605/OSF.IO/FEKA7)).
- Stale triggers: the two-model follow-up the author proposes, other corpora,
  or independent raters.
- Topics: [Information organization](../TOPICS.md#information-organization),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the claims below (sections 3 and 4).

- Evaluation target: the combined system: one answering model,
  claude-opus-4-8 with a 1M context, in a headless tool-using session, answering
  questions from one knowledge base. Not a coding task.
- Corpus: a 709-page Markdown wiki maintained by an LLM, frozen as git tags.
  A parity check confirms page bodies are byte-identical across versions.
- Arms (access structure only): A0 the original index (about 150 KB); A1
  volatile state moved out of the index; A2 plus a one-line summary per page;
  A3 plus a keyword-ranked retrieval tool returning page summaries.
- Conditions: enforced (read-only tools; A3 may use its tool), free (adds
  filename and content search), forced (the arm's routing artifact is
  preloaded into the prompt; for A3 only the retrieval result).
- Design: 40 questions in four types, 4 arms × 3 conditions × 2 replicates,
  960 fresh runs in randomized order.
- Measures: quality by a blinded cross-family judge (OpenAI gpt-5) on four
  0–2 dimensions, composite 0–8, against hashed gold answers; cost as billed
  dollars, logical tokens and a cache-robust "new-token" count; tool turns and
  pages cited. Non-inferiority margin fixed in advance at 0.5 composite
  points.
- Not measured: tokens actually read per page (only aggregate usage was
  logged), judge cost, human acceptance of answers.
- Source quality: limited. Preregistration, content parity, blinding and
  confidence intervals are strengths. Limits: one corpus, one answering
  model, the author's own questions, and the author as the only human rater,
  whose agreement with the judge failed the preregistered reliability gate
  (pooled weighted κ = 0.23 against a planned 0.60). The author's affiliation
  is AI for Altruism; no product interest is stated. A related earlier study
  by the same author is cited (section 2). The frozen OSF registration holds
  a pre-lock draft that specifies three replicates per cell; the locked plan
  with two replicates is deposited separately, a disclosed deviation
  (section 9).
- Artifacts and reproduction: preregistration public; the harness, analyzer
  and rubric are stated to be released (section 9; not checked). The corpus
  is in a private repository, and the questions, gold answers and per-run
  answers are withheld, so the result cannot be rerun on the original data.
  Independent reproduction: unknown.

## Evidence

### Summaries and a retrieval tool cut answer cost in every access condition

- Author's claim, source and locator: A3 cost less per answer than A0 in all
  three conditions: about 30% under enforced ($0.711 to $0.498), 34% under
  free ($0.764 to $0.501) and 58% under forced ($1.108 to $0.468); every
  dollar and new-token confidence interval excludes zero (section 5.2,
  table 2). Pooled across conditions, mean cost per answer fell from $1.401
  to $0.884 (37%) if every input token were billed uncached, from $0.191 to
  $0.134 (30%) if every input token were a cache read, and from $0.861 to
  $0.489 (43%) at actual billing; the arm ordering A3 < A2 < A0 ≈ A1 held
  under every assumption (appendix A, table 6). Judge cost is excluded.
- Evidence and conditions: [evaluation setup](#evaluation-setup). Cost is
  answer generation only.
- Source quality and rationale: limited overall; the cost measures are
  provider-billed and do not depend on the judge.
- Independent reproduction: unknown.
- Applicability: one capable model on one prose-dense, cross-linked corpus.
  The author expects weaker agents to save more and does not extrapolate to
  short or templated records (section 8).
- Limitations and unknowns: the registered prediction was no saving under
  enforced and free; the result deviates from it in the favourable direction.
- Relations: none.

### A capable agent skipped the large index, so the expected saving appeared only when it was preloaded

- Author's claim, source and locator: in the pilot, the answering model
  inferred page paths and read pages directly, never loading the index the
  retrofit was built to avoid; that index-load saving exists only when the
  harness preloads the catalog (sections 1 and 6). The measured saving in the
  other conditions is associated with fewer pages cited per answer (6.10 for
  A0 to 4.22 for A3) and fewer tool turns (4.98 to 4.45) (section 5.4).
- Evidence and conditions: pilot observation and per-run counts.
- Source quality and rationale: limited; pages cited are not pages read, as
  the author notes.
- Independent reproduction: unknown.
- Applicability: a warning that a nominal saving can miss how an agent
  actually retrieves.
- Limitations and unknowns: no per-read telemetry.
- Relations: none.

### The saving came from summaries and the tool, not from moving state out of the index

- Author's claim, source and locator: moving volatile state out of the index
  (A1) did not lower cost and slightly raised it under enforced and free;
  summaries (A2) began to help; the retrieval tool (A3) helped most in every
  condition (section 5.3, table 3).
- Evidence and conditions: ablation means within each condition.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup). Cost measures are provider-billed.
- Independent reproduction: unknown.
- Applicability: one capable model on one prose-dense, cross-linked corpus.
- Limitations and unknowns: no intervals reported per ablation step in the
  text read.
- Relations: none.

### Answer quality held overall but was not shown to hold when the catalog was preloaded

- Author's claim, source and locator: pooled across conditions, A3 was
  non-inferior to A0 (+0.01 composite, 95% CI −0.27 to +0.26). It was not
  established under forced (−0.39, CI −1.01 to +0.19). On correctness and
  completeness alone A3 scored lower (−0.18, CI −0.33 to −0.05), which fails
  a margin scaled to those two dimensions; the composite stayed flat because
  citation validity and concision improved. Quality fell on aggregation
  questions (5.70 to 5.37) (sections 5.1, 5.4 and 5.5, tables 1 and 5).
- Evidence and conditions: judge scores; human-subsample analyses agree in
  direction with wide intervals.
- Source quality and rationale: limited; the judge failed the reliability
  gate, so the quality result rests on the judge and sensitivity checks.
- Independent reproduction: unknown.
- Applicability: question answering over a knowledge base, not code changes.
- Limitations and unknowns: one rater, who is the author.
- Relations: none.

## Findings

On one wiki and one capable model, one-line page summaries plus a keyword
retrieval tool cut answer cost by about a third even when the agent chose its
own path, and by more than half when the catalog would otherwise be
preloaded. Overall quality held within the preset margin, but correctness and
completeness dipped, broad-recall questions suffered, and quality was not
shown to hold in the preloaded condition. The expected saving from skipping a
large index did not exist for an agent that never loaded it.
