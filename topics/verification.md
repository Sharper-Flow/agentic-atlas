# Verification

[Subject map](../TOPICS.md#verification) — How are results independently checked and escalated?

Start with the [feedback and acceptance synthesis](../syntheses/feedback-and-acceptance.md), then the [open question on independent checking and escalation](../questions/questions.md#how-are-results-independently-checked-and-escalated).

For reviewer choice and timing, see the [review placement synthesis](../syntheses/review-placement.md) and the narrower [open question on placement and independence](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent). The synthesis identifies no direct comparison of review placements in its curated sources.

## Specify and check the result

- [Task briefs: outcome and proof](../library/charcoal/01-task-briefs.md)
- [Architecture documentation: changes and invariants](../library/charcoal/06-architecture-documentation.md)
- [Research and elicitation: carry answers into the specification](../library/charcoal/08-research-and-elicitation-loops.md)
- [Elicitation methods: checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Test strategy: implementation feedback and acceptance](../library/charcoal/15-test-strategy.md)
- [Static checks: diagnostic feedback](../library/charcoal/13-static-checks.md)

## Interpret checks and their limits

- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Agent tooling: selection and feedback](../library/charcoal/10-agent-tooling.md)
- [Multi-agent failures: handoffs, stopping and verification](../library/charcoal/18-multi-agent-failures.md)
- [OpenCode 2.4.1: what a before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md)
- [Charcoal’s source register and verification limits](../library/charcoal/sources.md)
- Contracts: [GNU grep exit status](../library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception) and [MCP error channels](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors).
- Proposal: [interpret a CLI nonzero exit](../patterns/agent-pitfalls.md#cli-a-nonzero-exit-is-treated-as-a-failed-operation).
- Practitioner guidance: [CLI output streams](../library/cli-interface-guidelines.md#cli-guidelines-recommend-a-parser-and-separated-output-streams), [exit codes](../library/cli-interface-guidelines.md#cli-guidelines-recommend-success-and-failure-exit-codes) and [noninteractive input](../library/cli-interface-guidelines.md#cli-guidelines-recommend-noninteractive-input-behavior). These recommendations are not universal command contracts.
- Capability-design proposals: [choosing a CLI tool](../patterns/capability-design.md#cli-tool) and [choosing an MCP tool](../patterns/capability-design.md#mcp-tool).

## Review size and timing

- Cisco: [report](../library/code-review/cohen-2006-cisco-largest-case-study.md), [study chapter](../library/code-review/cohen-cisco-case-study-chapter.md) and [critique](../library/code-review/aptekar-cassels-2017-bogus-code-review-study.md).
- Experiments: [small changes](../library/code-review/baum-2019-working-memory-change-ordering.md) and [change decomposition](../library/code-review/di-biase-2019-change-decomposition.md).
- Late-fix costs: [defect reduction list](../library/code-review/boehm-basili-2001-defect-reduction-top-10.md) and [delayed issue effect](../library/code-review/menzies-2017-delayed-issue-effect.md).

## Does a check made apart from the builder catch more?

The [independent verification synthesis](../syntheses/independent-verification.md) compares the builder's own tests with separately made checks.

- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md): a fresh-context verifier found more seeded faults; another provider's verifier did not add detection.
- [Test generators validated bugs](../library/verification/mathews-2024-test-generators-validate-bugs.md) when they kept only tests passing on the current code.
- [ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md): agents passed tests that contradicted the specification; prompt, access, abort and monitor controls each closed only some routes.
- [TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md): suites written from specifications were valid but weak.
- [Correlated errors](../library/verification/kim-2025-correlated-errors.md): different models shared wrong answers well above chance, outside code.
- [Mutation-guided tests at Meta](../library/verification/foster-2025-ach-mutation-guided-test-generation.md) guard regressions, with current behaviour as the oracle.

## Human and model reviewers

- [Developers as managers](../library/human-supervision/chou-developers-as-managers.md) observes prompt-linked checking in workplace sessions, but cannot establish correctness or later checks.
- [Review mandate](../library/human-supervision/he-review-mandate.md) reports falling human review coverage and rising reviewer load at one enterprise, not review quality.
- [Cognitive forcing](../library/human-supervision/bucinca-cognitive-forcing.md) reports less agreement with wrong suggestions in a simulated decision aid, without restoring unaided accuracy on those items.
- [Beginners and generated code](../library/human-supervision/zi-beginners-llm-code.md) compares students' prompt and generated-code output predictions, not expert review.
- [AutoAnalysis](../library/human-supervision/vaccaro-autoanalysis.md) synthesizes generative-AI collaboration studies; its AI-alone subset may not represent the full corpus.
- [Jagged frontier](../library/human-supervision/dellacqua-jagged-frontier.md) reports lower assisted correctness but greater persuasiveness on one preselected consultant task.
- Human review: [Microsoft](../library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google](../library/code-review/sadowski-2018-code-review-at-google.md), [convergent practices](../library/code-review/rigby-bird-2013-convergent-review-practices.md) and [coverage, discussion and expertise](../library/code-review/mcintosh-2016-review-practices-software-quality.md).
- Self-review and independence: [intrinsic self-correction](../library/code-review/huang-2024-llms-cannot-self-correct.md), [self-correction survey](../library/code-review/kamoi-2024-when-llms-self-correct.md), [self-preference](../library/code-review/panickssery-2024-self-preference.md), [cross-model review](../library/code-review/xiang-2026-cross-model-code-review.md) and [MapCoder debugging](../library/code-review/islam-2024-mapcoder.md).
- AI review at the pull request: [AutoCommenter](../library/code-review/vijayvergiya-2024-autocommenter.md), [CodeRabbit feedback](../library/code-review/lin-2026-coderabbit-reviews-in-the-wild.md) and [Claude Code reviewer placement](../library/code-review/claude-code-best-practices-review.md).

## First-hand cases and lessons

- Cases: [unresolvable test ID](../experiences/advance-evidence-handoff.md), [review baseline digest](../experiences/concord-review-baseline.md), [inferred check results](../experiences/goost-contract-checks.md), [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- Lessons: [check the grader](../lessons/check-the-grader.md) and [transport evidence identity](../lessons/transport-evidence-identity.md).

## Adjacent guides

[Intent](intent.md) · [Orchestration](orchestration.md) · [Human supervision](human-supervision.md) · [Cost and models](cost-and-models.md)
