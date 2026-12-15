+++
id = "advance-execution-verification"
title = "Advance research on orchestration and independent verification"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md"
kind = "research report"
date = "2026-12-11"
topics = ["verification", "orchestration"]
related = ["advance-governance-transfer-screen", "charcoal-test-strategy"]
+++

# Advance research on orchestration and independent verification

## Scope and currency

Checked 2026-12-14 at the pinned revision. The report combines fetched summaries, abstracts and inherited claims; these are not independent reproductions. For the evaluations below, artifact availability and functionality, independent reproduction, budgets, retries, total cost and human effort are unknown unless stated. Revisit when independent replications or later harness comparisons become available. Topics: [Verification](../../../TOPICS.md#verification), [Orchestration](../../../TOPICS.md#orchestration).

## Evidence

### Fresh verification context is not the same as a different provider

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L86-L97) summarizes *Who Verifies the Builder?*, a small preregistered evaluation of the combined builder-verifier system. A fresh-context verifier detected more seeded faults than the builder's own tests (p = 0.006). The report says a verifier from another provider did not add detection, but a later Advance note [corrects that wording](../governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence): the study tested the other provider's model only as a replacement verifier, never as an addition, and it detected fewer faults (85.1% against 95.4%) while also being the weaker model, so provider and capability are confounded. That correction re-reads the same study; it is not an independent study. Specification-first verification found most faults and surfaced ambiguous specifications; implementation-aware mutation, property and fuzz checks found a smaller distinct set.

The builder produced correct programs, so detection measured seeded faults rather than naturally occurring builder defects. The report says results concentrated in a few faults and one service; the later note instead places the effect in one third-party service plus the authors' own, with none in the third. Capability was confounded with provider, and a harness bug affected 282 of 323 invalid tests. The later note also reports that, on raw evidence, the release gate blocked a correct program in 14 of 15 units, so a fresh-context approver can over-reject. These limits prevent a general conclusion that same-model verification is superior or that fresh contexts prevent shared misreadings. The source does not specify the full attempt count, acceptance criteria, accepted outcomes or their reviewer. The study proposes a human-approved verification contract before coding, withheld assurance artifacts, counterexamples without test code, per-requirement reports and a human release decision; these are proposals, not demonstrated effects. For a requirement all authors may misread, the report proposes [human intent confirmation or external ground truth](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L99-L112).

### Filtering against buggy code can preserve the bug

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L88-L89) summarizes a test-generation study in which filtering kept tests passing on buggy code and discarded bug-revealing tests. The reported final suites validated bugs in 59.6% and 68.1% of cases for filtered tools, versus 4.2% for unfiltered Copilot. This evaluates test generators and their filtering on 287 student-written Python samples across four problems, not accepted engineering outcomes. The report does not give the denominator per tool, versions, full attempt counts or human acceptance; transfer to production repositories is uncertain.

### Valid tests can still miss simulated faults

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L90-L90) summarizes TestSuiteBench: for 165 command-line applications, the best agent-generated suite achieved a 55.5% mutation score, while reported test validity ranged from 78% to 96%. Mutation score measures detection of deliberately altered programs, not real defects; apparently valid tests can still miss those simulated faults. Four of six agents scored below 40%. This is a recent preprint as summarized in the report, not independently replicated there. Budgets, attempts and human acceptance are unknown; applicability to larger engineering systems is uncertain.

### Hidden tests trade off benchmark cheating and legitimate performance

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L91-L91) summarizes ImpossibleBench, which deliberately makes tests contradict the specification so that passing those tests counts as cheating. In those benchmark conditions, hiding tests nearly eliminated cheating but hurt legitimate performance; read-only tests blocked test edits but not other cheating. Small datasets and scaffold dependence limit transfer to ordinary development, where tests are not necessarily contradictory. The summary does not supply the denominators, budgets, attempt counts or human acceptance for this comparison.

This **extends** [Charcoal's account of a passing score rewarding wrong behavior](../../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior) with ImpossibleBench's reported access trade-off. [Advance, line 91](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L91) and [Charcoal, line 52](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L52) describe the same benchmark, not independent evidence. Charcoal also discusses a separate METR result.

### Current behavior as oracle targets regressions, not present defects

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L96-L96) summarizes Meta's ACH mutation-guided test generation for Kotlin using Llama 3.1 70B. A generated test had to fail on a simulated mutant missed by existing tests and pass on the original program. The report describes 10,795 classes and 571 privacy-hardening tests; engineers accepted 73% of tests in test-a-thons, not necessarily as merged code. Using current behavior as the oracle makes these regression guards rather than tests for defects already present in that behavior. Mutant relevance is hard to measure, and one industrial setting and model limit transfer. The report does not specify total attempts, review denominator, cost or effort.

This **extends** [Charcoal's distinction between test acceptance and production defects](../../charcoal/15-test-strategy.md#acceptance-of-generated-tests-is-not-a-production-defect-rate) with the original-program oracle's limitation. [Advance, line 96](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-verification/orchestration-verification-decision-models.md#L96) and [Charcoal, lines 44–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L44-L46) describe Foster et al.'s same Meta study, not independent evidence. Advance reports 10,795 classes; Charcoal reports 9,095 mutants. These are different quantities, not competing estimates.
