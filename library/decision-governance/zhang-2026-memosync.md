+++
id = "zhang-2026-memosync"
title = "MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts"
source = "Zhang, B., Li, J., Luo, C., Tang, Y., Zhang, W., Piao, S., Liu, D., Ma, S., Ma, X. MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts. arXiv:2611.24165, 2026. https://arxiv.org/abs/2611.24165"
kind = "preprint"
date = "2026-11-18"
topics = ["decision-governance", "human-supervision", "context"]
related = ["zhou-2026-tellonce"]
+++

# MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts

## Scope and currency

- Source date: arXiv v1, 2026-11-18. No venue is given, so refereeing is
  unknown.
- Last checked: 2026-12-15, HTML full text of v1, including limitations;
  appendices were read only for the baseline and calibration descriptions.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: projects different enough that memory should not transfer;
  longer collaborations; a study that separates review, selection, tracing
  and audit.
- Topics: [Decision governance](../../TOPICS.md#decision-governance),
  [Human supervision](../../TOPICS.md#human-supervision),
  [Context](../../TOPICS.md#context).

## Evaluation setup

Shared by the controlled-study claims below.

- Evaluation target: whether letting developers review, edit and scope what
  a coding agent remembers, and see which memories it uses, improves memory
  alignment and task results compared with automatic memory and a shared
  Markdown file.
- Conditions (§5.2): Auto, where the agent writes up to 50 memory entries
  without review and all are injected each turn; Static, a shared
  `MEMORY.md` that both can edit, injected in full each turn; MemoSync, where
  the agent proposes memory candidates, reports which items it will use and
  used, and the developer reviews, edits and scopes them, with an audit of
  memory use.
- Tasks: two full-stack rental applications from FullStack-Bench (Next.js,
  NestJS, PostgreSQL), two sessions each, project order counterbalanced; the
  second project shares the stack and structure so memory can transfer
  (§5.1).
- Agent: Claude Code 2.1.170 through the Claude Agent SDK with DeepSeek V4
  Flash at high reasoning effort, in an isolated container per participant.
  Run alone ten times per session without memory, the agent scored about
  50% of each session's maximum.
- Participants: 136 recruited through Prolific, 132 analysed (44 per
  condition), all with experience of at least one AI coding assistant; paid
  about $10 per hour; median 131 minutes (§5.4). Assignment to condition was
  balanced on self-reported agent-usage frequency and memory experience
  (§5.3, §5.4); the text also says "randomly assigned" (§5.2).
- Measures: task score from the benchmark's rubric scored by an LLM
  evaluator (GPT-5.6 Sol, extra-high reasoning); memory alignment and
  monitoring accuracy from participants' ratings of each stored item;
  control accuracy from an LLM evaluator rating whether desired memory was
  realized in the artifact (97.5% agreement with adjudicated human labels on
  200 items); action counts; Raw TLX workload; SUS (§5.5).
- Analysis: Kruskal–Wallis and Holm-corrected pairwise Mann–Whitney tests,
  with no correction across measures; negative-binomial models for counts;
  an exploratory mediation analysis (§5.6).
- Source quality: limited. A between-subjects study sized by an a priori
  power analysis (111 needed), but crowd participants on two similar
  benchmark projects for about two hours, one model, and a whole-system
  comparison that cannot separate mechanisms (§8.5). Seven authors are at the
  Hong Kong University of Science and Technology, one at Peking University
  and one at the Institute of Software, Chinese Academy of Sciences; funding
  is not stated in the text read, and product interest is unknown.
- Artifacts and reproduction: open source at github.com/SLEEPYBQ/MemoSync;
  functionality and independent reproduction are unknown.

## Evidence

### Reviewed, scoped memory scored higher than automatic memory or a shared file

- Author's claim, source and locator: MemoSync participants scored 59.8% of
  the maximum, against 47.7% for Auto and 51.1% for Static (both p < .001,
  r_rb = .68 and .49); Static also beat Auto (p = .006) (§6.2, finding 5).
- Evidence and conditions: the advantage was present from the first session.
  Between the last two sessions MemoSync rose 3.8 points while Auto fell 9.3
  (p = .010) and Static 5.9 (p = .075). Memory alignment on content was
  88.0% against 77.6% and 66.2% (§6.1, finding 1); on scope and on content
  plus scope MemoSync was significantly above Static but not Auto.
- Source quality and rationale: limited. Task scores come from an LLM
  evaluator on the benchmark rubric; the comparison is of whole systems.
- Independent reproduction: unknown.
- Applicability: partial. Short benchmark projects with a non-frontier model;
  the authors chose structurally similar projects so that transfer would
  help.
- Limitations and unknowns: which part (review of proposals, per-turn
  selection, execution tracing or audit) produced the gain is not separated,
  as the authors say (§8.5).
- Relations: none.

### Automatic memory was better aligned than a shared file but scored lower

- Author's claim, source and locator: "Memory alignment and task performance
  traded off between Auto and Static" (§6.2, finding 7). Auto had higher
  content alignment (77.6% against 66.2%) but lower task scores (47.7% against
  51.1%).
- Evidence and conditions: the authors attribute this to Auto's 50-entry
  cap and summarization discarding reusable detail, while Static kept
  accumulating detail that participants lost track of; Static's alignment
  dropped at the first session of the second project (fig. 13).
- Source quality and rationale: limited; the mechanism is the authors'
  explanation, not tested.
- Independent reproduction: unknown.
- Applicability: partial; shows that "the developer agrees with what is
  stored" and "what is stored helps the task" can diverge.
- Limitations and unknowns: the Auto cap followed one vendor's documented
  limit; other caps were not tried.
- Relations: none.

### Ten times more memory oversight actions came with no detected increase in workload

- Author's claim, source and locator: MemoSync participants made 70.3
  monitoring actions on average against 7.3 (Auto) and 8.7 (Static), and 25.3
  control actions against fewer than one; no condition differences were
  detected in monitoring or control workload, usability or active time, and
  equivalence tests supported equivalence within a medium effect for
  workload (§6.3, finding 8).
- Evidence and conditions: Raw TLX after each session; TOST with a margin of
  d = 0.5.
- Source quality and rationale: limited; self-reported workload over about
  two hours.
- Independent reproduction: unknown.
- Applicability: partial. In a week-long deployment with nine developers,
  participants asked for fewer confirmations of simple instructions and
  wanted the system to judge when confirmation was needed (§7.2), so the
  cost of oversight may show over longer use.
- Limitations and unknowns: long-term fatigue was not measured.
- Relations: none.

## Findings

- In a controlled study with 132 crowd developers, a coding agent whose memory
  the developer reviewed, scoped and could audit scored higher than automatic
  memory or a shared file, with more oversight actions and no detected rise
  in workload. The mechanisms were not separated.

## Hypotheses

- Atlas inference: making the agent show which remembered rules it will use,
  and letting a person approve what becomes durable, can improve outcomes
  without measured extra burden in short sessions. Counterevidence would be
  a longer study where the review burden grows or where projects differ
  enough that carried-over memory hurts.
