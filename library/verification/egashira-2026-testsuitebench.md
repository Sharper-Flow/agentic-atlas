+++
id = "egashira-2026-testsuitebench"
title = "TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications"
source = "Egashira, K., Mündler-Sasahara, N., Müller, M. N., Vechev, M. TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications. arXiv:2610.13065, 2026. https://arxiv.org/abs/2610.13065"
kind = "preprint"
date = "2026-10-09"
topics = ["verification", "cost-and-models"]
related = []
+++

# TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications

## Scope and currency

- Source date: arXiv v1, 2026-10-09. No venue is given; refereeing unknown.
- Last checked: 2026-12-15, HTML full text of v1 including §5 and
  appendix headings; appendix tables were not all read.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: new models or harnesses; interpreted languages; mutants
  drawn from real faults rather than single requirements.
- Topics: [Verification](../../TOPICS.md#verification),
  [Cost and models](../../TOPICS.md#cost-and-models).
- Secondary account: Advance's
  [verification report](../advance/execution/verification.md#valid-tests-can-still-miss-simulated-faults)
  summarizes this paper. Its "fell to 4.0%" is from 25.5% on a 30-instance
  subsample, not from the full-benchmark 37.7%; see
  [the documentation ablation](#access-to-the-reference-executable-did-not-raise-the-mutation-score-but-developer-documentation-lowered-it).
  Same study, not independent evidence.

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: the combined model and vendor harness, writing a whole
  test suite for a command-line application from a natural-language
  specification alone (abstract; §2).
- Benchmark: 165 open-source Rust, Go and C/C++ command-line applications.
  Each has a specification (median 5,635 words, 23 sections), a reference
  implementation, a reference test suite (median 679 test functions) and
  mutants (median 67), each mutant violating one requirement (§2.5, table 1).
  Specifications were generated from the reference tests and refined until
  under 5% of trial test failures were attributed to the specification;
  mutants were agent-generated and audited (§§2.1–2.4).
- Measures: mutation score, the share of mutants killed by generated tests
  that pass on the reference; validity, the share of generated tests that
  pass on the reference; and, for implementations written from the same
  specification, the share of reference tests passed (§2.6).
- Models and harness: Claude Opus 5, GPT-6 Astra, Gemini 3.8 Flash, GPT-5.6
  Sol and Luna, DeepSeek V4 Flash, at default reasoning effort in
  vendor-recommended harnesses with a six-hour timeout, in Docker without
  network or CLI search tools (§2.6, §3).
- Run budget: mean dollars and minutes per instance are reported per model
  (table 2). Runs per instance, retries, and the cost of building the
  benchmark are not stated in the text read; unknown.
- Acceptance: mutation score against the authors' mutants; there is no human
  acceptance.
- Source quality: limited. The method is public and large, but the
  benchmark's specifications, mutants and ground truth all derive from each
  reference implementation, mutants are a proxy for real faults, and it is a
  recent preprint. Three authors are at ETH Zurich; Müller is at
  LogicStar.ai, a company, and the paper cites a LogicStar dashboard he
  co-authored. No conflict-of-interest statement was found, so any product
  interest is unknown.
- Artifacts and reproduction: the paper names testsuitebench.com and the
  eth-sri/testsuitebench repository, but its reproducibility statement says
  the full data and code "will be released upon publication"; whether they
  are available was not checked. Functionality and independent reproduction
  are unknown.

## Evidence

### Agents wrote mostly valid but weak test suites from detailed specifications

- Author's claim, source and locator: the best mutation score was 55.5%
  (Claude Opus 5, $10.56 and 37 minutes per instance), then 50.1% (GPT-6
  Astra, $2.18); the other four scored 19.3–37.9%. Validity was 88–96% for
  all but DeepSeek V4 Flash and GPT-5.6 Luna (78.1% and 74.1%).
  Implementations written from the same specifications passed 86–93% of
  reference tests for the same four models (§3.1, table 2). The authors
  conclude that "agents can build software they cannot verify" (§6).
- Evidence and conditions: the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see setup.
- Independent reproduction: unknown.
- Applicability: partial; command-line tools in compiled languages, not
  services or interpreted code (§5).
- Limitations and unknowns: each mutant violates one requirement, so the
  score may not track real faults; ground truth inherits the reference's
  bugs (§5).
- Relations: none.

### Generated suites were smaller than reference suites and missed input combinations

- Author's claim, source and locator: every model generated fewer tests than
  the reference on average, from 8.9% fewer for Opus to 79.9% fewer for
  GPT-5.6 Sol; mutation score fell as specifications grew (ρ = −0.16
  for Opus, −0.42 for Sol; the correlation measure is not named) (§3.2, figure 6). The authors' error
  analysis describes core behaviour tested while input combinations and edge
  cases were omitted (§3.2, figure 7; appendix A.6).
- Evidence and conditions: the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; the error pattern is described from
  examples, not counted.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: how often the pattern occurs is not quantified in
  the text read.
- Relations: none.

### Access to the reference executable did not raise the mutation score, but developer documentation lowered it

- Author's claim, source and locator: for GPT-5.6 Sol, adding the reference
  executable raised validity from 94.4% to 98.4% and mutation score only from
  37.7% to 38.1% (§3.2, table 4). On 30 subsampled instances with extensive
  official documentation, replacing the benchmark specification with that
  documentation dropped Sol's mutation score from 25.5% to 4.0% and validity
  from 86.7% to 75.4%, with 40% fewer tests (§3.2, table 5).
- Evidence and conditions: single-model ablations in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; one model, one run per setting as far
  as stated, and a 30-instance subsample for the documentation comparison.
- Independent reproduction: unknown.
- Applicability: partial. The documentation result suggests the main
  benchmark is more favourable than ordinary projects, as the authors say
  (§5).
- Limitations and unknowns: the subsample's 25.5% baseline differs from the
  full-benchmark 37.7%, so the two ablations are not on the same instances.
- Relations: none.

### Higher reasoning effort raised mutation score at higher cost

- Author's claim, source and locator: for GPT-5.6 Sol, mutation score rose
  from 31.3% at $0.45 per instance (low effort) to 46.5% at $2.4 (xhigh);
  across models the authors describe a roughly logarithmic relation between
  cost and mutation score (§3.1, figure 5).
- Evidence and conditions: the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; one model for the effort ablation.
- Independent reproduction: unknown.
- Applicability: partial; dollars per instance, not per accepted result.
- Limitations and unknowns: none beyond the setup.
- Relations: none.

### Combining suites from three models killed few additional mutants

- Author's claim, source and locator: of 12,130 mutants, suites from Claude
  Opus 5, GPT-5.6 Sol and Gemini 3.8 Flash all killed 3,080 (25%). Pooling
  the three suites raised the mutants killed from 6,584 (54%) for Opus alone
  to 7,134 (59%), leaving 4,996 (41%) killed by none; each of the two weaker
  models killed over 200 mutants the others missed. The authors call the
  gain "only modest" (appendix A.5, figure 12).
- Evidence and conditions: the [evaluation setup](#evaluation-setup); suites
  written independently by each model from the same specification.
- Source quality and rationale: limited; an appendix analysis of three
  models, without a statistical test.
- Independent reproduction: unknown.
- Applicability: partial. It measures adding test suites from other models
  to the strongest one, not a cross-model verifier of a builder's program.
- Limitations and unknowns: the pooled suite was not compared with a larger
  suite from one model at the same cost.
- Relations: none.

## Findings

- A high share of valid, passing tests did not indicate a strong suite: the
  same agents that implemented most of each specification killed at most
  about half of the requirement-level mutants.
