+++
id = "tantithamthavorn-2026-rovodev"
title = "RovoDev Code Reviewer: A Large-Scale Online Evaluation of LLM-based Code Review Automation at Atlassian"
source = "Kla Tantithamthavorn et al., arXiv:2601.01129v2, https://arxiv.org/abs/2601.01129v2"
kind = "preprint"
date = "2026-01-20"
topics = ["code-review"]
related = ["lin-2026-coderabbit-reviews-in-the-wild"]
+++

# RovoDev Code Reviewer at Atlassian

## Scope and currency

Tantithamthavorn et al., [version 2](https://arxiv.org/html/2601.01129v2),
checked 2026-12-15. The [ACM text](https://doi.org/10.1145/3786583.3786851)
was inaccessible; differences are unknown. Topic:
[code review](../../TOPICS.md#code-review). This is a vendor study on
internal data. Revisit for changes to the reviewer, rollout or metrics.
Independent reproduction is unknown.

## Evidence

### A line changed after 38.70% of automated comments

The authors report [code resolution rates](https://arxiv.org/html/2601.01129v2#S4)
of 38.70% for RovoDev comments and 44.45% for human comments. They count
changes to commented lines in the next commit. Ordinary edits can also
change those lines. The metric establishes neither that a comment caused
an edit nor that the edit fixed a defect.

This **extends** [Lin et al.'s study of replies to CodeRabbit](lin-2026-coderabbit-reviews-in-the-wild.md#among-replied-to-comments-developers-rejected-more-than-half):
line changes and expressed agreement among people who replied are different
outcomes, not comparable acceptance rates.

### Pull requests with automated comments had shorter median cycle times

For standard repositories, median cycle time was 14.35 hours for 43,633
pull requests with RovoDev comments versus 20.73 hours for 42,981 without
([Table 1](https://arxiv.org/html/2601.01129v2#S4.T1)).
This large observational comparison groups changes by whether they drew
comments, not by random assignment to review. The groups may differ in
complexity. Cycle time is not reviewer effort, defect yield or total cost
per accepted change. The study did not move review between checkpoints.
