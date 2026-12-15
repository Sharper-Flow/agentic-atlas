+++
id = "he-review-mandate"
title = "AI Writes Faster Than Humans Can Review: A Longitudinal Study of an Enterprise '2×' Mandate"
source = "Hao He et al., AI Writes Faster Than Humans Can Review: A Longitudinal Study of an Enterprise '2×' Mandate, arXiv:2607.01904v4, https://arxiv.org/html/2607.01904v4"
kind = "research paper"
date = "2026-12-01"
topics = ["human-supervision", "verification"]
related = ["chou-developers-as-managers"]
+++

# AI Writes Faster Than Humans Can Review

## Scope and currency

Checked 2026-12-14; arXiv v4. This longitudinal study covers one anonymized AI-forward enterprise from January 2024 through April 2026, using Cursor and Claude Code telemetry and pull-request records. Model use per developer is not recorded. Revisit for a revised paper, changed tools or independent replication. Topics: [Human supervision](../../TOPICS.md#human-supervision), [Verification](../../TOPICS.md#verification).

## Evidence

### Review load rose as the company increased pull-request throughput

[He et al. §§III–IV-C](https://arxiv.org/html/2607.01904v4#S4.SS3) report a panel of 802 developers and 196,212 non-bot pull requests (PRs) at one enterprise. Per-capita PR throughput approached double the earlier level ten months after a June 2025 target. PR volume grew 3.1 times while the reviewer pool grew 1.5 times; load per reviewer roughly doubled. The share of PRs receiving human review fell from 89% to 68%, while automated AI review coverage rose from about 19% to 84%.

The longitudinal internal records provide a large within-company description; tool adoption and organizational changes were not randomized. The enterprise paid for tools without seat or token limits, so findings need not transfer to other organizations. Review events indicate coverage, not review quality or attention; the study does not measure concurrent agents. The authors state that the analyzed data are proprietary and cannot be shared, so artifacts are unavailable; independent reproduction is unknown.

This finding **extends** [Chou et al.'s observed response-checking practice](chou-developers-as-managers.md#response-checking-alone-followed-40-of-retained-prompts-on-average) to organizational PR review (§IV-C). The studies measure different checking stages and do not replicate one another.

### Commented human review declined while silent approvals per reviewer rose

[He et al. §IV-C and Appendix C-B](https://arxiv.org/html/2607.01904v4#A3.SS2) report that the share of PRs with a human-written review comment declined from about 39% to 21%, while the share with silent approval stayed near 50%. The median reviewer's silent approvals approximately doubled while commented reviews remained near three per month. The relative composition of remaining human reviews therefore shifted toward approval without comment; the percentage of all PRs with silent approval did not rise.

Review records support these descriptive counts but cannot establish how carefully a reviewer inspected code. A comment is an imperfect proxy for substantive review; review automation and organizational change coincide with adoption. One firm's non-random rollout limits causal attribution and transfer. The review data are proprietary and unavailable; independent reproduction is unknown.

### AI-labeled pull requests had longer review and cycle times

[He et al. Table IV](https://arxiv.org/html/2607.01904v4#S4.T4) report that after the mandate, PRs carrying the company's created-by-ai label took about 20% longer from first human review to merge or close, and 22% longer from first commit to merge or close, than other PRs in a model controlling for author, month and change size. The label's attachment process is not observed, and the comparison is correlational.

The evaluation concerns engineering-process outcomes, with other PRs as baseline, rather than agent-count capacity or independently measured correctness. Merge or close is the observed endpoint; merge is not independent proof of quality. The dataset contains 196,212 non-bot PRs, but the relevant attempts, accepted results, retries, review effort and total monetary cost are not established by this comparison; cost per accepted result cannot be calculated. Selection into the label and residual differences may explain some association. The documented observational model supports the scoped comparison, not a causal latency penalty. The PR data are proprietary and unavailable; independent reproduction is unknown.
