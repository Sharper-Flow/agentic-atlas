+++
id = "advance-briefs-source-verification"
title = "Advance source verification and orchestration tensions"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md"
kind = "research overview"
date = "2026-12-11"
topics = ["orchestration", "verification", "cost-and-models"]
related = ["advance-governance-transfer-screen"]
+++

# Advance source verification and orchestration tensions

## Scope and currency

This 2026-12-11 Advance report rechecks figures that earlier Advance briefs cited and compares proposed coordination mechanisms; it states that nothing in it is a decision. This record checked the pinned report on 2026-12-14. The report's author read papers through a fetch tool that returns a small model's summary of a stored full-text copy, not a line-by-line read; some appendices and several sources went unread. Changes in the papers, models or benchmarks warrant rechecking. Topics: [orchestration](../../../TOPICS.md#orchestration), [verification](../../../TOPICS.md#verification), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### An error-amplification contrast does not establish the cause of degraded performance

The report rechecks Scaling Agent Systems (arXiv 2512.08296) and confirms its 17.2× versus 4.4× trace-level error amplification for independent versus centralized agents. It adds that the paper's own regression found the error-amplification main effect not significant (p = 0.658) and attributed the gap to efficiency and overhead. The report concludes that the contrast should not be cited as the cause of degraded performance. The study compares agent configurations on 260 tasks from six benchmarks, not engineering outcomes. The summarizing tool covered about 100,000 of 120,729 characters; the tail, likely the appendix, was unread. The report rates its check medium to high confidence. Independent reproduction and artifact functionality are unknown. [Report, read method](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md#L5-L7); [figures and correction](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md#L17-L18).

### A matched writer-strategy comparison remains missing

The report finds no study comparing a single writer with parallel readers or reviewers against mediated multi-writer designs. It reports two such designs, each beating a weaker arm on Sonnet models. CAID's private worktrees with a test-gated merge beat a single agent: 59.1 versus 53.1 on Commit0-Lite and 63.3 versus 57.2 on PaperBench. STORM's mediated shared workspace beat worktrees on weighted Commit0-Lite, 46.2 versus 24.6, but had the worst PaperBench time efficiency. The report also separates failures: Cognition's practitioner critique concerns fragmented decisions, while CAID and STORM measure edit-conflict mediation. Its reconciled reading, one writer for decisions and mediated writes for code in disjoint scopes, is a proposal; the discriminating benchmark was not run. A [later Advance summary read](../governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence) **qualifies** the parallel gains as model- and repository-dependent. Other model rows went unread; run variance, independent reproduction, attempt costs and accepted engineering outcomes are unknown. [Report, CAID and STORM figures](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md#L21-L22); [writer-strategy tension](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md#L51-L56); [unrun experiments](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md#L81-L83).

### Brief-level evidence grades use incompatible scales

The report compares the strength scales of two earlier Advance briefs. One requires replication or preregistration for "strong"; the other accepts several independent studies or a controlled test across many models. Two studies that one brief grades moderate count toward the other's "strong" grade, and the scales treat author-built synthetic benchmarks differently. The report rates the inconsistency high confidence and the better scale medium. Atlas reads this as a reason to assess each underlying claim and method rather than carry a brief's label into a decision. The proposed common-rubric regrading was not performed, and no independent review of the comparison is reported. [Report, evidence-grade tension](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round2-c-tensions-and-source-verification.md#L65-L69).
