+++
id = "mathews-2024-test-generators-validate-bugs"
title = "Design choices made by LLM-based test generators prevent them from finding bugs"
source = "Mathews, N. S., Nagappan, M. Design choices made by LLM-based test generators prevent them from finding bugs. arXiv:2412.14137, 2024. https://arxiv.org/abs/2412.14137"
kind = "preprint"
date = "2024-12-18"
topics = ["verification"]
related = ["charcoal-test-strategy"]
+++

# Design choices made by LLM-based test generators prevent them from finding bugs

## Scope and currency

- Source date: arXiv v1, 2024-12-18. No venue is given; refereeing unknown.
- Last checked: 2026-12-15, HTML full text of v1.
- Version, model, harness, task and environment: GitHub Copilot's "Generate
  Tests" command as of writing, and Codium CoverAgent and CoverUp with their
  default model, GPT-4o (2024-08-06), at default settings (§III-C).
- Stale triggers: changes to these tools' filtering design; other languages
  or repository-scale code.
- Topics: [Verification](../../TOPICS.md#verification).
- Secondary account: Advance's
  [verification report](../advance/execution/verification.md#filtering-against-buggy-code-can-preserve-the-bug)
  summarizes this study and says it "does not map the two figures to tools".
  Table I does: 59.6% is CoverAgent and 68.1% is CoverUp. Same study, not
  independent evidence.

## Evidence

### Coverage-driven generators that discard failing tests kept tests that validated bugs

- Author's claim, source and locator: run on buggy student programs, the
  final suites of CoverAgent and CoverUp contained tests that passed on the
  buggy program but failed on the reference in 171 cases (59.6%) and 62
  cases (68.1%), against 12 (4.2%) for Copilot, which does not filter
  (§IV, table I). Both filtering tools discarded the tests that failed on the
  buggy code and passed on the reference: 470 and 400 such tests (table I).
  CoverUp produced no suite for 196 cases (68.3%) (§IV).
- Evidence and conditions: 287 buggy submissions to four single-function
  problems from the Refactory dataset of an introductory Python course, each
  with a reference solution; each tool wrote tests from scratch for the buggy
  program (§III-A, §III-C). The number of runs per program is not stated;
  the paper argues that nondeterminism does not affect a design-level
  finding (§VI).
- Source quality and rationale: limited. The mechanism is shown directly by
  instrumenting the tools, but the sample is small student code, the counting
  unit in table I mixes accepted suites and rejected tests, and percentages
  use different denominators (287 programs for Copilot and CoverAgent; CoverUp's
  91 produced suites). Both authors are at the University of Waterloo; no
  funding statement was found, so any product interest is unknown.
- Independent reproduction: unknown; the authors mention a replication
  package without a link in the text read.
- Applicability: partial. The finding concerns tools that use the current
  code as the oracle and discard failing tests; it bears on any agent that
  writes tests against its own implementation and keeps only passing ones.
- Limitations and unknowns: no statistical test; two SWE-bench examples
  (SymPy issue 16884, Django issue 34243) are anecdotes (§V).
- Relations: supports [Charcoal's report that generated regression tests can preserve faults](../charcoal/15-test-strategy.md#generated-regression-tests-can-preserve-faults)
  — §IV; a different study (student programs, tool pipelines) showing the
  same direction: tests generated from existing code assert its faulty
  behaviour.

## Findings

- Filtering generated tests by "passes on the current code" turns the current
  code, bugs included, into the oracle.

## Hypotheses

- The authors argue that code should be written from requirements expressed
  as tests rather than tests inferred from code (§V, §VII). This is their
  recommendation, not a tested comparison.
