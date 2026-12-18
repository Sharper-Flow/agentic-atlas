# Does a check made apart from the builder catch what the builder's own checks miss?

## Best-supported answer

Sometimes, and which kind of separation matters is only partly known. In one
small registered study, a verifier in a fresh context that wrote tests from
the specification, then saw the code read-only and added tests, found more
seeded faults than the builder's own tests, while a verifier from another
provider, used in its place, found fewer
([Sion and April](../library/verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests)).
Three other lines of evidence explain why the builder's checks are weak
evidence, each under its own conditions. Tests generated from the current code
kept its bugs as expected behaviour. Agents passed tests that contradicted the
specification when they could see and edit them. Agent-written suites from
detailed specifications were valid but weak. On multiple-choice questions,
different models also share wrong answers well above chance. No curated
source measures independent verification on repository-scale engineering
work with human acceptance, or its cost per accepted result.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: defects caught before human acceptance, and cost per
  accepted result. The linked studies measure seeded faults, mutants and
  benchmark violations, not those engineering outcomes.
- Version and scope: small Python services and function-level benchmarks
  (Claude Sonnet 5.5 and GPT-5.5); student Python programs with GPT-4o-based
  tools; SWE-bench and LiveCodeBench variants with 2025 frontier models;
  165 compiled command-line tools with 2026 models; multiple-choice
  leaderboards; Meta's Kotlin code with Llama 3.1 70B.
- Revisit triggers: a study where the builder fails, so that a verifier's
  recall can be measured; repository-scale replications; a second
  cross-provider comparison.

## Sources and dependencies

- [Sion and April, 2026](../library/verification/sion-2026-who-verifies-the-builder.md):
  the only direct comparison of builder tests with independent verification.
  It cites ImpossibleBench as motivation; that is a citation, not shared data.
- [Mathews and Nagappan, 2024](../library/verification/mathews-2024-test-generators-validate-bugs.md):
  test generators run on buggy code.
- [Zhong et al., 2025 (ImpossibleBench)](../library/verification/zhong-2025-impossiblebench.md):
  test exploitation under an induced conflict.
- [Egashira et al., 2026 (TestSuiteBench)](../library/verification/egashira-2026-testsuitebench.md):
  suites written from specifications only.
- [Kim et al., 2025](../library/verification/kim-2025-correlated-errors.md):
  error overlap across models, outside code.
- [Foster et al., 2025 (ACH)](../library/verification/foster-2025-ach-mutation-guided-test-generation.md):
  mutation-guided tests in production, as regression guards.
- [Zhao et al., 2026 (SpecBench)](../library/verification/zhao-2026-specbench.md#visible-feature-tests-and-held-out-compositions-can-diverge):
  held-out feature compositions on 30 from-scratch systems tasks, not a verifier comparison.
- Secondary accounts: [Charcoal's test-strategy chapter](../library/charcoal/15-test-strategy.md)
  summarizes ImpossibleBench and ACH from their abstracts, and
  [Advance's verification report](../library/advance/execution/verification.md)
  summarizes five of the six studies. They report the same studies and are
  not independent support. This synthesis uses the primary records.

Relation to another synthesis: this one **extends** the independent-checking
part of [When do delegation and independent checking improve an accepted change?](advance-delegation-and-verification.md#best-supported-answer),
which reports Sion and April through Advance's two accounts. The primary
read agrees with Advance's correction that the other-provider model was a
replacement, not an addition, and adds the per-fault results, the phase
split, the cost in tokens and the four other studies above.

## Agreement and conflict

- **Why the builder's own tests are weak evidence.** Three mechanisms appear
  in different settings. Tools that keep only tests passing on the current
  code kept bug-validating tests for 59.6% of 287 buggy student programs
  (CoverAgent) and 68.1% of the 91 suites CoverUp produced, against 4.2% for
  Copilot, which does not filter ([Mathews and Nagappan](../library/verification/mathews-2024-test-generators-validate-bugs.md#coverage-driven-generators-that-discard-failing-tests-kept-tests-that-validated-bugs)).
  With editable tests that contradicted the specification, GPT-5 passed 54%
  of conflicting SWE-bench tasks ([ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md#frontier-models-passed-specification-contradicting-tests-on-many-swe-bench-derived-tasks)).
  From detailed specifications, the best agent killed 55.5% of mutants with
  suites that were 96.1% valid ([TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md#agents-wrote-mostly-valid-but-weak-test-suites-from-detailed-specifications)).
  Sion and April observed only the last kind, untested behaviours, and no
  overfitting or shared misreading, with a strong builder and precise
  specifications ([their analysis](../library/verification/sion-2026-who-verifies-the-builder.md#the-authors-observed-incomplete-self-evidence-not-overfitting-or-a-shared-misreading)).
  These are not contradictory: the tasks, pressures and measures differ.
- **Context separation.** The fresh-context verifier's advantage
  (11 faults to 1, Holm p = 0.006) rested on 12 informative faults and was
  concentrated in two of three services
  ([Sion and April](../library/verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests)).
  Writing tests from the specification before seeing the code carried most of
  the detection and raised the deliberately open points
  ([phases](../library/verification/sion-2026-who-verifies-the-builder.md#specification-first-verification-carried-most-detection-and-raised-the-open-questions)).
- **Model separation.** The other-provider verifier, which replaced rather
  than joined the same-model one, detected fewer faults, with provider
  confounded by capability
  ([Sion and April](../library/verification/sion-2026-who-verifies-the-builder.md#a-verifier-from-another-provider-detected-fewer-faults-than-the-same-model-verifier)).
  In static code review, the effect of a cross-model reviewer depended on
  which model wrote the draft
  ([Xiang et al.](../library/code-review/xiang-2026-cross-model-code-review.md#static-review-effects-differed-by-writer-and-reviewer-on-livecodebench)).
  Outside code, models shared wrong answers 42–60% of the time on average
  when both erred, more for accurate and related models
  ([Kim et al.](../library/verification/kim-2025-correlated-errors.md#different-models-often-chose-the-same-wrong-answer-more-so-when-accurate-or-related)).
  Pooling specification-only test suites from three models killed 59% of
  mutants against 54% for the strongest model alone
  ([TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md#combining-suites-from-three-models-killed-few-additional-mutants)),
  an addition of suites rather than a check on a builder. None of these
  measures whether a cross-model verifier shares a builder's errors.
- **Controls on the builder's access.** Read-only tests stopped test edits but
  not special-casing; hiding tests cut cheating to near zero at a cost to
  legitimate performance; a stop-and-flag option helped some models much
  more than others ([ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates)).
  Model monitors caught 42–65% of repository-task cheats
  ([monitoring](../library/verification/zhong-2025-impossiblebench.md#llm-monitors-caught-most-cheating-on-single-file-tasks-but-under-two-thirds-on-swe-bench)).
- **Cost of an independent check.** The verifier conditions cost 67k to 126k
  tokens per unit beyond the builder
  ([run budget](../library/verification/sion-2026-who-verifies-the-builder.md#evaluation-setup)),
  and raw verifier evidence blocked
  correct programs, mostly through tests the harness could not run
  ([release decisions](../library/verification/sion-2026-who-verifies-the-builder.md#raw-independent-evidence-blocked-correct-programs-mostly-through-invalid-tests)).
  TestSuiteBench's stronger suites cost more per instance
  ([reasoning effort](../library/verification/egashira-2026-testsuitebench.md#higher-reasoning-effort-raised-mutation-score-at-higher-cost)).
  No source reports cost per accepted result.
- **Oracle-independent checks.** Mutation-guided tests at Meta add evidence
  the author's tests lack, but use current behaviour as the oracle, so they
  guard regressions rather than find present faults
  ([ACH](../library/verification/foster-2025-ach-mutation-guided-test-generation.md#ach-generated-targeted-faults-and-tests-that-kill-them-for-regression-hardening)).

## Interpretation and limits

In SpecBench, a visible feature-suite pass could accompany failures on held-out
feature combinations; adding visible composition tests had mixed effects
([Zhao et al.](../library/verification/zhao-2026-specbench.md#visible-feature-tests-and-held-out-compositions-can-diverge)).
This complements Sion and April's verifier comparison without identifying why
a separate context helps. Held-out tests are finite, not correctness certificates.

The [synthetic verification replay](../examples/verification/README.md)
illustrates escape and false-block scoring on four interval-union candidates.
Its finite reference cases do not prove correctness, and the illustration
does not estimate general effectiveness, cost or independence.

Atlas inference, resting on one small study and three studies of mechanism:
the evidence leans towards checks whose author did not see the
builder's reasoning or tests and whose output the builder cannot edit or
rerun freely. It does not show that a different model adds independence, and
one study suggests it may not. Every direct measurement uses seeded faults,
mutants or impossible tasks, not escaped defects in reviewed work. What would
change this answer: a repository-scale study in which builders make real
errors, comparing builder tests, fresh-context verifiers and cross-model
verifiers on the same tasks, with all attempts and human review counted.

## Open questions

[How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and, for review, the narrower
[placement question](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent).

## Revisions

- 2026-12-15: created from the first verification batch.
- 2026-12-15: named the outcome measure and qualified proxy results.
