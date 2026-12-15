+++
id = "advance-briefs-decision-ready-evidence"
title = "Advance research on retrieval costs and model judges"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md"
kind = "research overview"
date = "2026-12-14"
topics = ["context", "information-organization", "verification", "cost-and-models"]
related = []
+++

# Advance research on retrieval costs and model judges

## Scope and currency

This 2026-12-14 evidence survey summarizes retrieval, context, harness-overhead and judging studies alongside project-specific inferences. This record checked the pinned report on 2026-12-14 and retains only reported research, not decisions. New versions, larger studies or direct source checks can change the conclusions. Topics: [context](../../../TOPICS.md#context), [information organization](../../../TOPICS.md#information-organization), [verification](../../../TOPICS.md#verification), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### A graph was not cheaper than disciplined search in one small test

The report describes a practitioner test on one unfamiliar repository: a graph explanation used 1,618 tokens against 1,488 for narrow search snippets, although it used fewer tokens than opening four full files. A broad graph query cost more, and the graph arm missed one deployment fact found by the baseline. The test involved four tasks and three follow-up questions, excluded documentation and decision records, and found no speed difference. This narrow comparison concerns exploration, not accepted engineering outcomes. The report is secondary evidence; independent reproduction, artifact functionality, model and total human effort are unknown. [Report, graph test](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L28-L32).

### Forcing review or a specialist subagent raised cost in a planted-pattern audit

The report relays a press account (The New Stack, reporting Anthropic) of an audit in which older-model harness patterns were planted into a support-desk agent. Removing them cut cost per ticket by about 23% on average, with accuracy up about 0.8 points; reviewing every tool call added about 89% cost and forcing a specialist subagent about 55%. Anthropic called the planted results "illustrative", and the report grades the evidence low to moderate. The task is support tickets, not code; the accuracy criterion, attempts, models and human effort are unknown, and no independent reproduction is reported. This is counterevidence to forced delegation or blanket review as defaults, not a measured cost for coding agents. [Report, audit](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L7-L7); [sub-agent inference](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L16-L19).

### Reference precision and edit success can move in different directions

The report summarizes a preliminary language-server study of three repositories and three named models. For call-site discovery, the language server had reported precision 1.00 versus 0.76 for grep, at a 12–19% token premium for stronger models. In single-file edits grep led on pass@1, and semantic references missed comments in multi-file rename tasks. The measurements concern different tasks and cannot be collapsed into one ranking; acceptance details, attempts, retries and human effort are unknown. This is a secondary report, with independent reproduction and artifact functionality unknown. [Report, language-server study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L43-L47).

### A richer judging prompt can move false rejection in the wrong direction

The report describes a code-judging study in which GPT-4o falsely rejected correct code more often under a richer prompt than a minimal prompt, while false acceptance fell to about zero. It reports that running tests to check rejections reduced false rejection in two settings. This evaluates code judgment under the study's conditions, not independent human acceptance or a general guarantee about richer prompts. Test quality, attempt counts, cost and transfer to other models are unknown here; independent reproduction and artifact functionality are unknown. [Report, judge studies](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L49-L54).
