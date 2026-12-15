+++
id = "young-2025-anthropic-long-running-agent-harnesses"
title = "Effective harnesses for long-running agents"
source = "Young, J. (Anthropic). Effective harnesses for long-running agents. Anthropic Engineering, 2025-11-26. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents"
kind = "engineering blog post"
date = "2025-11-26"
topics = ["state-concurrency-and-recovery"]
related = ["salle-2026-compaction", "advance-execution-recovery", "charcoal-communicating-with-agents"]
+++

# Effective harnesses for long-running agents

## Scope and currency

- Source date: 2025-11-26.
- Last checked: 2026-12-15, full post.
- Publication status: company engineering blog post; not peer reviewed.
- Version, model, harness, task and environment: Claude Opus 4.5 on the
  Claude Agent SDK, building a web-app clone from a one-line prompt across
  many context windows. Internal experimentation; no task counts, runs or
  measurements are reported.
- Stale triggers: later Anthropic guidance on multi-session work, or a
  measured comparison of resume methods.
- Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Evidence

This is a vendor's practitioner report. Its claims are observations from
internal experiments and recommendations, with no stated method, sample or
baseline, so each is graded limited and none is an evaluation.

### Anthropic reports that compaction alone did not carry a long build across sessions

- Author's claim, source and locator: with only a high-level prompt and
  compaction, the agent tried to build too much at once, ran out of context
  mid-feature and left the next session to guess what had happened; later,
  a fresh session would see progress and "declare the job done" ("The
  long-running agent problem").
- Evidence and conditions: internal runs on one web-app task; counts unknown.
- Source quality and rationale: limited; an author observation with no
  method, from a vendor that sells the model and SDK.
- Independent reproduction: unknown.
- Applicability: long, multi-session builds from a short prompt.
- Limitations and unknowns: how often each failure occurred is not reported.
- Relations: none.

### Anthropic proposes resuming from git history, a progress file and a feature list rather than from the transcript

- Author's claim, source and locator: a first session writes an `init.sh`
  script, a progress log and an initial commit, plus a JSON list of more than
  200 end-to-end features all marked failing. Each later session reads the
  progress file and git log, runs a basic end-to-end check, picks one
  failing feature, and ends with a commit and a progress note ("Environment
  management", "Getting up to speed"). The two "agents" differ only in their
  first user prompt (footnote 1).
- Evidence and conditions: the authors' working practice; they report it
  "increased efficiency" without a measurement.
- Source quality and rationale: limited; a recommendation, not a tested
  comparison with transcript-based resumption.
- Independent reproduction: unknown.
- Applicability: work that can be split into independently checkable
  features and committed in clean states.
- Limitations and unknowns: no ablation; the post does not say what happens
  under this design when a session ends mid-feature, for example after a
  crash. The post says the demonstration is optimized for full-stack web-app
  development and leaves open whether a multi-agent design would do better
  ("Future work").
- Relations: none.

### Anthropic reports agents marked features done without end-to-end tests until given browser automation

- Author's claim, source and locator: absent explicit prompting, the agent
  marked features complete after unit tests or curl calls that did not show
  the feature working end to end; prompting it to test through browser
  automation "dramatically improved performance", although some bugs, such as
  ones involving browser-native alert dialogs, stayed hard to see ("Testing").
- Evidence and conditions: one web app; no figures.
- Source quality and rationale: limited; one lab's report on one
  application, with no figures.
- Independent reproduction: unknown.
- Applicability: self-verification by the working agent; it is not
  independent verification.
- Limitations and unknowns: "dramatically" is unquantified.
- Relations: supports
  [Charcoal's request for evidence of the full behavior](charcoal/02-communicating-with-agents.md#request-evidence-of-the-full-behavior)
  — "Testing"; Charcoal cites this post second-hand, through a reviewer, for
  the same observation that agents marked features done without end-to-end
  testing. Both rest on this one post, so the support is not independent.

### Anthropic reports the model was less likely to overwrite JSON than Markdown status files

- Author's claim, source and locator: after experimentation the team kept
  the feature list in JSON, because the model was "less likely to
  inappropriately change or overwrite JSON files compared to Markdown files";
  agents were told to change only each feature's `passes` field ("Feature
  list").
- Evidence and conditions: unreported.
- Source quality and rationale: limited; an anecdote.
- Independent reproduction: unknown.
- Applicability: agent-maintained status records.
- Limitations and unknowns: no measurement.
- Relations: none.

## Findings

One lab reports that compaction alone did not carry a long build across
context windows, and that a fresh session could resume from the repository,
a short progress file and a structured feature list. The post gives no
measurements. It supports treating durable repository state as the hand-over
between sessions, as a practice to test, and it flags two failure modes to
check for: unfinished work left undocumented, and premature "done".
