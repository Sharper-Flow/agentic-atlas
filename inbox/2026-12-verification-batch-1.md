# Verification batch 1: independent checks

- Origin: supplied. Sources cited in the TurboGoost project's research notes
  on orchestration, verification and decision models (2026-12-11) and its
  verification brief (2026-12-09). Not a search; no query to report.
- Retrieval: each curated paper was re-read on 2026-12-15 from its public
  arXiv HTML page and abstract record by direct fetch. Titles of deferred
  papers were taken from their public arXiv abstract pages the same day. Only
  public URLs were sent. The operator approved web search and direct page
  fetch as the backends for these batches; no search was needed here.
- Selection: primary sources on whether a check made apart from the builder
  catches what the builder's own checks miss. Sources on escalation,
  uncertainty and verifier architectures are deferred to a later batch.
  The collection already covers review placement and self-correction
  ([review placement](../syntheses/review-placement.md)); those records were
  not duplicated.

## Dispositions

- [Sion and April, Who Verifies the Builder?, arXiv 2610.28667](https://arxiv.org/abs/2610.28667):
  curated as [sion-2026-who-verifies-the-builder](../library/verification/sion-2026-who-verifies-the-builder.md).
  Introduces the only direct comparison of builder tests with fresh-context
  and other-provider verifiers; bears on an Atlas inference in the review
  placement synthesis without testing it, because its verifier combined a
  separate context with executable checks (see below).
- [Zhong et al., ImpossibleBench, arXiv 2510.20270](https://arxiv.org/abs/2510.20270):
  curated as [zhong-2025-impossiblebench](../library/verification/zhong-2025-impossiblebench.md).
  Extends Charcoal's abstract-based summary with full-text rates and the
  prompt, access, feedback, abort and monitor ablations.
- [Mathews and Nagappan, Design choices made by LLM-based test generators prevent them from finding bugs, arXiv 2412.14137](https://arxiv.org/abs/2412.14137):
  curated as [mathews-2024-test-generators-validate-bugs](../library/verification/mathews-2024-test-generators-validate-bugs.md).
  Supports Charcoal's report that generated tests can preserve faults, in a
  different study.
- [Egashira et al., TestSuiteBench, arXiv 2610.13065](https://arxiv.org/abs/2610.13065):
  curated as [egashira-2026-testsuitebench](../library/verification/egashira-2026-testsuitebench.md).
  Introduces repository-scale evidence that specification-only suites are
  valid but weak, and that pooling suites from three models added few kills.
- [Kim et al., Correlated Errors in Large Language Models, arXiv 2506.07962 (ICML 2025)](https://arxiv.org/abs/2506.07962):
  curated as [kim-2025-correlated-errors](../library/verification/kim-2025-correlated-errors.md).
  Qualifies cross-model checking as a source of independence; outside code.
- [Foster et al., Mutation-Guided LLM-based Test Generation at Meta, arXiv 2501.12862](https://arxiv.org/abs/2501.12862):
  curated as [foster-2025-ach-mutation-guided-test-generation](../library/verification/foster-2025-ach-mutation-guided-test-generation.md).
  Extends Charcoal's summary with per-platform acceptance and the regression
  oracle limit.
- [Goel et al., Great Models Think Alike and this Undermines AI Oversight, arXiv 2502.04313](https://arxiv.org/abs/2502.04313):
  deferred; the earlier notes read only the abstract. Same direction as Kim
  et al.
- [Zhao et al., SpecBench: Measuring reward hacking in long-horizon coding agents, arXiv 2605.21384](https://arxiv.org/abs/2605.21384):
  deferred; cited by Sion and April for the visible-versus-held-out gap; not
  read.
- [Sun et al., Agent-as-a-Verifier, arXiv 2611.34132](https://arxiv.org/abs/2611.34132),
  [Kwok et al., LLM-as-a-Verifier, arXiv 2607.05391](https://arxiv.org/abs/2607.05391),
  [VeriHarness, arXiv 2610.00972](https://arxiv.org/abs/2610.00972) and
  [VReAct (V-model pilot), arXiv 2609.31937](https://arxiv.org/abs/2609.31937):
  deferred to a batch on verifier architectures.
- [Why Do Multi-Agent LLM Systems Fail? (MAST), arXiv 2503.13657](https://arxiv.org/abs/2503.13657):
  deferred; the collection covers it secondhand in
  [multi-agent failures](../library/charcoal/18-multi-agent-failures.md).
- Escalation and uncertainty, deferred to a later batch:
  [Agents' Last Doubt, arXiv 2610.24194](https://arxiv.org/abs/2610.24194),
  [Uncertainty Quantification for LLM Agents, arXiv 2609.07395](https://arxiv.org/abs/2609.07395),
  [Towards a Science of AI Agent Reliability, arXiv 2602.16666](https://arxiv.org/abs/2602.16666),
  [When Users Change Their Mind (InterruptBench), arXiv 2604.00892](https://arxiv.org/abs/2604.00892),
  [SecondChance, arXiv 2611.31586](https://arxiv.org/abs/2611.31586),
  [From Spark to Fire: error cascades, arXiv 2603.04474](https://arxiv.org/abs/2603.04474),
  [Revisable by Design, arXiv 2604.23283](https://arxiv.org/abs/2604.23283),
  [Safe to Resume?, arXiv 2608.29381](https://arxiv.org/abs/2608.29381) and
  [AI advice suppresses "I don't know", arXiv 2607.13562](https://arxiv.org/abs/2607.13562).
- Security sources cited in the same brief,
  [CAPMAS, arXiv 2609.06500](https://arxiv.org/abs/2609.06500) and
  [AGENTCAP, arXiv 2611.00729](https://arxiv.org/abs/2611.00729):
  deferred to the security and trust batch.

## Knowledge changes

- New synthesis:
  [Does a check made apart from the builder catch what the builder's own checks miss?](../syntheses/independent-verification.md)
- [Review placement synthesis](../syntheses/review-placement.md): the
  inference that a separate context alone is a weaker form of independence
  now notes the fresh-context verifier result, and the model-separation
  bullet notes the other-provider verifier result.
- [Question on independent checking](../questions/questions.md#how-are-results-independently-checked-and-escalated):
  evidence, evidence needed and reopen condition updated.
- Glossary: no change needed.
- Remaining gaps: no study measures a verifier's recall on real builder
  errors at repository scale, or cost per accepted result; escalation
  evidence is not yet curated.
