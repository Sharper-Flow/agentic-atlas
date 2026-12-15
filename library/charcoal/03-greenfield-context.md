+++
id = "charcoal-greenfield-context"
title = "Greenfield context: what to specify before the first slice"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md"
kind = "research synthesis"
date = ""
topics = ["adoption", "intent", "cost-and-models"]
related = ["charcoal-architecture-documentation", "gloaguen-2026-evaluating-agents-md", "hong-2025-context-rot", "chen-2026-reqclarifybench", "ding-2026-nl2repo-bench", "tao-2026-execcritic", "sacouto-2026-spec-driven-coding", "jain-2026-harness-cost", "laban-2025-lost-in-multi-turn-conversation"]
+++

# Greenfield context: what to specify before the first slice

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md). Last checked: 2026-12-14.

Atlas checked the Charcoal report. Linked Atlas records identify results Atlas
also checked in the originals; the other evidence retains its stated check
depth. Atlas did not rerun the studies. Recheck after changes to the cited
tasks, models, tools or methods.

Topics: [Adoption](../../TOPICS.md#adoption), [Intent](../../TOPICS.md#intent), [Cost and models](../../TOPICS.md#cost-and-models).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Start with users and proof of completion

Charcoal’s unmeasured judgment ranks brief details by the cost of guessing wrong. Name the first workflows, exclusions, external dependencies, runtime, quality bar and who can authorize consequential choices. Ask for a runnable end-to-end slice and identify who will maintain it. Vendor experience with partial implementations motivates this advice; it does not establish the ranking. Charcoal found no controlled comparison of a small runnable skeleton against a full architecture plan on the same greenfield tasks.

[Charcoal, lines 3–14](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L3-L14) and [line 40](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L40).

### Defer speculative detail, not binding constraints

Charcoal’s judgment, worst first, is to defer premature architecture prescriptions, future-phase specifications and speculative scale, market background, exhaustive style rules, framework comparisons and generated layouts. A strict nonfunctional constraint can justify design first; Charcoal asks for its reason beside the prescription. Reviewer reports on persistent early assumptions, irrelevant material in GSM-IC and length effects across 18 models offer indirect support, not a greenfield coding trial. The length effect is Chroma’s [Context Rot result](../hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks), which Atlas records from the primary report: retrieval and recall tasks, not multi-step coding, from a vendor with an interest in the result. Unreviewed practitioner posts warn that rigid minimalism can leave out wanted structure. The persistent-assumption report is Laban et al., which Atlas reads in full in [a separate record](../intent/laban-2025-lost-in-multi-turn-conversation.md#revealing-a-task-over-several-turns-cut-performance-by-39-on-average-mostly-through-unreliability): a simulated user revealing a task over several turns, not a greenfield brief, so it remains indirect support.

[Charcoal, lines 18–26](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L18-L26); [Laban et al.](https://arxiv.org/abs/2505.06120); [Shi et al.](https://proceedings.mlr.press/v202/shi23a/shi23a.pdf); [Chroma](https://www.trychroma.com/research/context-rot).

### A requirements draft helped before clarification

[ReqClarifyBench](../chen-2026-reqclarifybench.md#a-draft-helped-before-the-first-answer)
found that a requirements draft without answers outscored a bare intent on
three greenfield benchmarks, and a clarified document scored higher again.
Only Codex with GPT-5.6-Sol generated the code; clients were simulated.
The result does not establish an optimal specification length.

[Charcoal uses this comparison as greenfield guidance](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L30);
that is an application of the same benchmark, not a separate result.

### Architecture constraints can make the same API harder to deliver

In Constraint Decay, adding architecture, database and object-relational mapping constraints to 80 greenfield backend tasks lowered assertion pass rates by an average 27.3 percentage points at fixed API behavior. Lightweight frameworks led convention-heavy ones by 26–45 points in mid-tier configurations. The gap largely closed for the strongest models, which still lost ground under constraints. Charcoal read the primary text. The result does not justify dropping real obligations.

[Charcoal, line 31](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L31); [Constraint Decay](https://arxiv.org/html/2605.06445v2#S5).

### Revealing reliable tests helped one library benchmark

[NL2Repo-Bench](../ding-2026-nl2repo-bench.md#exposing-upstream-tests-improved-the-exposed-suite-score)
found that exposing the evaluation suite raised Claude Sonnet 4.5’s score
in Claude Code. The higher score measures performance on the exposed suite,
not independent acceptance. In [ExecCritic’s separate repair experiment](../tao-2026-execcritic.md#generated-test-source-changed-the-fixed-repair-agents-result),
tests from GPT-5.6-sol helped the fixed Qwen repair agent while tests generated
by the smaller model reduced its resolution rate relative to no tests.

[Charcoal cites both results](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L32)
to distinguish test provenance from the mere presence of tests.

### Faster execution is not evidence of correctness

Charcoal contrasts generated context files that [raised inference cost per instance](../gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance) [without a significant success gain](../gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison) in Gloaguen et al., whose primary text it read, with lower runtime and output tokens in the reviewer-reported Lulla et al. The latter did not grade correctness. The Gloaguen null result holds with each repository’s other documentation in place; with that documentation removed, generated files [improved success](../gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed). These existing-repository results do not settle how much context to provide a new project.

[Charcoal, line 33](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L33); [Gloaguen et al.](https://arxiv.org/html/2602.11988v3#S4.SS2); [Lulla et al.](https://arxiv.org/html/2601.20404v2#S4.T1).

qualifies: [Context-file costs and speed are different outcomes](06-architecture-documentation.md#context-file-costs-and-speed-are-different-outcomes) — Charcoal line 33; the same comparisons come from existing repositories, so they do not show what context a new project needs.

### Explicit language restrictions were generally followed

Charcoal reports that ProgramBench tested nine models on 200 programs and found they generally honored an explicit language restriction despite strong language preferences. Partial scores rose for GPT models, including minis, and fell for both Claude Opus versions. This result is reviewer-reported; model family mattered in this setup.

[Charcoal, line 34](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L34); [ProgramBench](https://arxiv.org/html/2605.03546v1#S4.SS1).

### Partial credit can hide fewer completions

[Sacouto et al.](../sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost) compared a Spec Kit-style
workflow with a single call on 296 matched Python exercise pairs. The workflow
improved the weighted test score but used 28 times the tokens and 14.9 times
the elapsed time. On the hard subset, GPT-5.4 mini gained partial credit while
passing fewer complete suites. These were not whole projects, and the
baseline was not an iterative agent workflow.

[Charcoal cites this trade-off](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L35)
in its synthesis; it did not run an additional comparison.

### Feedback may matter more for a cheaper model

[Jain’s practitioner experiment](../jain-2026-harness-cost.md#a-bundled-harness-improved-observed-luna-acceptance-but-not-sol-acceptance) reports that
a bundled harness helped the cost-optimized model on one greenfield Java
service. The frontier model passed all ten runs with or without the harness.
Acceptance required startup and all 178 external tests, not just the checks
visible to the agent. The comparison cannot isolate the effect of feedback
from the rest of the bundle or establish cost per accepted service.

[Charcoal cites the same experiment](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md#L36)
here and in [Task briefs](01-task-briefs.md#a-bundled-harness-helped-one-model-but-not-both).
