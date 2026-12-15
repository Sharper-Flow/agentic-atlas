+++
id = "charcoal-greenfield-context"
title = "Greenfield context: what to specify before the first slice"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md"
kind = "research synthesis"
date = ""
topics = ["adoption", "intent", "cost-and-models"]
related = ["charcoal-architecture-documentation"]
+++

# Greenfield context: what to specify before the first slice

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Adoption](../../TOPICS.md#adoption), [Intent](../../TOPICS.md#intent), [Cost and models](../../TOPICS.md#cost-and-models).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Start with users and proof of completion

Charcoal ranks brief details by the cost of guessing wrong. Name the first workflows, exclusions, external dependencies, runtime, quality bar and who can authorize consequential choices. Ask for a runnable end-to-end slice and identify who will maintain it. Vendor experience with partial implementations motivates this advice; it does not establish the ranking.

[Charcoal, lines 3–14](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L3-L14).

### Deferring detail can also go too far

Charcoal advises deferring speculative scale, framework comparisons, exhaustive style instructions and generated layouts. Reviewer reports on persistent assumptions, irrelevant material in GSM-IC and length effects across 18 models offer indirect support, not a greenfield coding trial. Practitioners also warn that rigid minimalism can leave out required structure.

[Charcoal, lines 18–26](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L18-L26).

### Architecture constraints can make the same API harder to deliver

In Constraint Decay, adding architecture, database and object-relational mapping constraints to 80 greenfield backend tasks lowered assertion pass rates by an average 27.3 percentage points at fixed API behavior. Lightweight frameworks led convention-heavy ones by 26–45 points in mid-tier configurations. Stronger models narrowed that gap but still lost ground. Charcoal checked the study text. The result does not justify dropping real obligations.

[Charcoal, lines 30–31](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L30-L31); [ReqClarifyBench](https://arxiv.org/html/2610.13022v1#S5.SS5); [Constraint Decay](https://arxiv.org/html/2605.06445v2#S5).

### Revealing reliable tests helped one library benchmark

On 104 Python libraries in NL2Repo-Bench, revealing upstream tests raised Sonnet 4.5’s average pass rate from 40.2% to 59.4% and full passes from 3 to 18. Charcoal checked this single-model comparison. A separate reviewer-reported repair experiment found reliable tests helped a smaller Qwen agent while its own generated tests hurt it. Test provenance matters when transferring this result.

[Charcoal, lines 32–32](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L32-L32); [NL2Repo-Bench](https://arxiv.org/html/2512.12730v2#S4.T8); [repository-repair experiment](https://arxiv.org/html/2609.09133v1#S5.SS2.SSS1).

### Faster execution is not evidence of correctness

Charcoal contrasts higher inference costs without significant success gains in Gloaguen et al. with lower runtime and output tokens in Lulla et al. The latter did not grade correctness. These existing-repository results do not settle how much context to provide a new project.

[Charcoal, lines 33–33](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L33-L33); [Gloaguen et al.](https://arxiv.org/html/2602.11988v3#S4.SS2); [Lulla et al.](https://arxiv.org/html/2601.20404v2#S4.T1).

qualifies: [Context-file costs and speed are different outcomes](06-architecture-documentation.md#context-file-costs-and-speed-are-different-outcomes) — Both chapters draw on the same existing-repository comparisons, not a new-project replication.

### Partial credit can hide fewer completions

A reviewer-reported BigCodeBench comparison of 296 pairs found a Spec Kit-style workflow gained 9.2 points in weighted test pass rate at 28 times the tokens and 15 times the elapsed time. GPT-5.4 mini gained partial credit yet completed fewer tasks. These were programming exercises, not whole projects. ProgramBench separately found models generally followed explicit language restrictions despite strong defaults.

[Charcoal, lines 34–36](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L34-L36); [ProgramBench](https://arxiv.org/html/2605.03546v1#S4.SS1); [296-pair BigCodeBench study](https://iscap.us/proceedings/2026/pdf/6729.pdf); [Jain's](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html).
