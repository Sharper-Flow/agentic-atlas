+++
id = "advance-execution-model-slots"
title = "Advance research on code orchestration and model slots"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-and-model-slots/01-code-as-orchestration-evidence.md"
kind = "research report"
date = "2026-12-11"
topics = ["orchestration", "cost-and-models"]
related = ["oota-2026-planning-as-routing"]
+++

# Advance research on code orchestration and model slots

## Scope and currency

Checked 2026-12-14 at the pinned revision. The report [presents](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-and-model-slots/01-code-as-orchestration-evidence.md#L3-L4) external evidence and inference, not agreements or technology choices. Every external source was read as a fetch-tool summary, not raw text; the author did not see tables directly, and inherited sources were not re-fetched. Revisit after primary-source verification or a new matched evaluation. Topics: [Orchestration](../../../TOPICS.md#orchestration), [Cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### Process compliance is not the same as optimal task structure

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-and-model-slots/01-code-as-orchestration-evidence.md#L20-L24) grades M the claim that agents follow a process held in code more reliably than one written in the prompt. In SOPBench (arXiv 2503.08669; 7 synthetic service domains, 903 test cases), models given the procedure in the prompt passed 33.3% to 76.1% of cases. One added line of time pressure cut o4-mini-high from 93.7% to 37.4% on a tested subset. In Blueprint First (arXiv 2508.02721), an expert-written procedure run as code scored 67.7 against 57.6 for function calling with the same model on τ-bench; the report grades it L-M. These separate studies support concern about prompted compliance, not a universal fixed workflow. The report cites vendor advice that agents beat fixed workflows on open-ended tasks. Model-written test cases, one model and vendor-affiliated authors limit transfer to software work. Independent reproduction and artifact functionality were not checked.

A separate primary study, [Oota et al.](../../orchestration/oota-2026-planning-as-routing.md#generic-agents-often-did-not-keep-the-structure-of-a-plan-they-had-written), **supports** this report's claim from different tasks: plans given only as context were often not kept, while executors that held the structure in code kept it by construction.

### Crystallization has an uncontrolled operational precedent

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-and-model-slots/01-code-as-orchestration-evidence.md#L37-L40) describes Progressive Crystallization (arXiv 2607.07052), a single-author preprint from one network-operations team. Repeated model steps are promoted toward templates and rules under stated criteria, with human review before the model is removed and demotion on failure or regression. Over eight months the author reports the deterministic share rising from 0 to about 45% and per-incident agent cost falling by over 70%. The report grades this L-M. One organization, no controlled comparison and highly repetitive incidents limit applicability to novel engineering tasks; the author reports smaller benefit where cases are novel. The token figures are per run, not peak per-request context, which [no source in the report measured](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-and-model-slots/01-code-as-orchestration-evidence.md#L17). Reproduction and artifact functionality are unknown.
