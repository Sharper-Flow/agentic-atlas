+++
id = "charoenwet-2026-terminal-agent-review"
title = "Agentic Code Review in the Terminal: A Trajectory-Level Analysis of Behavior, Cost, and Human-Alignment"
source = "Wachiraphan Charoenwet, Kla Tantithamthavorn, Patanamon Thongtanunam, Hong Yi Lin, Minwoo Jeong and Ming Wu, arXiv:2607.16740v1, https://arxiv.org/abs/2607.16740v1"
kind = "preprint"
date = "2026-07-18"
topics = ["code-review", "cost-and-models"]
related = ["lin-2026-coderabbit-reviews-in-the-wild", "xiang-2026-cross-model-code-review"]
+++

# Agentic code review in the terminal

## Scope and currency

Charoenwet and coauthors' [preprint, version 1](https://arxiv.org/html/2607.16740v1), was submitted on 2026-07-18; last checked 2026-12-15. Discovery came from the pinned [resources.csv](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/data/resources.csv), row `ale-0426`, and its [README line 1096](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1096). Topics: [code review](../../TOPICS.md#code-review) and [cost and models](../../TOPICS.md#cost-and-models).

The study reconstructs 362 public repository review tasks in Harbor, with historical human comments as reference. It compares terminal reviewers and static reviewers, then examines available terminal trajectories. Model and CLI versions, prompts, datasets, pricing and paper revisions could change the results. The paper is a preprint; refereeing is unknown. Some authors work for Atlassian, whose Rovo Dev is evaluated.

The authors' [Zenodo package](https://doi.org/10.5281/zenodo.20131996) lists downloadable data and scripts; package execution and functionality were not checked. Independent reproduction, with or without those artifacts, is unknown. The related Lin paper shares authors and a product but describes different datasets and outcomes; whether any individual repositories or runs overlap is unknown.

## Evidence

### Two terminal reviewers had higher benchmark comment-match rates, not universal precision

In [§§3.1–3.2 and Table 1](https://arxiv.org/html/2607.16740v1#S4.T1), Charoenwet and coauthors report that 5.81% of Rovo Dev 0.13.61's 860 comments and 5.60% of Claude Code 2.1.72's 947 comments satisfied both localization and human alignment. The five static reviewers ranged from 1.72% to 2.61%; Gemini CLI 0.32 reached 2.30% and CodeRabbit 0.3.7 reached 1.37%. Thus the blanket claim that every terminal reviewer outperformed every static reviewer is unsupported.

Localization means within five lines of a historical human comment; an LLM judge assesses human alignment. Both conditions define the paper's overall comment score, a proxy for precision against recorded comments, not independently verified correctness. An unmatched comment may identify a real issue absent from the reference. A task is “accomplished” if at least one comment meets both criteria; this is not developer acceptance, a fix, merge, or an engineering outcome.

The authors filtered 30,000 candidate issue–PR–commit tasks by repository size, accessible commits and matching hunks, sampled by diff size, and manually retained 362 tasks with substantive human comments. The target is the combined reviewer and harness on selected historical changes. The terminal systems use Gemini 2.5 Flash, Claude Sonnet 4.6 for Claude Code and Rovo Dev, and an undisclosed CodeRabbit model; static systems use different models and fixed input. Temperature was zero; budgets, retries, actual successful task counts, human effort and total experiment cost are not reported in the paper. Different models, prompts and access prevent attributing the result to repository exploration alone. Judgment errors, reference incompleteness and selection limit applicability; independent reproduction is unknown.

This claim **extends** [Lin and coauthors' study of developer feedback](lin-2026-coderabbit-reviews-in-the-wild.md#among-replied-to-comments-developers-rejected-more-than-half): this benchmark measures judged historical-comment alignment, whereas Lin classifies actual replies to selected CodeRabbit PR comments. The outcomes and populations differ and neither establishes the other's acceptance rate.

### Estimated token costs and phase allocations differed by reviewer

In [§3.2.4 and §4 RQ1–RQ3](https://arxiv.org/html/2607.16740v1#S4), Charoenwet and coauthors estimate per-phase cost from token usage rather than measuring invoices or total human and infrastructure cost. Rovo Dev averaged $0.75 for validation and $0.44 for exploration per task; Claude Code averaged $0.10 for exploration; Gemini CLI averaged at most $0.007 per phase. Rovo Dev averaged 7.4 validation and 5.5 exploration steps; Claude Code averaged 7.5 exploration steps. Gemini CLI averaged at most one step per phase. These are phase-level means, not total cost per accepted result.

Keyword matching assigns steps and tool calls to phases; the authors report manual validation but do not quantify its accuracy in the paper. Tool calls and steps are activity proxies, not proof of waste, elapsed time or causal overhead. CodeRabbit is excluded from trajectory analysis because internal trajectories were unavailable. Models, native tools and prices vary; pricing assumptions, retries, full attempt costs, human review effort and independent reproduction are unknown. The observed differences apply to these combined systems and tasks, not to all terminal review.

This cost observation **extends** [Xiang and coauthors' review-cost comparison](xiang-2026-cross-model-code-review.md#review-added-cost-and-sometimes-regressed-passing-drafts): both report token-based estimates, but Xiang studies static review of generated contest solutions and hidden-test passage, not terminal review comments or phase costs. Neither result measures the full cost of an accepted engineering change.

### Planning and validation were associated with benchmark outcomes, not shown to cause them

In [§3.2.3, §3.2.5 and §4 RQ4](https://arxiv.org/html/2607.16740v1#S4), Charoenwet and coauthors compare accomplished and unaccomplished tasks, excluding partially accomplished tasks. Accomplished trajectories showed more keyword-labelled planning effort for Rovo Dev and Gemini CLI, with Mann–Whitney U test p < 0.05. Unaccomplished trajectories showed more validation effort in the descriptive comparison; the paper reports no significance test for that difference. The paper does not establish a significant planning difference for Claude Code or show that changing planning or reducing validation causes better results.

Accomplishment means at least one generated comment met both the five-line localization and LLM-judged alignment conditions, not that a developer accepted the review. Keyword phase labels can misclassify intent; reference gaps and judge errors affect outcome labels. The excluded middle group, unknown group counts and observational comparison limit interpretation. Different task difficulty or other unmeasured conditions may account for the association. The paper reports no intervention, total cost per accepted change or independent reproduction; this evidence does not justify dropping validation.
