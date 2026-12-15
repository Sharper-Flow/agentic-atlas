+++
id = "foster-2025-ach-mutation-guided-test-generation"
title = "Mutation-Guided LLM-based Test Generation at Meta"
source = "Foster, C., Gulati, A., Harman, M., Harper, I., Mao, K., Ritchey, J., Robert, H., Sengupta, S. Mutation-Guided LLM-based Test Generation at Meta. arXiv:2501.12862, 2025. https://arxiv.org/abs/2501.12862"
kind = "preprint"
date = "2025-01-22"
topics = ["verification"]
related = ["charcoal-test-strategy"]
+++

# Mutation-Guided LLM-based Test Generation at Meta

## Scope and currency

- Source date: arXiv v1, 2025-01-22. The arXiv comment reads "Submitted to
  FSE 2025 Industry Track"; the outcome was not checked.
- Last checked: 2026-12-15, HTML full text of v1.
- Version, model, harness, task and environment: Meta's ACH system with
  Llama 3.1 70B in every agent (§2), on Android Kotlin classes from seven Meta
  platforms; test-a-thons in December 2024 (§4.2).
- Stale triggers: other models, languages or concerns; a published version
  with changed figures.
- Topics: [Verification](../../TOPICS.md#verification).
- Secondary account: Charcoal summarizes the acceptance figure from the
  abstract ([acceptance of generated tests is not a production defect rate](../charcoal/15-test-strategy.md#acceptance-of-generated-tests-is-not-a-production-defect-rate)),
  and Advance's [verification report](../advance/execution/verification.md#current-behavior-as-oracle-targets-regressions-not-present-defects)
  summarizes the oracle limit. Both describe this study; neither is
  independent evidence.

## Evidence

### ACH generated targeted faults and tests that kill them, for regression hardening

- Author's claim, source and locator: from 10,795 classes, ACH generated
  31,677 mutants, of which 9,095 built and passed existing tests; 4,660 were
  judged non-equivalent; 571 privacy-hardening tests killed mutants (§3,
  table 2; §6). About half of the 571 (277) added no line coverage, so a
  coverage criterion would have discarded them (§6).
- Evidence and conditions: one industrial deployment; mutants are written by
  an LLM from a stated concern (privacy) rather than by rules.
- Source quality and rationale: limited. A large real deployment described by
  the team that built it, at the company that owns the system and model; no
  external comparison.
- Independent reproduction: unknown; no artifacts linked.
- Applicability: partial. The authors state the generated tests use current
  behaviour as the oracle, so they guard against future regressions but
  "cannot detect existing faults" (§8).
- Limitations and unknowns: mutant relevance to the target concern has no
  measure (§8); mutant kill rate was about 12–15% of non-equivalent mutants
  (§6, table).
- Relations: none.

### Engineers accepted 73% of reviewed tests, though most were not judged privacy-relevant

- Author's claim, source and locator: in two test-a-thons, engineers reviewed
  191 tests through normal code review and accepted 140 (73%): 90% on
  Messenger (one of two phases pre-screened) and 56% on WhatsApp. Of 175
  rated for privacy relevance, 36% were rated possibly or definitely relevant
  and 37% definitely irrelevant (§4.2, table 4).
- Evidence and conditions: six reviewers per platform; tests sampled at
  random except the pre-screened first Messenger phase.
- Source quality and rationale: limited; small samples, reviewers recruited
  for the event, and acceptance measured by the system's builders.
- Independent reproduction: unknown.
- Applicability: partial. Acceptance of a test into the codebase, not defects
  prevented; the authors note engineers accepted tests for other perceived
  benefits.
- Limitations and unknowns: the platforms differ sharply (90% against 56%)
  and the cause is not tested.
- Relations: extends [Charcoal's abstract-based summary](../charcoal/15-test-strategy.md#acceptance-of-generated-tests-is-not-a-production-defect-rate)
  — §4.2, table 4; adds the per-platform split and the relevance ratings.

### The equivalent-mutant detector was precise but missed most equivalents until simple preprocessing

- Author's claim, source and locator: counting "unsure" as equivalent, the
  LLM detector had precision 0.79 and recall 0.47; ignoring unsure, 0.97 and
  0.44 (§5.3, table 6). The authors labelled 381 mutants by hand (§5.2,
  table 5); table 6 counts 359 of them with unsure as equivalent and 335
  ignoring unsure, and the text does not account for the rest. Removing
  syntactically identical mutants and comment-only changes first raised
  precision and recall to 0.95 and 0.96 (abstract; §5.3, table 6). About 25% of mutants that built and passed were
  syntactically identical to the original (§3, table 2). The authors say the
  result reflects how easy the generated mutants were to judge rather than a
  good equivalence detector (§5.3).
- Evidence and conditions: a labelled sample within the deployment.
- Source quality and rationale: limited; one model, one language, a sample
  labelled by the authors.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: generalization beyond Kotlin, Android, Meta and
  privacy faults is untested (§8).
- Relations: none.

## Findings

- Mutation-guided generation gives a check that does not depend on the
  author's own tests, but only for regressions: the current code remains the
  oracle for present behaviour.
