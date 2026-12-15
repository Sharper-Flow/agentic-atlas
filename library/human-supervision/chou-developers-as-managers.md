+++
id = "chou-developers-as-managers"
title = "Developers as Managers of AI Agents: A Workplace Shadowing Study"
source = "Yi-Hung Chou et al., Developers as Managers of AI Agents: A Workplace Shadowing Study, arXiv:2610.33588v1, https://arxiv.org/html/2610.33588v1"
kind = "research paper"
date = "2026-10-24"
topics = ["human-supervision", "verification"]
related = ["wu-action-approval"]
+++

# Developers as Managers of AI Agents

## Scope and currency

Checked 2026-12-14; arXiv v1. The researchers observed 11 professional developers from two organizations working on their own tasks with Claude Code or Codex, then interviewed them. Observation lasted approximately 70–90 minutes per session; tasks varied, and the paper does not report which models participants used. Revisit for a revised paper, tools or independent replication. Topics: [Human supervision](../../TOPICS.md#human-supervision), [Verification](../../TOPICS.md#verification).

## Evidence

### Prompting and response checking occupied a third of observed time on average

[Chou et al. §§3–4.1](https://arxiv.org/html/2610.33588v1#S4.SS1) report approximately 15 hours of recorded workplace activity. Across the 11 sessions, prompt formulation and checking AI responses occupied an average 33.4% of session time: 11.3% and 22.1%, respectively. The researchers coded visible activity, not gaze, mental effort or correctness.

The documented coding and second-researcher review support a descriptive account of these observed sessions. Recruitment through two organizations, short meeting-free sessions, single-screen recording and possible observer effects limit transfer to ordinary full workdays. No non-agent baseline or controlled concurrency measure identifies a causal agent effect. The authors report a replication package with codebooks and anonymized coded activity sequences (§7); its functionality and independent reproduction are unknown.

This result **extends** [Wu et al.'s self-reported workload finding](wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand) with coded workplace activities (§4.1), not a replication of the survey's mental-demand measure.

### Observed task switching varied from zero to over 100 transitions per hour

[Chou et al. §4.2 and Table 3](https://arxiv.org/html/2610.33588v1#S4.SS2) report 0–101.6 task switches per hour across 11 workplace sessions, with 1–17 distinct tasks per participant. One developer switched most often among five tasks; another worked on 17 tasks with fewer switches per hour. A switch counts a transition between consecutive task-related activities, including a brief check.

The observed range describes the authors' coding rather than cognitive context switching or an effect caused by agents. The small, access-selected sample, short observation and task labels inferred from context when no branch identifier was visible (§3.2.2) constrain generalization. The study does not vary or estimate a concurrent-agent capacity. The authors report releasing the coded sequences behind these counts (§7); their functionality and independent reproduction are unknown.

### Response checking alone followed 40% of retained prompts on average

[Chou et al. §4.4](https://arxiv.org/html/2610.33588v1#S4.SS4) report that checking the AI response was the only coded subsequent checking practice for an average of 40% of participants' retained prompts. The researchers tracked checks until the next prompt in the same task or the end of the recording; later checks could be missed. Visible response checking does not establish whether a developer validated correctness.

The prompt-linked coding supports a bounded description of checking, not quality or an acceptance rate. This observational study has no assigned task acceptance criterion or non-agent baseline; accepted results, retries, total human effort and total cost of attempts are unknown. Cost per accepted result cannot be calculated. Selection, single-screen recording and differing tasks limit applicability. The authors report a replication package with coding guidelines for the prompt-centered analysis (§7); its functionality and independent reproduction are unknown.
