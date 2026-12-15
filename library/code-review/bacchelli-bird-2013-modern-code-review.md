+++
id = "bacchelli-bird-2013-modern-code-review"
title = "Expectations, outcomes, and challenges of modern code review"
source = "Bacchelli and Bird, ICSE 2013, https://doi.org/10.1109/ICSE.2013.6606617"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "orchestration"]
related = []
+++

# Expectations, outcomes, and challenges of modern code review

## Scope and currency

[Author copy](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf). Last checked: 2026-12-14. Microsoft CodeFlow teams, around 2012; human review, not an AI model or harness. Recheck with a new source revision or materially different review tools and workflows. Topics: [verification](../../TOPICS.md#verification), [orchestration](../../TOPICS.md#orchestration).

## Evidence

### Defect comments were less frequent than improvement comments in sampled discussions

Bacchelli and Bird report “165 (29%) comments” on code improvements and 78 (14%) on defects, fourth of nine categories (section V, Figure 4). They classified 570 comments from 200 randomly sampled CodeFlow threads with at least two comments; they also observed and interviewed 17 participants and surveyed 165 managers and 873 programmers (section III).

The peer-reviewed mixed-method study gives useful context, but selected multi-comment threads are not all reviews, comments are not defects found, and categories do not measure defects missed. The authors report a mismatch with expectations, not a controlled defect-detection rate. Artifacts, functionality and independent reproduction are unknown. Applicability to AI-agent review is partial at best: agents and their failure modes were not studied.

### Familiar reviewers were perceived to provide deeper feedback

Bacchelli and Bird report that 716 of 873 surveyed programmers said reviewers familiar with changed files give different feedback, described as “deeper, more detailed and insightful” (section VI.B). In section VII.A the authors recommend involving reviewers with prior context when seeking defects.

This is a self-reported perception supported by exploratory interviews, not a randomized comparison of reviewers or verified defect detection. The peer-reviewed method is accessible, but the Microsoft sample and response selection limit generalization. Artifacts, functionality and independent reproduction are unknown. Whether a separately prompted agent has equivalent contextual knowledge or independence is untested.
