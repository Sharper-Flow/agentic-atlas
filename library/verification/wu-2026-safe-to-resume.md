+++
id = "wu-2026-safe-to-resume"
title = "Safe to Resume? Breaking Execution Continuity of Agent Execution via Rollback"
source = "Wu, G., Li, D., Jiang, K., Niu, J., Wang, C., Zhang, Y. Safe to Resume? Breaking Execution Continuity of Agent Execution via Rollback. arXiv:2608.29381v1, 2026. https://arxiv.org/html/2608.29381v1"
kind = "preprint"
date = "2026-08-29"
topics = ["verification", "security-and-trust", "state-concurrency-and-recovery"]
related = ["concord-mechanism-hardening"]
+++

# Safe to Resume? Breaking Execution Continuity of Agent Execution via Rollback

## Scope and currency

- Source: [Wu et al., arXiv v1](https://arxiv.org/html/2608.29381v1), checked 2026-12-17; [abstract record](https://arxiv.org/abs/2608.29381) confirms the title. Independent reproduction and artifact functionality are unknown.
- Five evaluated frameworks, DeepSeek-v4 and benchmark tasks under the authors' checkpoint settings; revisit after framework changes, corrections or independent replication.
- Topics: [Verification](../../TOPICS.md#verification), [Security and trust](../../TOPICS.md#security-and-trust), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### A restored checkpoint can preserve a result while its dependencies differ

The authors' [execution-continuity model](https://arxiv.org/html/2608.29381v1#S3.SS2) distinguishes accurate checkpoint restoration from a recovered state and subsequent actions justified by one valid history. [§IV](https://arxiv.org/html/2608.29381v1#S4) identifies omitted or inconsistent internal state, changed external dependencies, nondeterministic replay and external effects absent from restored records. A prior validation may refer to a different artifact after recovery; a prior external effect may persist even if the restored state no longer records it.

The authors report three constructed security case studies and a [trace study](https://arxiv.org/html/2608.29381v1#S6.SS2): 241 TerminalBench and 106 AgentBench traces, each evaluated across five frameworks, for 1,735 framework-task executions. They select one random checkpoint per trace and validate candidate findings with native rollback; replay candidates receive three re-executions. Before validation, their agent pipeline marks as security-relevant any state or output whose change can cause task failure or alter the task outcome ([§VI-A](https://arxiv.org/html/2608.29381v1#S6.SS1)). These are hazards measured under selected benchmark conditions, not rates of real-world incidents, exploitation or deployment prevalence. Checkpoint policies differ between frameworks, so the paper cautions against ranking them directly.

The work is an author-reported preprint with constructed cases, benchmark tasks and model-assisted classification. Sampling, checkpoint choice, task distribution and that outcome-based definition of security-relevant state constrain the findings; neither complete coverage nor independent reproduction is established.

Relations: supports [Concord's report that checkpoint recovery does not restore every external effect](../concord/mechanism-hardening.md#checkpoint-recovery-does-not-restore-every-external-effect) — §II takeaway, §IV-E; Wu et al. find persistent external effects outside the recovery boundary of five frameworks, including LangGraph, from primary analysis rather than vendor descriptions. They did not examine Concord.
