+++
id = "advance-briefs-context-files"
title = "Advance recheck of context-file efficiency"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-a-context-and-enforcement-deep-read.md"
kind = "research overview"
date = "2026-12-11"
topics = ["context", "cost-and-models", "verification"]
related = ["advance-retrieval-naming", "advance-retrieval-context-quality"]
+++

# Advance recheck of context-file efficiency

## Scope and currency

The 2026-12-11 report rechecks studies of context files and coding-agent instructions. This record checked the pinned report on 2026-12-14. The author read papers through a summarizing fetch tool, not raw text. New agents, tasks or direct paper checks could change the comparisons. Topics: [context](../../../TOPICS.md#context), [cost and models](../../../TOPICS.md#cost-and-models), [verification](../../../TOPICS.md#verification).

## Evidence

### Lower runtime did not mean lower total tokens or proven correctness

The report describes a paired study of 124 merged pull requests in 10 repositories, using Codex CLI with gpt-5.2-codex, with and without a root `AGENTS.md`. Median runtime fell from 98.57 to 70.34 seconds with the file, while median total tokens rose from 223,707 to 226,582. Mean output tokens fell from 5,744.81 to 4,591.46, but median input tokens rose slightly. Correctness was not measured. The pull requests were small, the study used one agent, and attempts, human effort, monetary cost and independent reproduction are unknown; artifact functionality was not checked. Runtime and tokens are efficiency measures, not accepted engineering outcomes. [Report, paired study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-a-context-and-enforcement-deep-read.md#L28-L35); [read method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-a-context-and-enforcement-deep-read.md#L1-L3).

This **extends** [the naming review's account of navigation aids](../retrieval/naming.md#names-and-navigation-aids-have-different-evidence) with the distinction between runtime, output and total tokens. Both reports describe the same paired study, not independent replications, and their summaries differ: the [naming report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps/02-naming-grouping-and-hierarchy-evidence.md#L13) gives output tokens 16.6% lower and median input tokens unchanged, while this report gives mean output tokens about 20% lower and a slightly higher median input.

### Underpowered correctness tests do not establish equivalence

The report describes a separate context-file test with three Python repositories, 15–17 tasks per agent and 288 evaluated runs across no file, always-on and selective injection. Neither agent showed a statistically significant omnibus difference; the study explicitly reported being underpowered. This does not show that context files have no correctness effect. The report also describes another study, with four agents, in which model-generated context files increased cost by 20–23% and developer-written files by up to 19%, unlike the paired study's runtime direction. Neither file type changed success significantly against no file; only the generated-versus-developer-written comparison reached significance. Different agents, files, tasks and measures limit comparison; neither result establishes the effect of mandatory project-specific constraints. Independent reproduction, artifact functionality and total human effort are unknown. [Report, studies and comparison](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-a-context-and-enforcement-deep-read.md#L28-L37).

This **qualifies** [the context-quality review's interpretation of always-loaded overviews](../retrieval/context-quality.md#smaller-context-must-still-be-sufficient-and-faithful): the underpowered always-on versus selective-injection comparison found no significant correctness difference, so the distinction between those interventions remains untested for correctness. The context-quality report rests partly on the same four-agent cost study, so the two records are not independent.
