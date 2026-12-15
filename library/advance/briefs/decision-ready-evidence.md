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

This 2026-12-14 Advance evidence survey summarizes retrieval, context, harness-overhead and model-judge studies, graded by its author, alongside marked inferences for Advance's own design. This record checked the pinned survey on 2026-12-14 and keeps only the reported research, not the inferences or the design options built on them. Larger studies, new versions or direct source checks can change the conclusions. Topics: [context](../../../TOPICS.md#context), [information organization](../../../TOPICS.md#information-organization), [verification](../../../TOPICS.md#verification), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### A graph was not cheaper than disciplined search in one small test

The survey reports an independent practitioner test of Graphify on one unfamiliar repository: four tasks, then three questions. A graph explanation used 1,618 tokens, 83% fewer than opening four files in full (15,186) but 9% more than narrow search snippets (1,488); a broad graph query used 69% more. The graph arm missed one deployment fact the baseline found, and speed did not differ. Documentation and decision records were excluded, which left questions answered only in decision records unanswered. The survey grades the evidence low. This compares exploration, not accepted engineering outcomes; model, human effort, independent reproduction and artifact functionality are unknown. [Survey, graph test](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L30).

### Forcing review or a specialist subagent raised cost in a planted-pattern audit

The survey relays a press account (The New Stack, 2026-12-08, reporting Anthropic) of an audit that planted older-model harness patterns into a support-desk agent. Removing them cut cost per ticket by about 23% on average, with accuracy up about 0.8 points. Single patterns added cost: re-checking after every action about 23% with no gain, reviewing every tool call about 89%, and forcing a specialist subagent about 55%. Anthropic called the planted results "illustrative", and the survey grades the evidence low to moderate. The task is support tickets, not code; the accuracy criterion, attempts, models and human effort are unknown, and no independent reproduction is reported. Atlas reads this as counterevidence to forced delegation or blanket review as defaults, not a measured cost for coding agents. [Survey, audit](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L7); [subagent reuse](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L16-L18).

### Reference precision and edit success can move in different directions

The survey summarizes a preliminary study, "Does a Language Server Save Tokens for Coding Agents?" (arXiv 2608.13568), on three repositories with Opus 4.8, Sonnet 4.6 and Haiku 4.5. For finding all call sites, the language server had precision 1.00 against 0.76 for grep, at a 12–19% token premium for the stronger models. In single-file edits grep led on pass@1, 0.83 against 0.58. In multi-file renames grep scored 1.00 and the language server 0.67–0.83, because semantic references skip comments. When free to choose, agents used the language server in 0–6% of localization tasks. The survey grades the study moderate and preliminary. The measures concern different tasks and cannot be collapsed into one ranking; acceptance details, retries, human effort, independent reproduction and artifact functionality are unknown. [Survey, language-server study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L45).

### A richer judging prompt can move false rejection in the wrong direction

The survey reports a study (arXiv 2603.00539) of GPT-4o judging code against requirements without running it. GPT-4o falsely rejected correct code 26–36% of the time with a minimal prompt and 73–88% with a richer prompt, while false acceptance fell to about zero. Running the code against tests to check rejections cut false rejection from 55% to 16% and from 69% to 29%. The survey grades the study moderate. This evaluates one model's code judgment under the study's conditions, not human acceptance or richer prompts in general. Test quality, attempts, cost, transfer to other models, independent reproduction and artifact functionality are unknown. [Survey, judge studies](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md#L49-L51).
