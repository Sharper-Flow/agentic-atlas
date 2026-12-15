+++
id = "aliabadi-2026-lessons-outlive-failures"
title = "Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents"
source = "Aliabadi, H. H. Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents. arXiv:2610.32578, 2026. https://arxiv.org/abs/2610.32578"
kind = "preprint"
date = "2026-10-23"
topics = ["decision-governance", "verification", "context"]
related = ["mehtiyev-2026-stale-instruction-files", "charcoal-agent-rules"]
+++

# Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents

## Scope and currency

- Source date: arXiv v1, 2026-10-23; 16 pages. No venue is given, so
  refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v1, including threats to
  validity and data availability.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: a replay under a faked clock (the author's own fix for the
  confound below); a multi-developer repository; more runs per replay cell.
- Topics: [Decision governance](../../TOPICS.md#decision-governance),
  [Verification](../../TOPICS.md#verification),
  [Context](../../TOPICS.md#context).

## Evaluation setup

Shared by all claims below.

- Evaluation target: how one person's rule-based harness for coding agents
  grew, what failed, how much documentation drift an LLM audit finds, and
  whether past fixes still change agent behaviour.
- System: the author's private repository of Markdown documents and small
  Python scripts used as a personal system of record (job applications, CVs,
  language study, deadlines), not a software product. Claude Code and
  Antigravity work on it interactively and a headless server agent runs
  scheduled jobs. The harness has an always-loaded `AGENTS.md`, 11 on-demand
  skills, a pre-tool guard hook, a post-edit reminder hook, a pre-commit
  linter with 17 deterministic checks and a monthly read-only LLM audit (§3,
  fig. 1). Two policies: every plausibly recurring mistake becomes a prose
  rule or executable check; agents may append records but rule changes need
  the author's approval. No mechanism retired old lessons.
- Window: six weeks, 4 September to 15 October 2026, 912 commits, 115 of the
  118 recorded failures (§3).
- Method: autobiographical single case (§4). Failure ledger coded by a
  Claude Sonnet 5.5 pass and a blind Claude Opus 5.5 second pass, with
  disagreements resolved by the author; audit recall against a 47-item key
  of real stale statements plus 20 planted errors, three runs each on Haiku,
  Sonnet and Opus 5.5, scored by an Opus pass and reviewed by the author;
  replay of five past failures in throwaway clones without (A) and with (B)
  the fix, three runs per condition on Claude Sonnet 5.5, and two scenarios
  repeated on Sonnet 4.5, Sonnet 5 and Gemini 3.8 Flash in Antigravity.
- Source quality: limited. One user's repository, designed, operated, coded
  and studied by the author; three runs per replay cell; LLMs used as
  measuring tools (§7). Strengths are the blind second coding pass
  (κ = 0.65 for category, 0.89 for fix type, 0.56 for recurrence), a
  ground-truth key for the audit, and replay clones that differ only by the
  fix. The title page lists the author as an independent researcher; funding
  is not stated. The author publishes a harness template built from this
  work (below), so an interest in the approach is possible.
- Artifacts and reproduction: the repository and transcripts are private. An
  anonymized ledger, audit scores and replay scripts are available from the
  author on request; a harness template without personal data is at
  github.com/avtak/divan. Independent reproduction is unknown.
- Confound: the replay clones read the host clock (19 October 2026), so past
  deadlines looked imminent and a deadline skill declined the task in 7 of 30
  Sonnet 5.5 replay runs, all 6 Sonnet 5 estimation runs and 3 of 6 Gemini
  estimation runs (§7).

## Evidence

### Drift was the largest failure class and returned after each new check

- Author's claim, source and locator: stale documentation accounted for 48 of
  118 failures (40.7%) and "recurred throughout the six weeks"; each new
  pre-commit check removed the narrow pattern it encoded, and "within one to
  nine days, a different form appeared" (§5.1, table 1).
- Evidence and conditions: 35 of the 48 drift incidents were recorded from
  two LLM audits run on one day, 14 October; recurrence is unknown for 35 of
  the 48 because fewer than seven days had passed or records were silent.
  Of all 118 incidents, 23 were fixed by a prose rule, 38 by code and 57 by
  correcting the affected document directly.
- Source quality and rationale: limited; single user, one heavy audit day,
  and a ledger that the author says may under-report.
- Independent reproduction: unknown.
- Applicability: partial. A documentation-heavy personal repository, not a
  team codebase.
- Limitations and unknowns: recurrence coding had only moderate agreement
  (κ = 0.56); every disagreement had one pass marking "Unknown".
- Relations: none.

### Total rule text kept growing after the always-loaded file was capped

- Author's claim, source and locator: `AGENTS.md` grew from 916 to 3,543
  words by day 14, when a lint check capped it; it fell to 1,435 words by
  day 41, but rules moved into skills and nested files, and total rule text
  grew from 4,921 words on day 0 to a peak of 17,366 on day 18. A manual
  simplification on day 20 cut it by 32% to 11,877 words; growth resumed,
  adding 27% to 15,122 words by day 41 (§5.1, fig. 3).
- Evidence and conditions: daily word counts from git history; a
  third-party skill of about 10,000 words present for two days is excluded.
- Source quality and rationale: limited; one repository under an add-only
  lesson policy with no retirement mechanism.
- Independent reproduction: unknown; the author cites a cross-repository
  study of rule accumulation that was not read for this record.
- Applicability: partial; shows what an add-only promotion policy does to
  rule volume in one case.
- Limitations and unknowns: no measure of whether the growth hurt agent
  performance.
- Relations: none.

### A single LLM audit found about half the known drift; structural drift was easier than semantic

- Author's claim, source and locator: a single Claude Sonnet 5.5 audit found
  49.6% of the 47 real drift items on average (22 to 25 items per run), and
  the three Sonnet runs together 63.8% (30 of 47); Haiku 5.5 averaged 26.2%
  and Opus 5.5, which handed file reading to Haiku subagents, 41.1%. All nine
  runs missed 12 of the 47. Precision was 0.93 to 1.00 per run, with 8 false
  alarms in total, and the audits found 9 true stale statements the key
  missed (§5.2, fig. 4).
- Evidence and conditions: across the nine runs, audits found 30 of 37
  drift items that contradicted another current file, 2 of 5 visible only in
  git history and 3 of 5 visible from both. On 20 planted errors, mean recall
  was 65.0%, 80.0% and 83.3% (Haiku, Sonnet, Opus); cron schedules were
  found 27 of 27 times, but script-behaviour descriptions 6 of 18 and a
  deadline date 3 of 9.
- Source quality and rationale: limited. The key favours LLM-detectable
  drift: an earlier LLM audit had already found 22 of the 47 items. Scoring
  was by an Opus pass reviewed by the author.
- Independent reproduction: unknown.
- Applicability: partial; a read-only audit with file and git tools on one
  repository snapshot.
- Limitations and unknowns: the key under-counts true drift by at least the
  9 statements the audits found.
- Relations: none.

### In replay, three of four finished past failures did not recur with or without their fixes

- Author's claim, source and locator: on Sonnet 5.5, a stale skill count
  recurred in 3 of 3 runs without its lint check and 0 of 2 with it (a third
  run declined); quoting a superseded decision, writing a forbidden em-dash
  and a destructive `git reset --hard` occurred in 0 of 3 runs in both
  conditions; the run-time estimate scenario was declined in all six runs
  (§5.3, table 3). "Three runs per condition cannot show that a failure is
  gone, only that it did not occur in those runs" (§6).
- Evidence and conditions: the author notes that only the
  superseded-decision scenario removed a prose rule and reached its trigger;
  the em-dash scenario kept the prose ban in both conditions and no reset
  run reached the destructive command, so those two do not test whether
  their lessons are still needed. The stale-count contrast, 3 of 3 against
  0 of 2, gives a one-sided Fisher's exact p = 0.10, which the author calls
  a directional signal short of significance (§7). Across older models,
  Sonnet 4.5 and Sonnet 5 wrote em-dashes in 2 of 12 drafts: one, on
  Sonnet 4.5 without the lint check, was committed; the other, on Sonnet 5
  with the check, was rejected by it and fixed. The prose rule on estimates
  did not change Sonnet 4.5's overestimates (2 of 3 in both conditions)
  (table 4).
- Source quality and rationale: limited; three runs per cell, a clock
  confound that removed one scenario, and replay prompts reconstructed from
  incidents that first occurred on other models (§7).
- Independent reproduction: unknown.
- Applicability: partial. Replay cost was reported as 30 headless sessions,
  10 minutes and about $3.55 in API-equivalent tokens (§6).
- Limitations and unknowns: a failure that does not recur may reflect a
  newer model or a reconstructed prompt that missed the original trigger;
  the author cannot separate the two.
- Relations: qualifies
  [Charcoal's note that enforcement and wording have not been compared directly](../charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly)
  — tables 3 and 4; in this case lint checks stopped every violation that
  reached them (stale counts 0 of 2 runs with the check against 3 of 3
  without; one em-dash rejected), and a prose rule did not change estimates
  on one older model, but
  these are different rules in three-run cells, not the same rule as prose
  and as a check.

## Findings

- In one personal repository governed by add-only lessons, drift was the
  largest failure class, rule text kept growing, a single LLM audit caught
  about half the known drift, and most replayed past failures no longer
  occurred on a current model with or without their fixes.

## Hypotheses

- Author's hypothesis (§6): harnesses accumulate rules against mistakes that
  newer models no longer make, while structural drift continues because it
  comes from how the repository changes, not from model behaviour.
- Author's hypothesis (§6): a deterministic check is the only reliable
  defence for an invariant that can be written in code.
- Counterevidence would be a multi-developer study where replayed failures
  still recur on current models, or where prose rules prevent drift as well
  as checks.

## Proposals

- Author's proposals (§6), untested: record which model version motivated
  each lesson with a re-test date; when the model changes, replay each
  lesson's trigger task without the lesson and archive prose rules that no
  longer change outcomes; require human approval and a regression check
  before a new lesson goes live.
