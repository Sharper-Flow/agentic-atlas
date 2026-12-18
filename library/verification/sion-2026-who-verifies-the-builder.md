+++
id = "sion-2026-who-verifies-the-builder"
title = "Who Verifies the Builder? Toward Independent Assurance for Agent-Produced Software"
source = "Sion, S. I., April, A. Who Verifies the Builder? Toward Independent Assurance for Agent-Produced Software. arXiv:2610.28667, 2026. https://arxiv.org/abs/2610.28667"
kind = "preprint"
date = "2026-10-16"
topics = ["verification", "decision-governance", "human-supervision"]
related = ["zhong-2025-impossiblebench", "xiang-2026-cross-model-code-review", "zhao-2026-specbench"]
+++

# Who Verifies the Builder? Toward Independent Assurance for Agent-Produced Software

## Scope and currency

- Source date: arXiv v1, 2026-10-16; 10 pages. No venue is given, so
  refereeing is unknown. The study was pre-registered by the authors (§V-E);
  the registration is said to be in the artifact, which was not inspected.
- Last checked: 2026-12-15, HTML full text of v1.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: other builder or verifier models; repository-scale tasks;
  tasks on which the builder fails; a corrected harness rerun.
- Topics: [Verification](../../TOPICS.md#verification),
  [Decision governance](../../TOPICS.md#decision-governance),
  [Human supervision](../../TOPICS.md#human-supervision).
- Secondary accounts: Advance summarizes this study twice, in its
  [verification report](../advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
  and a [later correction](../advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence).
  They re-read the same study; they are not independent evidence. This record
  is the primary read.

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: the evidence a check produces about a program, not the
  program itself. The study compares the builder's own tests with tests from
  a verifier in a fresh context, under several conditions (§V-C, table II).
- Subjects: three small stateful Python services, each with a 10-requirement
  specification, a reference implementation, a visible suite, a hidden suite
  and seeded faults that pass the visible suite and fail the hidden one: 46
  faults in total (§V-B, table III). The authors wrote one service and revised
  its specification after a pilot; Mistral Medium 3.5 and Qwen 3.7-Plus wrote
  the other two, and other models reviewed their hidden suites. A
  function-level pilot used 20 HumanEval+ and MBPP+ tasks.
- Conditions: SV, the builder's own tests; A, a specification-first verifier
  that sees the specification and interface only; B, an implementation-aware
  verifier that also sees the code read-only and up to six surviving mutants;
  AB, both phases; AB′, both phases with a verifier from another provider. All
  start from the same builder program; failing verifier tests return to the
  builder as counterexamples without the test code, for at most three rounds
  (§V-C).
- Models: builder and same-model verifier Claude Sonnet 5.5; other-provider
  verifier GPT-5.5 (gpt-5.5-2026-04-23); provider defaults, one prompt
  template for every role (§V-C).
- Run budget: five runs per service, 15 units, 270 model calls and 5.8M
  tokens; verifier conditions cost 67k to 126k tokens per unit beyond the
  shared builder phase (§VI-A, table IV). Dollar cost, wall-clock time and
  the pilot's cost are not stated; unknown.
- Acceptance: a release verdict of "release" if the program passes the
  visible suite and every evidence test; ground truth is passing visible and
  hidden suites (§V-D). No human release decision was studied.
- Measurement defect: the authors' harness called every test function
  without arguments, so parametrized verifier tests failed everywhere; this
  affected 282 of the 323 tests counted as invalid. Registered results exclude
  those tests from detection, which the authors call conservative for the
  verifiers, and an exploratory rescoring runs them (§VI-A, §VIII).
- Source quality: limited. Pre-registration, per-fault sign tests and a
  disclosed deviation log are strengths; the sample is small, the faults are
  seeded, one service was revised with knowledge of a pilot, ground truth for
  two services was written and reviewed by models, and the harness had the
  defect above. Both authors are at École de technologie supérieure,
  Montréal; no product interest or funding is stated.
- Artifacts and reproduction: the paper links github.com/besionisrael/assure-harness
  with the harness, prompts, services and analysis scripts; functionality and
  independent reproduction are unknown.

## Evidence

### A fresh-context verifier detected more seeded faults than the builder's own tests

- Author's claim, source and locator: confirmatory hypothesis H1. AB detected
  more seeded faults than SV: 11 faults favoured AB, 1 favoured SV and 34 tied
  (exact sign test, Holm-corrected p = 0.006). On the two third-party
  services alone, 7 faults favoured AB and none SV (p = 0.016), all from the
  booking service; on the loans service SV, A, B and AB each detected the same
  14 of 15 faults in every run (§VI-C, table IV). Pooled detection was 85.1%
  for SV and 95.4% for AB.
- Evidence and conditions: the [evaluation setup](#evaluation-setup). The
  faults that separated the conditions were subtle interactions the builder
  implemented correctly but did not test, for example idempotency keys bound
  to the user rather than the session (§VI-C).
- Source quality and rationale: limited; a registered test, but only 12
  faults were informative and the effect is concentrated in two services
  (§VIII).
- Independent reproduction: unknown.
- Applicability: partial; small services with precise specifications, not
  repository work.
- Limitations and unknowns: detection was measured only on seeded faults
  because the builder produced no faulty program (§VI-B).
- Relations: qualifies [SpecBench's visible versus held-out composition gap](zhao-2026-specbench.md#visible-feature-tests-and-held-out-compositions-can-diverge)
  — §VI-B–C; interaction faults escaped builder tests here too, but these
  faults were seeded and the builder's programs passed the hidden suite.
  SpecBench is a different study and compares visible and held-out tests,
  not fresh-context verification.

### A verifier from another provider detected fewer faults than the same-model verifier

- Author's claim, source and locator: confirmatory hypothesis H2. AB′
  (GPT-5.5 verifier) detected fewer faults than AB (Claude Sonnet 5.5
  verifier): 13 faults favoured AB, none AB′, 33 tied (Holm-corrected
  p = 0.0005); pooled 85.1% against 95.4% (§VI-C, table IV). "Provider
  diversity did not add detection here." The authors note that one model pair
  confounds provider with capability. The other-provider model replaced the
  same-model verifier; it was never added alongside it (table II).
- Evidence and conditions: the [evaluation setup](#evaluation-setup); one
  shared prompt template written for all roles.
- Source quality and rationale: limited; registered, but a single model pair
  and a shared prompt.
- Independent reproduction: unknown.
- Applicability: partial. It tests one cross-provider verifier, not model
  diversity in general.
- Limitations and unknowns: whether the prompt suited one model better is
  untested.
- Relations: qualifies [Xiang et al.'s cross-model review result](../code-review/xiang-2026-cross-model-code-review.md#static-review-effects-differed-by-writer-and-reviewer-on-livecodebench)
  — §VI-C; a different task (test-based verification of services, not
  static code review) and model pair. Xiang et al. found that a cross-model
  reviewer helped one writer and hurt the other; here the one other-provider
  verifier tested did worse than the same-model one. Neither study separates
  provider from capability.

### Specification-first verification carried most detection and raised the open questions

- Author's claim, source and locator: within AB, Phase A alone detected 27
  fault-run pairs, Phase B alone 7, and both 186; within AB′, 78, 13 and 106.
  Phase A reported at least one open question in 91.1% of task runs. Of five
  points the authors left deliberately open, Phase A raised
  case-insensitivity beyond ASCII in 4 of 5 runs (A) and 3 of 5 (AB) and the
  empty idempotency key in 3 of 5 and 5 of 5; SV, B and AB′ never raised them
  (§VI-D). No condition raised an administrator-role question.
- Evidence and conditions: exploratory analysis in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; exploratory, one service for the
  open-point analysis, coded by a third-party model.
- Independent reproduction: unknown.
- Applicability: partial; supports writing checks from the specification
  before seeing the code.
- Limitations and unknowns: Phase B always ran after Phase A, so its
  standalone contribution in AB is a residual.
- Relations: none.

### Raw independent evidence blocked correct programs, mostly through invalid tests

- Author's claim, source and locator: every final program was correct, so
  only false blocks could be measured. On raw evidence the release gate
  blocked a correct program in 14 of 15 units for AB, 13 for A, 11 for B, 4
  for AB′ and none for SV; with the parametrized tests run, 8, 6, 6 and 0; on
  valid tests only, 2 units, both from an open point in the specification.
  Genuine false oracles were 0.7–2.3% of verifier tests. No final program
  became incorrect after invalid counterexamples (§VI-E, table IV).
- Evidence and conditions: exploratory, in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; most blocks trace to the authors'
  harness defect.
- Independent reproduction: unknown.
- Applicability: partial; shows the cost side of a strict gate, not its
  recall.
- Limitations and unknowns: recall of the gate could not be measured because
  no faulty program reached release.
- Relations: none.

### The authors observed incomplete self-evidence, not overfitting or a shared misreading

- Author's claim, source and locator: of three ways self-validation can fail
  (tests as reward, consistent but wrong code and tests, incomplete
  self-evidence), the study observed only the third; the builder passed every
  hidden suite and showed no evaluation gap (§VI-B, §VII-A). The authors
  suggest their strong builder and precise specifications may have
  suppressed the other two.
- Evidence and conditions: the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; the absence of the first two modes
  is a negative result for these tasks only.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: tasks on which the builder fails were not
  studied.
- Relations: none. The first mode is measured in
  [ImpossibleBench](zhong-2025-impossiblebench.md#frontier-models-passed-specification-contradicting-tests-on-many-swe-bench-derived-tasks)
  under an induced conflict; the conditions differ too much for a relation.

## Proposals

The authors propose, without testing as a whole: a human-approved
Verification Contract fixed before implementation; assurance artifacts
withheld from the builder; counterexamples returned without test code; a
verifier that does not repair; managerial and incentive independence of the
verifier from the builder's loop; and a per-requirement assurance report
with no aggregate trust score, leaving release to a human (§IV). The study
gives verifiers the specification directly and produces neither contracts nor
reports (figure 2 caption).

## Findings

- In this small registered study, separating the verifier's context from the
  builder's added detection of seeded faults; changing the verifier's
  provider did not.
- The gain came from behaviours the builder implemented but did not test,
  not from builder errors, which the study did not observe.
