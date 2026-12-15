+++
id = "vals-2026-harness-benchmark"
title = "Harness Benchmark"
source = "Vals AI, Harness Benchmark, updated 2026-12-09. https://www.vals.ai/benchmarks/harness-benchmark"
kind = "proprietary benchmark report"
date = ""
topics = ["cost-and-models", "the-landscape"]
related = ["jain-2026-harness-cost"]
+++

# Harness Benchmark

## Scope and currency

Vals AI's [Harness Benchmark](https://www.vals.ai/benchmarks/harness-benchmark) page says it was updated on 2026-12-09; plots are dated December 9 and 10. These are snapshot dates, not evidence of first publication. Checked 2026-12-15. New models, harness versions, extensions, tasks or a source revision could make the comparisons stale.

Topics: [Cost and models](../TOPICS.md#cost-and-models), [The landscape](../TOPICS.md#the-landscape).

## Evidence

### Stock harness scores and costs vary by model

In [Harness Benchmark leaderboards](https://www.vals.ai/benchmarks/harness-benchmark), Vals reports the following overall scores and costs per test for the same model at medium reasoning effort:

- GPT-6.2 Sol: OpenCode 60.62% at $3.18, Codex 59.28% at $1.61 and Pi 58.29% at $1.33. OpenCode cost about 2.39 times as much per test as Pi.
- Claude Opus 5.5: Pi 63.60% at $19.95, OpenCode 60.75% at $24.48 and Claude Code 58.63% at $26.29.
- Gemini 4 Neon: Antigravity 54.87% at $7.12, OpenCode 53.64% at $4.73 and Pi 53.01% at $5.08.

For each model Vals compares three stock harnesses, including its lab's own, and the largest range is 4.97 percentage points. In [Key Takeaways](https://www.vals.ai/benchmarks/harness-benchmark), Vals says the ranges are roughly the size of the error bars and suggests cost may be more consequential for harness choice given the relatively small score differences. That observation does not establish equivalence or a universal rule. The cost calculation, retry policy, total cost including failed attempts, human effort, human acceptance and merge outcomes are not specified on the page. Cost per test is not cost per human-accepted result.

In [Methodology: Tasks, Harnesses and Scoring](https://www.vals.ai/benchmarks/harness-benchmark), Vals describes 155 selected unsaturated tasks across Code Migration (25), ProgramBench (30), SWE-bench Multimodal (40), Terminal-Bench 4 (35) and Vibe Code Bench (25). Vals excluded the easiest and hardest tasks, used the same sandboxes, time limits and source graders for each model–harness pair, and averaged the five suite scores equally. ProgramBench's alternate score counts a task when at least 95% of hidden tests pass, not only when all tests pass. Test grading measures the combined system on selected tasks, not human acceptance or general engineering outcomes; repeated attempts and accepted-result counts are unknown.

The pinned versions were OpenCode 1.18.29 and Pi 1.5.0 for all three models, Claude Code 2.1.332 for Opus, Codex 0.163.0 for Sol and Antigravity 1.4.2 for Gemini. Vals used no extensions. The selection and proprietary report limit generalization to other task populations, configurations and extension-enabled harnesses. The report describes methods but artifact availability and independent reproduction have not been verified.

**Extends** [Jain's per-attempt cost estimates](jain-2026-harness-cost.md#per-attempt-estimates-rose-with-the-harness): Vals's leaderboards compare costs across stock harnesses for fixed models on selected benchmark tasks, while Jain estimates the cost of adding a bundled harness on a different task. The conditions, cost measures and acceptance criteria differ; the reports do not reproduce one another.

### Timeouts and disk exhaustion appeared in particular runs

In [Results: Harness differences that actually moved the overall score](https://www.vals.ai/benchmarks/harness-benchmark), Vals reports that Gemini 4 Neon timed out on four tasks in Antigravity, three in Pi and none in OpenCode. Vals says timeouts correlate with step counts; that correlation alone does not establish the cause. Vals also reports disk-full errors in some Claude Opus 5.5 runs in Claude Code with many subagents, mainly on long-running Code Migration tasks. The report attributes disk exhaustion to spawned subagents, but independent causal verification and the frequency of disk-full errors are unknown.

These observations concern the selected tasks, pinned stock harnesses and benchmark sandboxes; they do not establish that other environments or extension-enabled harnesses have the same failure rates. The proprietary report provides limited evidence about underlying execution details; artifact availability and independent reproduction have not been verified.
