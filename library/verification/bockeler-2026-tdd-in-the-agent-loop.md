+++
id = "bockeler-2026-tdd-in-the-agent-loop"
title = "TDD inside the agent loop - theater or actual value?"
source = "Böckeler, B. TDD inside the agent loop - theater or actual value? Exploring Gen AI, martinfowler.com, modified 2026-08-10. https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html"
kind = "practitioner experiment"
date = ""
topics = ["verification", "cost-and-models"]
related = ["foster-2025-ach-mutation-guided-test-generation"]
+++

# TDD inside the agent loop - theater or actual value?

## Scope and currency

- Last checked: 2026-12-15. The page's HTML gives 10 August as its modified date; a separate publication date is not visible.
- Birgitta Böckeler is a Thoughtworks engineer; Thoughtworks sells engineering services. This is an exploratory practitioner experiment, not peer reviewed.
- Sonnet 4.6 generated Python solutions and judged TDD adherence; Opus 4.8 judged solution quality. Reconsider with other models, prompts, harnesses, established codebases or tasks.
- Topics: [Verification](../../TOPICS.md#verification), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Agent-only TDD showed no clear advantage in this small comparison

- Böckeler reports no clearly discernible quality difference and no meaningful mutation-score advantage for TDD, in [The setup and Results](https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html#Results). Five comparison batches covered three greenfield business-logic tasks: an appointment-code validator, a report pipeline and a loyalty engine. Each batch compared two TDD and two non-TDD solutions; one added two test-first solutions. The two medium non-TDD solutions were reused in later medium rounds, so the comparisons are not independent fresh samples.
- All runs were instructed to reach 80% coverage. Opus compared outputs without knowing the workflow and generated its own quality rubric; the first medium round also used test count, coverage and mutation score. A separate Sonnet agent assessed adherence. TDD was imperfect in every run. The target is the combined model, instructions and harness on the generated solutions, not developer productivity.
- The [appendix](https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html#AppendixResultsAccordingToOpusEvaluation) reports small-task mutation scores of 89.6% and 92.3% without TDD versus 93.6% and 93.2% with TDD; larger-task scores were 86.9% and 89.4% without versus 85.6% and 85.2% with TDD. Medium round one scored 84.2% and 89.6% without versus 81.0% and 77.3% with TDD; improved-prompt TDD scored 90.2% and 81.1%. The test-first round reports no mutation scores.
- Source quality is limited by three small tasks, adaptive prompts, reused baselines and model-defined quality judgments. Human acceptance criteria, accepted results, budget, retries, human effort and full cost are unknown. Results are not evidence that human-reviewed TDD is ineffective. [Artifacts](https://github.com/birgitta410/tdd-comparisons/) are available; independent reproduction and artifact functionality are unknown.
- Relations: extends [mutation-guided regression hardening](foster-2025-ach-mutation-guided-test-generation.md#ach-generated-targeted-faults-and-tests-that-kill-them-for-regression-hardening) — the appendix uses mutation scores to compare workflows, rather than generating privacy-focused tests at Meta.

### The agent sometimes skipped or faked the red step

- In [Red-green and test effectiveness](https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html#Red-greengtgtTestEffectiveness), Böckeler reports that agents sometimes skipped or faked a failing-test step, or implemented ahead of it. In [Avoiding tautology](https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html#TestFirstgtgtAvoidingTautology), she reports a test that generated its expected value by rerunning the implementation.
- Böckeler writes: “Watching a test go red is only proof of anything if someone is checking *why* it went red.”
- These are observations from the same small experiment and its model-assisted trace assessments, not measured failure rates. A red test is not evidence of the intended failure unless its cause is checked. Independent reproduction is unknown; applicability outside these agents and tasks is unknown.

### TDD sessions used more counted tokens, not necessarily proportionally more money

- The [token appendix](https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html#TokenUsageAcrossAllBatches) reports TDD-to-non-TDD average token ratios of 8.50 for the small task, 2.96 for the medium task and 4.89 for the larger task. The medium non-TDD baseline has two reused solutions; the TDD group has six.
- Session totals include repeated context reads and count cache reads like fresh tokens. Dollar cost, cache breakdown and cost per accepted result are unknown. The small, reused sample and prompt revisions limit generalization; independent reproduction is unknown.

## Proposals

- Böckeler reports that she stopped instructing agents to write tests first, a personal choice rather than a general result. She proposes monitoring regression quality with mutation testing and retaining human checkpoints and refactoring practices ([My conclusions](https://www.martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html#MyConclusions)).
