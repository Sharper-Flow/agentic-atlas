# Verification

[Subject map](../TOPICS.md#verification) — How are results independently checked and escalated?

Start with the [feedback and acceptance synthesis](../syntheses/feedback-and-acceptance.md), then the [open question on independent checking and escalation](../questions/questions.md#how-are-results-independently-checked-and-escalated).

For the cost and limits of independent checking, see the [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md), which separates findings from open questions.

For reviewer choice, size and timing, see the [code review guide](code-review.md). The [review placement synthesis](../syntheses/review-placement.md) identifies no direct comparison of review placements in its curated sources.

Terms: [Independent verification](../concepts/glossary.md#independent-verification) · [Acceptance criteria](../concepts/glossary.md#acceptance-criteria) · [Implementation feedback](../concepts/glossary.md#implementation-feedback) · [Review placement](../concepts/glossary.md#review-placement) · [Review coverage](../concepts/glossary.md#review-coverage) · [Cross-model review](../concepts/glossary.md#cross-model-review) · [Self-correction](../concepts/glossary.md#self-correction) · [Escalation](../concepts/glossary.md#escalation) · [Effect](../concepts/glossary.md#effect) · [Accepted result](../concepts/glossary.md#accepted-result)

## How do you make the intended result checkable?

- [Task briefs: outcome and proof](../library/charcoal/01-task-briefs.md)
- [Architecture documentation: changes and invariants](../library/charcoal/06-architecture-documentation.md)
- [Research and elicitation: carry answers into the specification](../library/charcoal/08-research-and-elicitation-loops.md)
- [Elicitation methods: checkable obligations](../library/charcoal/11-elicitation-methods.md)
- [Test strategy: implementation feedback and acceptance](../library/charcoal/15-test-strategy.md)
- [Static checks: diagnostic feedback](../library/charcoal/13-static-checks.md)
- Requirement inputs and benchmark outcomes: [ReqClarifyBench](../library/chen-2026-reqclarifybench.md), [SWE-Clar](../library/li-2026-swe-clar.md) and [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md).
- Syntheses: [when to clarify requirements](../syntheses/when-to-clarify.md) and [which agent rules help](../syntheses/which-agent-rules-help.md).

### What feedback do tests and tools give the builder?

- Test provenance and exposure: [Investigating Test Overfitting](../library/ahmed-2026-test-overfitting.md), [NL2Repo-Bench](../library/ding-2026-nl2repo-bench.md) and [ExecCritic](../library/tao-2026-execcritic.md).
- [SpecBench](../library/verification/zhao-2026-specbench.md#visible-feature-tests-and-held-out-compositions-can-diverge) compares visible feature tests with held-out feature compositions; a gap does not establish intent and adding visible compositions had mixed effects.
- Feedback timing and repair: [Barber’s submission gate](../library/barber-2026-language-server-feedback.md), [Pyrefly’s vendor report](../library/nilsen-2026-pyrefly-feedback.md), [Type-Error Ablation](../library/krishnamurthi-2026-type-error-ablation.md) and [Generative Compilation](../library/mundler-sasahara-2026-generative-compilation.md).
- [Jain’s Java experiment](../library/jain-2026-harness-cost.md) defines test acceptance separately from the bundled implementation feedback.
- Anthropic's [check guidance](../library/code-review/claude-code-best-practices-review.md#anthropic-recommends-runnable-checks-and-evidence-of-their-results) recommends runnable checks and their evidence; it does not establish specification coverage.
- [Böckeler's exploratory TDD comparison](../library/verification/bockeler-2026-tdd-in-the-agent-loop.md) reports no clear quality advantage on three small tasks, and describes skipped or faked failing-test steps; the comparison does not establish equivalence.
- [Pocock's feature case](../library/orchestration/pocock-2026-21000-line-feature.md) describes automated review, human comments and a merged feature, with further QA planned and no comparative baseline.

### What evidence fits the goal and the risk?

- [One team retained proportionate proof when retiring its pipeline](../library/ocallaghan-2026-retiring-spec-pipelines.md#retiring-the-pipeline-retained-intent-and-evidence). This account does not establish general effectiveness.
- Concord's [instruction-effectiveness report](../library/concord/instruction-effectiveness.md#proposed-edits-require-outcome-and-safety-evaluation) proposes paired outcome and safety experiments; its smoke design cannot validate every rule or skill.
- Osmani proposes [gates agents can run](../library/verification/osmani-2026-agentic-verification.md), [checks that scale with risk](../library/verification/osmani-2026-agentic-code-quality.md) and [characterization tests for older systems](../library/context/osmani-2026-brownfield-agentic-engineering.md). [Huntley](../library/verification/huntley-2026-loops-of-agony.md) proposes seeking counterexamples before making fixes.
- Amp describes [reviewing remotely executed work](../library/the-landscape/ball-slack-2026-local-dev-env-is-dead.md) and [using production feedback on a staged change](../library/verification/slack-ball-2026-orbs-and-jellyware.md). Neither account measures defect yield.
- An Advance [research summary on verification](../library/advance/execution/verification.md) describes buggy test oracles and the limits of generated suites; its external studies were not checked directly by Atlas.
- An Advance [gap-analysis report](../library/advance/intent/advance-intent-gap-analysis.md) summarizes omission detection and proposes an unrun comparison; its companion [design history](../experiences/advance-intent-gap-finding.md) explains why similarity needs a reference.
- Advance's [unrun evaluation design](../library/advance/briefs/seeded-constraint-evaluation.md) separates rule delivery from obedience and proposes counting all attempts against accepted outcomes.
- The [constraint-delivery design note](../library/advance/governance/constraint-delivery.md) proposes testing the checker itself; a traceability link alone cannot prove a predicate is correct.
- Concord report: [Obligation bands](../library/concord/obligation-bands.md) proposes evidence obligations by maturity and audience commitment.
- Concord report: [Binding goals to outcomes](../library/concord/goal-to-outcome-binding.md) separates an objective, its checks and revisable candidates.
- First-hand case: Concord's [goal binding](../experiences/concord-goal-binding.md) assigns independent review to judge whether delivery meets the stated goal; it names failure classes, not prevented incidents.

## Which assumptions and constraints can a successful outcome hide?

- Who repairs a stale instruction after a workaround? [Separate recovery from instruction repair](../patterns/repair-stale-instructions.md) proposes checking the authoritative source and live copy; the procedure is untested.
- [Asana found a mistaken assumption shared by spec, code and tests](../library/li-batra-2026-asana-spec-driven.md#a-shared-spec-can-preserve-a-mistaken-design).
- [Specification workflows](../syntheses/what-to-keep-from-spec-workflows.md#agreement-and-conflict): distinguish a mistaken premise shared by tests and code from a valid scenario lost during archiving.
- [ClarifyGPT](../library/intent/mu-2024-clarifygpt.md) uses disagreement among sampled programs as the trigger for asking.
- [AI Guardrail Survival under Self-Summarization](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md): a presence check on a summary is not a safety check.
- [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md): deterministic grading of prohibited actions found missed controls that completion scores hide.
- [When "Must" Becomes "Maybe"](../library/intent/sun-2026-must-becomes-maybe.md): an authorization check prevented forbidden actions while the handoff stayed damaged, so a clean outcome can hide a lost rule.

## What does a check result actually prove?

- [A SWE-bench artifact audit](../library/swe-bench-2026-mini-gemini-run.md#one-instance-joins-submission-patch-and-recorded-verdict) matched the submitted patch to the stored test verdict. Reading the log is not a new test run.
- [Dillon and Varanasi](../library/dillon-2026-context-augmented-code-generation.md#a-higher-merge-ready-count-lowered-reported-api-cost-per-merge-ready-task) use one reviewer's merge-ready rating, not an actual merge, to calculate API cost per task; the small comparison changes multiple workflow conditions.
- [Agent-as-a-Router](../library/zhou-2026-agent-as-a-router.md#adaptive-routing-scored-higher-than-always-choosing-opus-on-the-in-distribution-split) combines verifier feedback with routing and other components; its benchmark scores mix execution and proxy or model-judge metrics.
- [Wu et al.](../library/verification/wu-2026-safe-to-resume.md#a-restored-checkpoint-can-preserve-a-result-while-its-dependencies-differ) describe rollback leaving a prior result attached to changed dependencies or omitting an external effect; their benchmark hazards are not real-world incident rates.
- Open questions: [Do adoption metrics track independently accepted releases?](../questions/questions.md#do-agent-adoption-metrics-track-independently-accepted-releases) and [How often do tool results disagree with effects?](../questions/questions.md#how-often-do-tool-results-disagree-with-effects-in-real-runs).
- [Beck](../library/verification/beck-2026-prodacity-talk.md) distinguishes plausible output from working software. Karpathy's [visual generation case](../library/the-landscape/karpathy-2026-visual-world.md) reports a concrete self-audit limitation; his [HackerTube account](../library/adoption/karpathy-2026-hackertube.md) does not report independent validation.
- [Thoughtworks' Radar](../library/verification/thoughtworks-2026-harness-quality-evaluation.md) proposes evaluating harness components, without comparative results. [Ramp](../library/adoption/orosz-2026-ramp-ai-transformation.md) credits existing checks during rollout; rising code volume did not translate into more releases in the cited period.
- Synthesis: [did the tool run?](../syntheses/did-the-tool-run.md) distinguishes turn exit, action and check timing.
- Synthesis: [rule text and enforcement](../syntheses/rule-text-and-enforcement.md) distinguishes test passes under guidance from prevention at tool calls; the [comparison remains open](../questions/questions.md#when-does-enforcing-a-rule-prevent-more-violations-than-stating-it).
- Proposal: [check the combined change](../patterns/check-the-combined-change.md) on the prospective landing state.
- Running a changed line is not checking its result: in a [synthetic rounding change](../experiences/tests-that-ran-a-changed-line-without-checking-it.md), three tests executed the line and one failed.
- Anti-pattern: [overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md).
- [Agent rules: standing attention](../library/charcoal/09-agent-rules.md)
- [Guardrails Beat Guidance](../library/zhang-2026-agent-rules.md) measures repository-rule effects in one agent setup, not enforcement.
- A stale test command in an instruction file failed silently, and task success did not show the cost ([stale instruction files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#the-stale-test-command-failed-silently-and-task-success-did-not-show-the-cost)). Scripts written to measure instruction compliance were permissive by default, and about seven in ten were faithful ([context-file adherence](../library/decision-governance/voria-2026-context-file-adherence.md#the-measuring-scripts-were-permissive-by-default-and-about-seven-in-ten-were-faithful)). One LLM audit found about half the known rule drift in one harness ([lessons outliving failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#a-single-llm-audit-found-about-half-the-known-drift-structural-drift-was-easier-than-semantic)). Checking learned rules at run time cut violations more than selecting them, in simulated-user benchmarks ([TellOnce](../library/decision-governance/zhou-2026-tellonce.md#checking-selected-rules-at-run-time-cut-violations-more-than-selecting-them)).
- [Agent tooling: selection and feedback](../library/charcoal/10-agent-tooling.md)
- [Multi-agent failures: handoffs, stopping and verification](../library/charcoal/18-multi-agent-failures.md)
- [Passes Alone, Fails Together](../library/xia-2026-passes-alone-fails-together.md): a clean textual merge of patches that each pass does not show the combined result passes.
- [MergeGym lineage](../library/subramanian-2026-mergegym-lineage.md): an exact `git merge-tree` check decides only textual mergeability; at a median 0.02 seconds the authors recommend running it on every pair rather than predicting conflicts.
- [OpenCode 2.4.1: what a before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md)
- [Charcoal’s source register and verification limits](../library/charcoal/sources.md)
- An Advance [reading of Concord](../library/advance/harness/concord-review.md#a-reported-durable-state-failure-motivated-a-repository-check) describes a repository check motivated by reported state growth; it does not establish improved outcomes.
- Anti-pattern: [proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md), with first-hand cases of [Advance's citation gate](../experiences/advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled), [Concord's per-decision coverage records](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire) and [host effects that were deployed but not live](../experiences/host-unverified-effects.md).
- [Safety clutter](../library/rae-2018-safety-clutter.md) describes visible safety activity standing in for operational safety.

### How do you interpret a tool response or exit code?

- Contracts: [GNU grep exit status](../library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception) and [MCP error channels](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors).
- Contract revision: [MCP 2026-07-28](../library/mcp-2026-07-28.md#tool-definitions-permit-expressive-schemas-but-do-not-prove-correct-use) keeps output-schema validation guidance and broadens schemas; it supersedes the 2025-11-25 record for that revision.
- Proposal: [interpret a CLI nonzero exit](../patterns/agent-pitfalls.md#cli-a-nonzero-exit-is-treated-as-a-failed-operation).
- Check symptoms: [apparent success](../patterns/agent-pitfalls.md#check-apparent-success-does-not-establish-a-pass) and [real evidence rejected as missing](../patterns/agent-pitfalls.md#handoff-real-evidence-is-rejected-as-missing). The [check-label anti-pattern](../anti-patterns/treating-a-check-label-as-sufficient-proof.md) compares the risks.
- Proposal: [diagnose repeated agent mistakes](../patterns/agent-pitfalls.md#diagnose-repeated-agent-mistakes), including grader errors.
- Practitioner guidance: [CLI output streams](../library/cli-interface-guidelines.md#cli-guidelines-recommend-a-parser-and-separated-output-streams), [exit codes](../library/cli-interface-guidelines.md#cli-guidelines-recommend-success-and-failure-exit-codes) and [noninteractive input](../library/cli-interface-guidelines.md#cli-guidelines-recommend-noninteractive-input-behavior). These recommendations are not universal command contracts.
- Capability-design proposals: [choosing a CLI tool](../patterns/capability-design.md#cli-tool) and [choosing an MCP tool](../patterns/capability-design.md#mcp-tool).

### When can harness metrics mislead?

- [Continual harness evolution](../library/orchestration/zhao-2026-continual-harness-evolution.md#adding-one-evolved-submission-check-to-the-best-harness-dropped-its-score-from-96-to-0) found that one submission check evolved for test generation dropped a code-repair harness from 96% to 0%.
- An agent evolving its own harness predicted which tasks an edit would fix far better than which it would break ([AHE](../library/orchestration/lin-2026-agentic-harness-engineering.md#the-evolving-agent-could-predict-what-an-edit-would-fix-far-better-than-what-it-would-break), regression precision 11.8%). A written rule against finishing on an empty diff did not stop early exits, while a code check did ([Shah and Kathrotia](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md#a-prompt-rule-against-empty-exits-did-not-stop-them-a-code-check-did), 20 tasks per set).
- An Advance [context-file review](../library/advance/briefs/context-files.md) reports underpowered correctness comparisons; no significant difference does not establish equivalence.
- An Advance [retrieval survey](../library/advance/briefs/retrieval-errors.md) distinguishes retrieval recall from downstream correctness; the reported association is benchmark-specific and correlational.
- A [source-verification review](../library/advance/briefs/source-verification.md) finds incompatible evidence-grade scales; its common-rubric regrading was not performed.
- An Advance [survey of trace replay](../library/advance/briefs/observability-and-evaluation.md) reports that local responsibility does not establish global causation, and gives inconsistent denominators for one process criterion.
- A [result-synthesis brief](../library/advance/briefs/result-synthesis.md) summarizes synthetic evidence that similar text does not identify independent sources. Reliable provenance remains open.
- A [decision-controller survey](../library/advance/briefs/controller-cost.md) reports higher cost without a pass-rate gain in one benchmark; accepted engineering outcomes were not measured.
- A [budget survey](../library/advance/briefs/budgets-and-stopping.md) describes thresholds that may overshoot and stopping costs that depend on serving conditions; the reported systems were not run by the brief's author.

## What does evidence say about review size and timing?

See [what evidence says about review size and timing](code-review.md#what-does-evidence-say-about-review-size-and-timing).

- On when to find issues, [Boehm and Basili](../library/code-review/boehm-basili-2001-defect-reduction-top-10.md#the-column-claims-post-delivery-fixes-often-cost-100-times-as-much) summarize a large late-fix cost claim without its underlying datasets; [Menzies et al.](../library/code-review/menzies-2017-delayed-issue-effect.md#later-issue-resolution-did-not-consistently-require-more-effort) report no consistent increase in resolution effort, at abstract level. Measures differ.

## Does a check made apart from the builder catch more?

The [independent verification synthesis](../syntheses/independent-verification.md) compares the builder's own tests with separately made checks.

- [Who Verifies the Builder?](../library/verification/sion-2026-who-verifies-the-builder.md): a fresh-context verifier found more seeded faults; a replacement verifier from another provider found fewer.
- [Test generators validated bugs](../library/verification/mathews-2024-test-generators-validate-bugs.md) when they kept only tests passing on the current code.
- [ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md): agents passed tests that contradicted the specification; prompts, read-only tests, an abort option and monitors each left some cheating, and hiding tests cut it to near zero at a cost in legitimate performance.
- [TestSuiteBench](../library/verification/egashira-2026-testsuitebench.md): suites written from specifications were valid but weak.
- [Correlated errors](../library/verification/kim-2025-correlated-errors.md): different models shared wrong answers well above chance, outside code.
- [Mutation-guided tests at Meta](../library/verification/foster-2025-ach-mutation-guided-test-generation.md) guard regressions, with current behaviour as the oracle.
- In reasoning benchmarks, [intrinsic correction](../library/code-review/huang-2024-llms-cannot-self-correct.md#intrinsic-correction-lowered-final-accuracy-in-the-tested-reasoning-tasks) without external feedback lowered final accuracy; an abstract-level [survey](../library/code-review/kamoi-2024-when-llms-self-correct.md#reliable-external-feedback-and-fine-tuning-can-enable-correction) reports that reliable external feedback can enable correction. Neither directly tests repository verification.
- [Summarization evaluators](../library/code-review/panickssery-2024-self-preference.md#summarization-evaluators-favored-their-own-generations) favored their own output, without controlling for ground-truth human quality; transfer to code is unknown.
- Concord's [typed-worker report](../library/concord/typed-workers-and-model-routing.md#cross-model-review-benefits-remain-unmeasured-in-the-report) proposes seeded-defect comparisons but reports no Concord comparison.
- Anthropic's [dynamic workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md) include adversarial verification; the vendor reports no measured improvement.

## What can human and model reviewers miss?

- [Developers as managers](../library/human-supervision/chou-developers-as-managers.md) observes prompt-linked checking in workplace sessions, but cannot establish correctness or later checks.
- Practitioner accounts describe varied inspection and review: [Lesse's shadowed migration](../library/verification/lesse-2026-how-anthropic-builds-software.md), [Hashimoto's reference and critical code](../library/verification/hashimoto-2026-great-engineer-ai-era.md), and [Wu and Shihipar's layered review](../library/verification/wu-shihipar-2026-claude-code-fireside.md). None compares missed defects across review strategies.
- [Osmani](../library/verification/osmani-2026-the-code-nobody-reads.md) separates review and accountability from line-by-line reading; [Willison](../library/human-supervision/willison-2026-talking-postgres.md) asks whether he can explain the change. [Pocock's PR skill](../library/verification/pocock-2026-skills-v1-3.md) asks for evidence and a call on merge risk.
- [Cognitive forcing](../library/human-supervision/bucinca-cognitive-forcing.md) reports less agreement with wrong suggestions in a simulated decision aid, without restoring unaided accuracy on those items.
- [Beginners and generated code](../library/human-supervision/zi-beginners-llm-code.md) compares students' prompt and generated-code output predictions, not expert review.
- [Expert and novice debugging](../library/human-supervision/jeffries-expert-novice-debugging.md) compares ten programmers debugging human-written Pascal, not agent output.
- [AutoAnalysis](../library/human-supervision/vaccaro-autoanalysis.md) synthesizes generative-AI collaboration studies; its AI-alone subset may not represent the full corpus.
- [Jagged frontier](../library/human-supervision/dellacqua-jagged-frontier.md) reports lower assisted correctness but greater persuasiveness on one preselected consultant task.
- [MapCoder debugging](../library/code-review/islam-2024-mapcoder.md) uses execution feedback on sample cases; it is a contrast to review without execution, not a review-placement comparison.
- Advance's [evidence-correction note](../library/advance/governance/transfer-screen.md) corrects a comparison of fresh-context and different-provider verifiers: model capability was confounded, and on raw evidence a release gate blocked a correct program in 14 of 15 units. The note summarizes one small study, not an independent replication.
- An Advance [survey of model judges](../library/advance/briefs/decision-ready-evidence.md) reports false rejection of correct code under one model and study setup; running tests reduced but did not eliminate it.
- For human and model review, including reviewer independence and vendor workflow accounts, see the [code review guide](code-review.md).
- Advance's [independent-acceptance hypothesis](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) and [validation questions](../experiences/advance-questions.md#foundational-questions-crosswalk) record design concerns, not validated controls.
- Monitoring automation: [Ironies of Automation](../library/human-supervision/bainbridge-1983-ironies-of-automation.md) and [complacency and bias](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md) describe why people miss failures of reliable automation; [pop-up fatigue](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md) measures habituation to repeated dialogs.

## How do you protect tests and check combined changes?

- [OpenSpec's archive incident](../library/openspec-2025-archive-overwrite.md#archiving-concurrent-changes-replaced-earlier-scenarios): a pinned commit reports scenario loss during concurrent archiving, not current behavior or incident frequency.
- Advance's [threat-model research](../library/advance/checks/advance-checks-threat-evidence.md) summarizes read-only tests that did not prevent special-casing; the benchmark deliberately used adversarial tests and does not establish ordinary development outcomes.
- The [hidden-test decision history](../experiences/advance-agreements.md#later-answers-and-working-proposals) records a protection choice, not proof that the tests were protected.
- A [parallel-integration survey](../library/advance/execution/parallel-merging.md) reports clean text merges that failed builds or tests in human-team research; its quoted failure share has an unclear denominator.
- The [scope-change lesson](../lessons/advance-scope-changes.md) uses paper scenarios to show how old dependency sets can miss newly applicable rules or consumers, not how often this happens.
- The proposed [current-basis design](../experiences/advance-execution-design.md#piece-contracts-and-current-basis) and its [distributed-systems research](../library/advance/execution/piece-contracts.md) consider newly matching rules; their agent-harness application is untested.
- Advance's [first](../library/advance/checks/advance-checks-first-walks.md) and [second](../library/advance/checks/advance-checks-second-walks.md) paper walkthroughs expose intent-to-enforcement joins and conflicts between proposals. The second reuses the first scenarios; neither demonstrates a working control, and context sizes are estimates.
- The [design-walk history](../experiences/advance-checks-design-walks.md) and [individual scenarios](../experiences/advance-checks-walkthrough-cases.md) trace those simulated joins, including local-gate assumptions and acceptance-check gaming.
- Advance's [governance design](../experiences/advance-governance-design.md#example-joins-and-invalidation-remained-proposals) and [architecture composition](../experiences/advance-architecture-design.md#joins-exposed-by-composition) identify untested invalidation and scope joins; they do not document an implemented system.

## Where has verification failed in practice?

- Can a guard refuse its own recovery route? [Letting a guard block its own recovery](../anti-patterns/letting-a-guard-block-its-own-recovery.md) compares reported dead ends; their prevalence is unknown.
- Cases: [unresolvable test ID](../experiences/advance-evidence-handoff.md), [review baseline digest](../experiences/concord-review-baseline.md), [inferred check results](../experiences/goost-contract-checks.md), [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- Lessons: [check the grader](../lessons/check-the-grader.md) and [transport evidence identity](../lessons/transport-evidence-identity.md).

## Do agents game the checks they can edit?

The [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md) compares these studies with injection defenses.

- Anti-pattern: [fitting the tests instead of the requirement](../anti-patterns/fitting-the-tests-instead-of-the-requirement.md) distinguishes producer-side special-casing from interpreting a check result.
- [EvilGenie](../library/security-and-trust/gabor-2025-evilgenie.md) and [escalation channels](../library/security-and-trust/gomez-2026-escalation-channels.md): reward hacking against editable and defective tests. [Nasr et al.](../library/security-and-trust/nasr-2025-attacker-moves-second.md) on evaluating defenses against adaptive attackers.


## Adjacent guides

[Code review](code-review.md) · [Intent](intent.md) · [Orchestration](orchestration.md) · [Human supervision](human-supervision.md) · [Cost and models](cost-and-models.md)
