+++
id = "zeng-2026-freehand-paper"
title = "Freehand: The Bitter Lesson Comes to Agent Harnesses"
source = "https://arxiv.org/abs/2612.02442v2"
kind = "paper"
date = "2026-12-09"
topics = ["the-landscape", "orchestration", "cost-and-models", "context"]
related = ["microsoft-2026-freehand-summary", "microsoft-2026-freehand-release", "vals-2026-harness-benchmark"]
+++

# Freehand: The Bitter Lesson Comes to Agent Harnesses

## Scope and currency

Zeng and colleagues' [version 2](https://arxiv.org/html/2612.02442v2) compares model–harness systems on benchmark tasks. Checked 2026-12-15. Results may change with models, harness versions, prices, task sets or paper revisions. The [Microsoft summary](microsoft-2026-freehand-summary.md#the-summary-reports-a-different-cost-reduction-for-the-same-study) reports the same study, not a replication; the [preview release](microsoft-2026-freehand-release.md) is a separate artifact, not proof that the evaluated harness is identical.

Topics: [the landscape](../../TOPICS.md#the-landscape), [orchestration](../../TOPICS.md#orchestration), [cost and models](../../TOPICS.md#cost-and-models), and [context](../../TOPICS.md#context).

## Evidence

### Freehand gives the model a shell, editable transcript and meter

The paper's [§3](https://arxiv.org/html/2612.02442v2#S3) describes one bash tool with a model-selected command timeout, an editable conversation transcript for managing memory, and per-turn feedback on context, tokens, cost and elapsed time. A short prompt describes the runtime rather than prescribing a task workflow. This describes the experimental design, not necessarily the preview release's every configuration.

### Freehand led listed baselines on benchmark score and reported cost, not accepted engineering work

In [§4 and Table 2](https://arxiv.org/html/2612.02442v2#S4.T2), GPT-6-astra and Claude Opus 5.5 run on Terminal-Bench 4, Terminal-Bench Science, Agents' Last Exam, OSWorld 2.1 and AutomationBench; Gemini 4 Carbon runs only on Terminal-Bench 4. Each of the 11 settings uses 2–5 rounds and official benchmark verifiers, not human acceptance or merged changes. Baselines include Codex, Claude Code, Gemini CLI, OpenCode, Pi, DeepSeek Harness and, on Terminal-Bench 4 Astra, mini-swe-agent. Freehand leads every listed comparator on mean score and reported cost in each setting. Its mean score advantage over first-party harnesses is 5.1 percentage points (95% interval 3.3–7.0), but 2.7 points (interval 0.9–4.5) over the strongest listed comparator in each setting ([Table 10](https://arxiv.org/html/2612.02442v2#A7.T10)). Comparator availability varies; Gemini has only its first-party baseline.

The [setup](https://arxiv.org/html/2612.02442v2#S4.SS1) reports 63 to 600 tasks per benchmark, pinned harnesses, common containers and official verifiers. The study evaluates combined systems; it does not establish human productivity, security or accepted changes. Task-level attempts, human effort, total spend across failed attempts and acceptance beyond benchmark scoring are not established here. The authors built the tested system; benchmark artifacts being available is not independent reproduction. Independent reproduction is unknown.

The aggregate result is not eleven independently significant wins. [Appendix G.3](https://arxiv.org/html/2612.02442v2#A7.SS3) reports four of eleven first-party score comparisons survive an eleven-test Holm correction. Across all 42 comparisons in [Table 12](https://arxiv.org/html/2612.02442v2#A7.T12), 9 score and 33 cost differences survive a 42-test Holm correction; the rank-based cost test passes 41. Every per-setting cost is lower, but not every cost difference is individually established.

The [matched fatal-exclusion sensitivity](https://arxiv.org/html/2612.02442v2#A3.T5) removes tasks with fatal API or classifier errors across harnesses. On the ten settings shown, Freehand still leads first-party harnesses but ties Pi on retained Terminal-Bench Science Astra tasks and trails Pi on retained OSWorld Opus tasks. Gemini is omitted. Main-table dominance does not hold for every sensitivity comparison.

**Supports** [Vals AI's finding that harness scores and costs vary for the same model](../vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model): both compare whole systems on selected benchmark tasks. Vals uses different tasks, models, versions and medium reasoning effort; neither report establishes accepted engineering outcomes or reproduces the other.

### The 45 percent cost claim is a ratio of setting means

Across 11 settings, [§4.2](https://arxiv.org/html/2612.02442v2#S4.SS2) reports $3.89 versus $7.14 per task, a 45% reduction in the ratio of means. Recomputing from rounded Table 2 entries gives $3.8945 versus $7.1364, or 45.43%; the equally weighted mean of the individual setting reductions is 42.89%. These are setting-level macro averages, not a task-weighted total or cost per accepted change. The authors use [official list prices](https://arxiv.org/html/2612.02442v2#A3.SS0.SSS0.Px2), not reported invoices. The [statistical accounting note](https://arxiv.org/html/2612.02442v2#A7.SS1.SSS0.Px6) says some baseline token records are incomplete: Gemini CLI on Terminal-Bench 4 and 6–10 Codex or Claude Code trials per ALE round. The authors treat those recorded costs as lower bounds, so missing tokens would understate baseline cost and make Freehand's reported reductions conservative rather than inflated. The paper does not report the missing volume, so the true baseline cost and percentage reduction in those settings are unknown, and the conservative direction rests on the authors' accounting. Pricing assumptions also limit comparisons. Arithmetic checks are not replication.

The [Microsoft summary](microsoft-2026-freehand-summary.md#the-summary-reports-a-different-cost-reduction-for-the-same-study) reports 49%, matching [paper v1](https://arxiv.org/html/2612.02442v1#S4.SS2), which reports different underlying costs ($3.73 versus $7.34). The reason the costs changed is unknown.

### Runtime results depend on the comparison

The paper's [cross-benchmark significance table](https://arxiv.org/html/2612.02442v2#A7.T10) in Appendix G.2 reports a first-party macro difference in normalized runtime of −1.2 minutes, p=.380, not a demonstrated general speed advantage. Its separate [lockstep rerun](https://arxiv.org/html/2612.02442v2#A8.SS2) compares five harnesses under matched timing and endpoints. The authors drew representative tasks that excluded the long tail and report the 44 that completed normally across both models and all harnesses, reporting mean relative times 17–62% longer for the others. These are averages of relative times, not ratios of the overall mean minutes. This selected subset and separate run do not make the full benchmark runtime comparison significant or represent all attempted tasks.

### Model tier reverses the measured ordering on one benchmark

On Terminal-Bench 4, [§5.2](https://arxiv.org/html/2612.02442v2#S5.SS2) and [Appendix G.4](https://arxiv.org/html/2612.02442v2#A7.SS4) report first-party harnesses ahead for lower-tier GPT, Claude and DeepSeek models. Only the Claude lower-tier lead is individually significant (p=.024; Holm-adjusted p=.047); the GPT lead has p=.057, and the DeepSeek lead has no reported test. The frontier comparisons include GPT and Claude counterparts, not a DeepSeek counterpart. The pooled interaction does not establish a reversal for every family: the GPT family interaction has p=.052 and an interval crossing zero; the Claude interaction is significant. Model tier and specific model changes are entangled, and this one benchmark cannot establish a universal capability threshold.

### Ablations vary multiple controls and do not isolate each cause

In [§5.2](https://arxiv.org/html/2612.02442v2#S5.SS2) and [Appendix G.4](https://arxiv.org/html/2612.02442v2#A7.SS4), replacing self-managed context with threshold compaction raised reported cost by 18% on Agents' Last Exam (ALE), p<.001, and 5% on Terminal-Bench 4, where the paired cost test gives p=.132. Score equivalence within ±3 points is supported on ALE, not Terminal-Bench 4; a non-significant difference alone does not prove equivalence. Adding the Codex prompt and tools together reduced ALE score by 3.8 points, unadjusted p=.016 but Holm-adjusted p=.064; the intervention cannot separate prompt from tools. The mini-swe-agent comparison also changes workflow, timeout and context behavior together. Trajectory examples suggest mechanisms but cannot establish each as the cause of the whole-harness effect. The two versions describe the `ff5_public_reconstruction` example incompatibly: [v1 §5.4](https://arxiv.org/html/2612.02442v1#S5.SS4) names Kenneth French archives, while [v2 §5.4](https://arxiv.org/html/2612.02442v2#S5.SS4) states that the prohibited library was not accessed. Which account is correct, whether both describe the same run, and any effect on reported scores are unknown.

The paper distinguishes strategy choices from host permissions, sandboxing and total budgets ([§1](https://arxiv.org/html/2612.02442v2#S1)); the results do not show that removing security boundaries is safe. A next test would independently replicate paired tasks with fixed permission boundaries and budgets, vary prompt, tool interface, timeout and memory separately, and measure all attempts, harms and human-accepted outcomes.

[Appendix C](https://arxiv.org/html/2612.02442v2#A3) reports that timed-out and other terminated runs were graded as-is without reruns; Freehand used Claude fallback models on specified classifier refusals. On OSWorld, all harnesses had shell and display access, but other harnesses also received the desktop GUI MCP server while Freehand did not. These protocol differences and failures matter when interpreting whole-system scores.
