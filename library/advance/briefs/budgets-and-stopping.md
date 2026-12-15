+++
id = "advance-briefs-budgets-and-stopping"
title = "Advance research on budgets and stopping"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md"
kind = "research overview"
date = "2026-12-09"
topics = ["cost-and-models", "orchestration", "verification"]
related = []
+++

# Advance research on budgets and stopping

## Scope and currency

This report surveys agent budget allocation and termination as of 2026-12-09; this record checked the pinned report on 2026-12-14. It mixes benchmark reports, product documentation and design proposals. Model, task and serving changes can make individual results stale. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [orchestration](../../../TOPICS.md#orchestration), [verification](../../../TOPICS.md#verification).

## Evidence

### Stopping savings depend on the serving regime

The report says a cost-aware early-exit study found that one policy saved 32.2% of tokens with cache forking but cost 120.9% extra with repeated black-box prefilling; aggressive policies could not be certified on AIME or GPQA. The study concerns math and science reasoning, not engineering outcomes. Probe costs were approximated and the serving table still needed checking. The report's author read source pages through model-written fetch summaries, not raw papers; independent reproduction and artifact functionality are unknown. This is a reason to measure actual serving costs, not proof that early stopping saves money on coding tasks. [Report, stopping results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L67-L73); [verification gaps and method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L160-L177).

### A budget threshold is not necessarily a strict spend bound

The report describes SDK budget checks after responses and possible overshoot from a response and running children; it also reports that a gateway's budget accounting can lag and fail open without its database. The author did not run these systems and used documentation summaries; versions and independent reproduction are unknown. These observations apply to the described implementations, not every cap, and require direct testing before adoption. [Report, implementation limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L83-L91); [unverified checks](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L144-L154).

### Equal-budget comparisons did not favor adding agents

The report relays Tran and Kiela's finding that single-agent systems matched or beat multi-agent systems at equal thinking-token budgets on two multi-hop reasoning benchmarks. It also relays SAIGE, which spawned a subagent only at a single-step dependency boundary: it used about the same tokens as a single agent, beat it on two of four benchmarks and trailed on Terminal Bench 2.1 (75.50 versus 76.71). The report grades this evidence moderate. Both were read through fetched summaries; the first paper's appendix, including the authors' noted Gemini budget-accounting artifacts, and SAIGE's ablations were unread. These benchmark results measure task scores, not accepted engineering changes; attempts, human effort and independent reproduction are unknown. They support delegating only when a bounded summary can carry the dependency, not a general cost ranking. [Report, lesson and findings](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L28-L28); [allocation results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L59-L59); [SAIGE](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L79-L79); [unverified items](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L163-L164).

### Phase allocation has a measurable setup cost

The report attributes to ZEBRA a phase-allocation experiment on APPS in which estimating utility curves cost about 33% of the budget and mid-run reallocation did not help. The report describes small benchmarks, mostly one model, and a truncated source page. Its authors' result does not establish that discovery-driven reallocation will help; that is a separate proposal. Attempts, accepted engineering outcomes, human effort and total cost are unknown. Independent replication is unknown. [Report, allocation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L75-L80); [report recommendations](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md#L109-L118).
