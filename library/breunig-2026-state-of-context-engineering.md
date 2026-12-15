+++
id = "breunig-2026-state-of-context-engineering"
title = "The State of Context Engineering: The Job is Knowing When to Be Deterministic & When to Be Probabilistic"
source = "Breunig, D. The State of Context Engineering: The Job is Knowing When to Be Deterministic & When to Be Probabilistic. dbreunig.com, 2026-10-24 (slides and edited transcript of the AGNTCon talk Context Fails & Fixes). https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html"
kind = "talk transcript"
date = "2026-10-24"
topics = ["context", "orchestration", "state-concurrency-and-recovery"]
related = ["hong-2025-context-rot"]
+++

# The State of Context Engineering

## Scope and currency

- Source date: 2026-10-24.
- Last checked: 2026-12-15, transcript page. Slides were not viewed as images.
  The talk's Hacker News discussion (item 50235780) was read on 2026-12-13
  and is opinion; it is not recorded here.
- Version, model, harness, task and environment: practitioner synthesis
  across harnesses; cited figures come from the sources he names.
- Stale triggers: the cited preprints' final versions; new harness-trained models.
- Topics: [Context](../TOPICS.md#context),
  [Orchestration](../TOPICS.md#orchestration),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Breunig names four context failure modes

- Author's claim, source and locator: **poisoning** ("when something gets into
  the context that shouldn't be there"), **distraction** (the context grows so
  long that the model focuses on it over its base knowledge), **confusion**
  (extraneous facts influence the model in ways not well understood) and
  **clash** (tools, skills and other information conflict) (slide "More
  Context, More Problems").
- Evidence and conditions: practitioner taxonomy illustrated with cited
  reports, such as the Gemini 2.5 technical report's Pokémon agent.
- Source quality and rationale: limited; an expert synthesis, not a study.
- Independent reproduction: not applicable.
- Applicability: long-running agents generally.
- Limitations and unknowns: the categories overlap and are not measured.
- Relations: supports
  [performance degrades unevenly with length](hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks)
  — distraction describes the same pattern at agent scale; no new measurement.

### The job is moving context assembly from model calls into deterministic code

- Author's claim, source and locator: "We're moving more and more of the work
  of assembling context from probabilistic model calls to deterministic code";
  six tactics recur: augmentation, tool loadout, quarantine, pruning,
  offloading and summarization (slide "Tactics for Context Engineering").
- Evidence and conditions: argument plus a demonstration adding four tactics
  to a small agent loop; an anecdote of an enterprise team whose agents
  degraded with 600 skills loaded at startup.
- Source quality and rationale: limited; argued and illustrated, not evaluated.
- Independent reproduction: not applicable.
- Applicability: harness design.
- Limitations and unknowns: no comparison of the tactics' costs or effects.
- Relations: none.

### Long-running agents show context inertia, and the cited fixes clear context while keeping the environment

- Author's claim, source and locator: models "hyper-focus on a hypothesis,
  subtask, or goal in their context, and keep pursuing it after they should
  stop." Cited fixes clear context and keep the workspace: Anthropic's
  Memento harness (a note about every 90 minutes, then a cleared context);
  Microsoft Research's Fork-and-Flush; and UC Berkeley's "Scaling Discovery
  Requires Forgetting," where on one optimization task (AHC014) four agents
  with forgetting scored 1,144,695 against 1,007,073 for four parallel agents
  and 961,136 for one agent (context inertia section).
- Evidence and conditions: figures as Breunig reports them; the underlying
  papers were not read for this record.
- Source quality and rationale: limited until the cited sources are curated;
  the Berkeley figure is a single task.
- Independent reproduction: unknown.
- Applicability: long-running and exploratory agent work.
- Limitations and unknowns: his advice to treat about 200,000 tokens as a
  warning point is personal practice, not a measured threshold.
- Relations: none.

## Hypotheses

Clearing context while keeping the workspace helps long-running agents. Curating
the cited Memento, Fork-and-Flush and forgetting papers would test whether the
evidence holds beyond single tasks.
