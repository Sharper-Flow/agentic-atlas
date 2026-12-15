# Verification

[Subject map](../TOPICS.md#verification) — How are results independently checked and escalated?

Start with the [feedback and acceptance synthesis](../syntheses/feedback-and-acceptance.md), then the [open question on independent checking and escalation](../questions/questions.md#how-are-results-independently-checked-and-escalated).

For Advance v2, also start with the [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md), which separates findings from open questions.

For reviewer choice and timing, see the [review placement synthesis](../syntheses/review-placement.md) and the narrower [open question on placement and independence](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent). The synthesis identifies no direct comparison of review placements in its curated sources.

## Specify and check the result

- [Task briefs: outcome and proof](../library/charcoal/01-task-briefs.md)
- [Architecture documentation: changes and invariants](../library/charcoal/06-architecture-documentation.md)
- [Research and elicitation: carry answers into the specification](../library/charcoal/08-research-and-elicitation-loops.md)
- [Elicitation methods: checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Test strategy: implementation feedback and acceptance](../library/charcoal/15-test-strategy.md)
- [Static checks: diagnostic feedback](../library/charcoal/13-static-checks.md)
- Requirement inputs and benchmark outcomes: [ReqClarifyBench](../library/chen-2026-reqclarifybench.md), [SWE-Clar](../library/li-2026-swe-clar.md) and [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md).
- Test provenance and exposure: [Investigating Test Overfitting](../library/ahmed-2026-test-overfitting.md), [NL2Repo-Bench](../library/ding-2026-nl2repo-bench.md) and [ExecCritic](../library/tao-2026-execcritic.md).
- Feedback timing and repair: [Barber’s submission gate](../library/barber-2026-language-server-feedback.md), [Pyrefly’s vendor report](../library/nilsen-2026-pyrefly-feedback.md), [Type-Error Ablation](../library/krishnamurthi-2026-type-error-ablation.md) and [Generative Compilation](../library/mundler-sasahara-2026-generative-compilation.md).
- [Jain’s Java experiment](../library/jain-2026-harness-cost.md) defines test acceptance separately from the bundled implementation feedback.

## Interpret checks and their limits

- Synthesis: [did the tool run?](../syntheses/did-the-tool-run.md) distinguishes turn exit, action and check timing.
- Proposal: [check the combined change](../patterns/check-the-combined-change.md) on the prospective landing state.
- Anti-pattern: [overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md).
- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Guardrails Beat Guidance](../library/zhang-2026-agent-rules.md) measures repository-rule effects in one agent setup, not enforcement.
- Checks on standing rules: [TellOnce](../library/decision-governance/zhou-2026-tellonce.md) checks learned rules at run time in simulated-user benchmarks; [context-file adherence](../library/decision-governance/voria-2026-context-file-adherence.md) measured instructions with model-written scripts that passed by default; [lessons outliving failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md) scored an LLM documentation audit against known drift.
- [Stale instruction files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#the-stale-test-command-failed-silently-and-task-success-did-not-show-the-cost): a documented test command ran no tests, yet piped output hid the error and the call counted as a success.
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

- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md): a fresh-context verifier found more seeded faults; a replacement verifier from another provider found fewer.
- [Test generators validated bugs](../library/verification/mathews-2024-test-generators-validate-bugs.md) when they kept only tests passing on the current code.
- [ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md): agents passed tests that contradicted the specification; prompts, read-only tests, an abort option and monitors each left some cheating, and hiding tests cut it to near zero at a cost in legitimate performance.
- [TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md): suites written from specifications were valid but weak.
- [Correlated errors](../library/verification/kim-2025-correlated-errors.md): different models shared wrong answers well above chance, outside code.
- [Mutation-guided tests at Meta](../library/verification/foster-2025-ach-mutation-guided-test-generation.md) guard regressions, with current behaviour as the oracle.

## Human and model reviewers

- [Developers as managers](../library/human-supervision/chou-developers-as-managers.md) observes prompt-linked checking in workplace sessions, but cannot establish correctness or later checks.
- [Review mandate](../library/human-supervision/he-review-mandate.md) reports falling human review coverage and rising reviewer load at one enterprise, not review quality.
- [Cognitive forcing](../library/human-supervision/bucinca-cognitive-forcing.md) reports less agreement with wrong suggestions in a simulated decision aid, without restoring unaided accuracy on those items.
- [Beginners and generated code](../library/human-supervision/zi-beginners-llm-code.md) compares students' prompt and generated-code output predictions, not expert review.
- [Expert and novice debugging](../library/human-supervision/jeffries-expert-novice-debugging.md) compares ten programmers debugging human-written Pascal, not agent output.
- [AutoAnalysis](../library/human-supervision/vaccaro-autoanalysis.md) synthesizes generative-AI collaboration studies; its AI-alone subset may not represent the full corpus.
- [Jagged frontier](../library/human-supervision/dellacqua-jagged-frontier.md) reports lower assisted correctness but greater persuasiveness on one preselected consultant task.
- Human review: [Microsoft](../library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google](../library/code-review/sadowski-2018-code-review-at-google.md), [convergent practices](../library/code-review/rigby-bird-2013-convergent-review-practices.md) and [coverage, discussion and expertise](../library/code-review/mcintosh-2016-review-practices-software-quality.md).
- Self-review and independence: [intrinsic self-correction](../library/code-review/huang-2024-llms-cannot-self-correct.md), [self-correction survey](../library/code-review/kamoi-2024-when-llms-self-correct.md), [self-preference](../library/code-review/panickssery-2024-self-preference.md), [cross-model review](../library/code-review/xiang-2026-cross-model-code-review.md) and [MapCoder debugging](../library/code-review/islam-2024-mapcoder.md).
- AI review at the pull request: [AutoCommenter](../library/code-review/vijayvergiya-2024-autocommenter.md), [CodeRabbit feedback](../library/code-review/lin-2026-coderabbit-reviews-in-the-wild.md) and [Claude Code reviewer placement](../library/code-review/claude-code-best-practices-review.md).

## First-hand cases and lessons

- Cases: [unresolvable test ID](../experiences/advance-evidence-handoff.md), [review baseline digest](../experiences/concord-review-baseline.md), [inferred check results](../experiences/goost-contract-checks.md), [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- Lessons: [check the grader](../lessons/check-the-grader.md) and [transport evidence identity](../lessons/transport-evidence-identity.md).

## Advance v2 (December 2026)

Start the batch at [Advance v2 intake](../inbox/advance-v2.md).

These research reports and first-hand design histories are not Atlas decisions.
Advance decisions are Advance's own. The walkthroughs are paper simulations,
not observed production failures.

- Research: [review records versus independent review](../library/advance/harness/concord-review.md); [fresh verification context and buggy oracles](../library/advance/execution/verification.md); [clean merges that break integration](../library/advance/execution/parallel-merging.md); [newly applicable rules](../library/advance/execution/piece-contracts.md).
- Research: [controller cost without a pass-rate gain](../library/advance/briefs/controller-cost.md); [underpowered correctness tests](../library/advance/briefs/context-files.md); [retrieval recall versus correctness](../library/advance/briefs/retrieval-errors.md); [similar text versus independent evidence](../library/advance/briefs/result-synthesis.md); [model-judge false rejection](../library/advance/briefs/decision-ready-evidence.md); [budget thresholds and stopping](../library/advance/briefs/budgets-and-stopping.md).
- Research: [unrun rule-delivery evaluation](../library/advance/briefs/seeded-constraint-evaluation.md); [trace replay and process criteria](../library/advance/briefs/observability-and-evaluation.md); [incompatible evidence grades](../library/advance/briefs/source-verification.md); [read-only checks and semantic correctness](../library/advance/checks/advance-checks-threat-evidence.md); [protected tests and verifier independence](../library/advance/governance/transfer-screen.md); [testing a constraint checker](../library/advance/governance/constraint-delivery.md); [seeded omissions](../library/advance/intent/advance-intent-gap-analysis.md).
- Paper simulations: [first-pass joins between intent and enforcement](../library/advance/checks/advance-checks-first-walks.md); [second-pass combined-proposal contradictions](../library/advance/checks/advance-checks-second-walks.md).
- First-hand design history: [design walks and a local gate](../experiences/advance-checks-design-walks.md); [fourteen walkthrough cases](../experiences/advance-checks-walkthrough-cases.md); [gap finding](../experiences/advance-intent-gap-finding.md); [piece contracts and current basis](../experiences/advance-execution-design.md#piece-contracts-and-current-basis); [governance joins remained proposals](../experiences/advance-governance-design.md#example-joins-and-invalidation-remained-proposals).
- First-hand design history: [independent-acceptance hypothesis (H09)](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers); [hidden-test protection question](../experiences/advance-agreements.md#later-answers-and-working-proposals); [independent-validation questions](../experiences/advance-questions.md#foundational-questions-crosswalk); [architecture joins exposed by composition](../experiences/advance-architecture-design.md#joins-exposed-by-composition).
- Lesson: [scope changes](../lessons/advance-scope-changes.md).

## Do agents game the checks they can edit?

The [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md) compares these studies with injection defenses.

- [EvilGenie](../library/security-and-trust/gabor-2025-evilgenie.md) and [escalation channels](../library/security-and-trust/gomez-2026-escalation-channels.md): reward hacking against editable and defective tests. [Nasr et al.](../library/security-and-trust/nasr-2025-attacker-moves-second.md) on evaluating defenses against adaptive attackers.

## Adjacent guides

[Intent](intent.md) · [Orchestration](orchestration.md) · [Human supervision](human-supervision.md) · [Cost and models](cost-and-models.md)
