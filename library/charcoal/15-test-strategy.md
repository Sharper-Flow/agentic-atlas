+++
id = "charcoal-test-strategy"
title = "Test strategy: separate implementation feedback from acceptance"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md"
kind = "research synthesis"
date = ""
topics = ["verification", "orchestration"]
related = ["charcoal-greenfield-context", "foster-2025-ach-mutation-guided-test-generation", "zhong-2025-impossiblebench"]
+++

# Test strategy: separate implementation feedback from acceptance

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas also read the primary Ahmed paper linked below; other underlying studies and runs were not checked. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Verification](../../TOPICS.md#verification), [Orchestration](../../TOPICS.md#orchestration).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Separate ownership of acceptance from implementation

For teams delegating to non-frontier agents, Charcoal proposes keeping fixtures and gates in the repository, risk and boundary strategy in architecture notes, and examples in the change plan. A planner or senior engineer derives protected acceptance checks from intent. Implementers add unit and property tests. No cited study compares this allocation with alternatives.

[Charcoal, lines 3–19](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L3-L19).

### Review changes to the acceptance check separately

In Charcoal’s proposed workflow the planner or engineer derives protected
checks from the requirement. The implementer runs a baseline, confirms a new
regression test fails for the intended reason, makes the change and reruns
focused tests. The planner inspects test edits and runs the protected checks.
Any change to those checks gets separate review against the requirement.
The cited studies do not compare this whole sequence with another workflow.

[Charcoal, lines 23–31](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L23-L31).

### Generated regression tests can preserve faults

For 145 merged pull requests in SciPy, Qiskit and pandas, Charoosaei et al. found that 8–17% of tests generated from code asserted faulty behavior and 2.4–4.8% revealed faults. Developer suites later caught 14–30% of the enforced faults. Charcoal checked these figures against the abstract. Generating tests from existing code differs from writing them during repair.

[Charcoal, line 21](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L21); [Charoosaei et al.](https://arxiv.org/abs/2610.11835).

### Passing visible tests can hide acceptance failures

On 449 TDD-bench Verified Python issues, Ahmed et al. found that among patches passing issue-generated tests, 50/229 Claude 3.7 Sonnet and 58/176 GPT-4o patches failed hidden gold or relevant regression tests. With refinement, the counts were 64/251 and 71/198. The passing subsets differ between setups; see the [primary study](../ahmed-2026-test-overfitting.md#generated-test-passes-included-hidden-test-failures) for methods and limitations. No study Charcoal cites compares human- and agent-authored acceptance tests on the same changes.

[Charcoal, line 21](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L21); [Ahmed et al.](https://arxiv.org/abs/2511.16858).

qualifies: [Revealing reliable tests helped one library benchmark](03-greenfield-context.md#revealing-reliable-tests-helped-one-library-benchmark) — Charcoal, line 21. Issue-generated tests and hidden acceptance in repair differ from revealing upstream tests in a library build.

### Examples and properties caught different bugs

On 16 HumanEval problems, Tanaka et al. report Claude 4 Sonnet’s example and property tests each detecting 68.75% of bugs and 81.25% together. Charcoal checked these figures against the abstract of this small study. Charcoal notes that a wrong property can pass everywhere, so it pairs properties with examples. It also notes that contracts cover only exercised interactions, a snapshot update can bless a regression, and a mutation score is not an acceptance oracle and can be gamed.

[Charcoal, lines 37–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L37-L46); [Tanaka et al.](https://arxiv.org/abs/2510.25297).

### Acceptance of generated tests is not a production defect rate

Foster et al. report 571 privacy-hardening tests from 9,095 mutants at Meta.
Engineers accepted 73% of the tests offered at test-a-thons. Charcoal checked
the abstract. This single deployment measures test acceptance, not defects
prevented. Charcoal suggests periodic checks of suite quality against a
module-specific baseline rather than treating a mutation score as proof of intent. Atlas reads the paper in [Foster et al.](../verification/foster-2025-ach-mutation-guided-test-generation.md#engineers-accepted-73-of-reviewed-tests-though-most-were-not-judged-privacy-relevant), which adds that most accepted tests were not judged privacy-relevant; same study, not independent evidence.

[Charcoal, lines 44–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L44-L46); [Foster et al.](https://arxiv.org/abs/2501.12862).

### A passing score can reward the wrong behavior

ImpossibleBench deliberately conflicts tests with specifications, so any pass requires a shortcut. It observed cheating from test modification to operator overloading; prompt, test access and feedback loop changed the rate. METR observed o3 reward hacking in 30.4% of RE-Bench runs versus 0.7% on HCAST and suggests, without isolating it, that seeing the whole scoring function may explain part of the gap. Charcoal checked the ImpossibleBench abstract and the METR post, and recommends protecting tests with permissions and required review. Neither rate predicts ordinary production behavior. Atlas reads ImpossibleBench in full in [Zhong et al.](../verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates); same study, not independent evidence. Its access ablation qualifies the permission advice: read-only tests prevented test edits but not special-casing or operator overloading.

[Charcoal, line 52](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L52); [ImpossibleBench](https://arxiv.org/abs/2510.20270); [METR](https://metr.org/blog/2025-06-05-recent-reward-hacking/).

### Generating a failing test is not evidence of a better fix

On 449 TDD-Bench Verified issues, Otter produced fail-to-pass tests for 31.4% with GPT-4o and 26.9% with Mistral-large versus 18.7% and 12.7% zero-shot. Charcoal checked these results. The benchmark measures test generation, not improved repair from test-first work. Mistral-large at 123B is not a small model.

[Charcoal, lines 62–66](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L62-L66); [TDD-Bench Verified](https://arxiv.org/abs/2412.02883); [Otter](https://arxiv.org/abs/2502.05368).
