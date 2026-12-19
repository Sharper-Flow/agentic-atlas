+++
id = "shen-tamkin-2026-skill-formation"
title = "How AI Impacts Skill Formation"
source = "Shen, J. H., Tamkin, A. How AI Impacts Skill Formation. arXiv:2601.20245v3, 2026-11-23. https://arxiv.org/html/2601.20245v3"
kind = "preprint"
date = "2026-11-23"
topics = ["human-supervision"]
related = ["anthropic-2026-coding-skill-formation", "osmani-2026-agentic-skill-decay"]
+++

# How AI Impacts Skill Formation

## Scope and currency

Shen and Tamkin's [version 3 preprint](https://arxiv.org/html/2601.20245v3) is dated 2026-11-23; checked 2026-12-17. It reports the same study as [Anthropic's article](anthropic-2026-coding-skill-formation.md#anthropic-reports-a-lower-immediate-quiz-score-but-no-significant-speedup), later cited by [Osmani](osmani-2026-agentic-skill-decay.md#anthropic-measured-lower-immediate-quiz-scores-with-assistance); neither is an independent replication. New versions, replications, models or longer follow-up may change applicability. Topic: [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### AI assistance lowered immediate quiz scores on one unfamiliar library task

In a randomized experiment, 52 crowd workers with Python experience learned Trio through two tasks; 26 had access to a GPT-4o coding assistant, and 26 did not. All took an unaided 27-point quiz immediately afterward. The [paper §5.2.2](https://arxiv.org/html/2601.20245v3#S5.SS2.SSS2) reports a 4.15-point mean gap, about 15.4 percentage points, lower with assistance (Cohen's d=0.738, p=0.01). [Table 1](https://arxiv.org/html/2601.20245v3#S4.T1) reports at least seven years of coding for 14 of 26 assisted and 15 of 26 control participants; coding years do not establish career level.

Random assignment supports the group comparison, but the sample, single library and brief task limit generalization. The quiz measures immediate performance, not delayed retention or transfer. Independent replication is unknown. This **qualifies** [Osmani's account](osmani-2026-agentic-skill-decay.md#anthropic-measured-lower-immediate-quiz-scores-with-assistance): his "17% difference" follows the article's rounded averages, while the paper reports the more precise gap.

### Completion time did not differ significantly in the main study

[Section 5.2.2](https://arxiv.org/html/2601.20245v3#S5.SS2.SSS2) reports no significant completion-time difference. Four of 26 controls did not finish the second task within 35 minutes, while all assisted participants did; this time limit censors completion times. The result establishes neither a speedup nor a slowdown. One setting and a small sample limit inference; independent replication is unknown.

### Observed interaction patterns do not establish which approach causes learning

The authors grouped screen-recorded behavior into six patterns in [§6](https://arxiv.org/html/2601.20245v3#S6). Small groups using conceptual questions or explanations scored higher than some heavily delegating groups. These post hoc patterns were not randomized, so selection and prior differences may explain associations. One recording was unavailable; independent replication is unknown.
