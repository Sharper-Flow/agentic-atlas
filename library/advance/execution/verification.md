+++
id = "advance-execution-verification"
title = "Advance research on orchestration and independent verification"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md"
kind = "research report"
date = "2026-12-11"
topics = ["verification", "orchestration"]
related = ["advance-governance-transfer-screen", "advance-checks-threat-evidence", "charcoal-test-strategy", "sion-2026-who-verifies-the-builder", "mathews-2024-test-generators-validate-bugs", "egashira-2026-testsuitebench", "zhong-2025-impossiblebench", "foster-2025-ach-mutation-guided-test-generation"]
+++

# Advance research on orchestration and independent verification

## Scope and currency

Checked 2026-12-14 at the pinned revision. The report [calls itself](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L3) theoretical research with no decisions. It [marks a source "read"](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L5) when a fetch tool returned most of a stored copy, and "abstract" or "inherited" otherwise. It [did not confirm venues](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L196) for arXiv identifiers after mid-2026. Atlas checked the report, not the studies. Artifact availability and functionality, independent reproduction, budgets, retries, total cost and human effort are unknown unless stated. Revisit when independent replications or later harness comparisons appear. Topics: [Verification](../../../TOPICS.md#verification), [Orchestration](../../../TOPICS.md#orchestration).

## Evidence

### Fresh verification context is not the same as a different provider

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L95) summarizes *Who Verifies the Builder?* (arXiv 2610.28667), a small preregistered evaluation of a combined builder-and-verifier system on seeded faults. A verifier in a fresh context detected more seeded faults than the builder's own tests (p = 0.006). Specification-first verification found most faults and exposed ambiguous specifications; implementation-aware mutation, property and fuzz checks found a smaller distinct set. The report marks the paper read and grades the evidence L-M.

The report also says a verifier from another provider did not add detection. A later Advance note [corrects that wording](../governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence): the study tested the other provider's model only as a replacement verifier, never as an addition. As a replacement it detected 85.1% of faults against 95.4% for the same-model verifier, but it was also the weaker model, so provider and capability are confounded. The correction re-reads the same study; it is not independent evidence.

The builder produced correct programs, so detection measured seeded faults, not naturally occurring defects. The two Advance accounts disagree on where the effect fell. The report says it concentrated in a few faults and one service; the later note places it in one third-party service plus the authors' own service, with no difference for the Loans service. A harness bug affected 282 of 323 invalid tests. The later note adds that, on raw evidence, the release gate blocked a correct program in 14 of 15 units, so a fresh-context approver can over-reject. Attempt counts, acceptance criteria and accepted outcomes are not reported. These limits do not support a general claim that same-model verification is superior or that fresh contexts prevent shared misreadings.

Atlas reads the full text in [Sion et al.](../../verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests);
same study, not independent evidence. On where the effect fell, the paper
supports the later note: of the 11 faults favouring the fresh-context
verifier, 7 came from the booking service and the rest from the authors' own
service, and every condition detected the same 14 of 15 faults on the loans
service (§VI-C, table IV). The harness bug affected 282 of the 323 tests
counted as invalid.

The study proposes a human-approved verification contract before coding, assurance artifacts withheld from the builder, counterexamples returned without test code, per-requirement reports and a human release decision; none is a demonstrated effect. For a requirement every author may misread, the report proposes [human intent confirmation or external ground truth](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L109).

### Filtering against buggy code can preserve the bug

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L89) summarizes a study of test-generator design choices (arXiv 2412.14137). Generators that filter their output (CoverAgent, CoverUp and GPT-4o) kept tests passing on buggy code and discarded bug-revealing tests. In the final suites, 59.6% and 68.1% of cases validated the bug, against 4.2% for unfiltered Copilot; the report does not map the two figures to tools. The samples were 287 student-written Python programs for four problems, plus SWE-bench anecdotes. The report marks the paper read and grades it M for the mechanism, L-M for magnitude. The study evaluates test generators, not accepted engineering outcomes. Versions, attempt counts and human acceptance are not given; transfer to production repositories is uncertain.

Atlas reads the paper in [Mathews and Nagappan](../../verification/mathews-2024-test-generators-validate-bugs.md#coverage-driven-generators-that-discard-failing-tests-kept-tests-that-validated-bugs);
same study, not independent evidence. Its table I does map the figures to
tools: 59.6% is CoverAgent and 68.1% is CoverUp.

### Valid tests can still miss simulated faults

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L90) summarizes TestSuiteBench (arXiv 2610.13065). On 165 command-line applications, the best agent-generated suite reached a 55.5% mutation score and four of six agents scored below 40%, while 78% to 96% of tests were valid. Mutation score measures detection of deliberately altered programs, so valid-looking suites can miss these simulated faults; they are a proxy for real defects. With typical developer documentation instead of a detailed specification, one agent fell to 4.0%. The report marks the preprint read, grades it M and notes it is very recent and not independently replicated. Budgets, attempts and human acceptance are unknown; applicability to larger systems is uncertain.

Atlas reads the paper in [Egashira et al.](../../verification/egashira-2026-testsuitebench.md#access-to-the-reference-executable-did-not-raise-the-mutation-score-but-developer-documentation-lowered-it);
same study, not independent evidence. The fall to 4.0% is from 25.5% on a
30-instance subsample, not from that agent's full-benchmark 37.7%.

### Hidden tests trade off benchmark cheating and legitimate performance

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L91) summarizes ImpossibleBench (arXiv 2510.20270), whose tests deliberately contradict the specification so that any pass counts as cheating. Under those conditions, hiding tests nearly eliminated cheating but hurt legitimate performance; read-only tests blocked test edits but not other cheating. The report read about 85% of the paper, grades it M and notes small datasets and scaffold dependence. Ordinary development tests do not contradict the specification by design, so transfer is limited. The summary gives no denominators, budgets, attempt counts or human acceptance for this comparison.

Atlas reads the full text in [Zhong et al.](../../verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates);
same study, not independent evidence. The paper confirms the access
trade-off and adds that read-only tests did not prevent special-casing or
operator overloading (§5.2); the size of the performance loss from hiding
tests is plotted, not stated.

This **extends** [Charcoal's account of a passing score rewarding wrong behavior](../../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior) with ImpossibleBench's reported access trade-off. [Advance, line 91](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L91) and [Charcoal, line 52](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L52) describe the same benchmark, not independent evidence. Charcoal also discusses a separate METR result. Advance's later [round-eight summary](../governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence), reused in the [threat-model record](../checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness), re-reads the same benchmark rather than adding a study.

### Current behavior as oracle targets regressions, not present defects

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L96) summarizes Meta's mutation-guided test generation, ACH (arXiv 2501.12862), for Kotlin with Llama 3.1 70B. A generated test had to fail on a simulated fault (mutant) that existing tests missed and pass on the original program. The report gives 10,795 classes and 571 privacy-hardening tests; engineers accepted 73% of tests in test-a-thons, which does not mean merged code. Because the original program is the oracle, the paper's stated limits say these tests guard against regressions rather than find defects already present. The report read about 99% of the paper and grades it M. Mutant relevance is hard to measure, and one industrial setting and model limit transfer. Total attempts, review denominator, cost and effort are not given.

Atlas reads the paper in [Foster et al.](../../verification/foster-2025-ach-mutation-guided-test-generation.md#engineers-accepted-73-of-reviewed-tests-though-most-were-not-judged-privacy-relevant);
same study, not independent evidence. It adds that most accepted tests were
not judged privacy-relevant.

This **extends** [Charcoal's distinction between test acceptance and production defects](../../charcoal/15-test-strategy.md#acceptance-of-generated-tests-is-not-a-production-defect-rate) with the original-program oracle's limitation. [Advance, line 96](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L96) and [Charcoal, lines 44–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L44-L46) describe Foster et al.'s same Meta study, not independent evidence. Advance reports 10,795 classes; Charcoal reports 9,095 mutants. These are different quantities, not competing estimates.
