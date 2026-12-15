+++
id = "breunig-2026-state-of-context-engineering"
title = "The State of Context Engineering: The Job is Knowing When to Be Deterministic & When to Be Probabilistic"
source = "Breunig, D. The State of Context Engineering: The Job is Knowing When to Be Deterministic & When to Be Probabilistic. dbreunig.com, 2026-10-24 (slides and edited transcript of the AGNTCon talk Context Fails & Fixes). https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html"
kind = "talk transcript"
date = "2026-10-24"
topics = ["context", "orchestration", "state-concurrency-and-recovery"]
related = ["tan-2026-scaling-discovery-requires-forgetting", "cai-2026-fork-and-flush"]
+++

# The State of Context Engineering

## Scope and currency

- Source date: 2026-10-24.
- Last checked: 2026-12-15, transcript page and slide alt text. Slides were
  not viewed as images.
  The talk's Hacker News discussion (item 50235780) was read on 2026-12-13
  and is opinion; it is not recorded here.
- Version, model, harness, task and environment: practitioner synthesis
  across harnesses; cited figures come from the sources he names.
- Stale triggers: the cited preprints' final versions; new harness-trained models.
- Topics: [Context](../TOPICS.md#context),
  [Orchestration](../TOPICS.md#orchestration),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Breunig proposes four context failure modes

- Author's claim, source and locator: **poisoning** ("when something gets into
  the context that shouldn't be there"), **distraction** (the context grows so
  long that the model focuses on it over its base knowledge), **confusion**
  (extraneous facts influence the model in ways not well understood) and
  **clash** (tools, skills and other information conflict) (slide "More
  Context, More Problems").
- Evidence and conditions: a practitioner's taxonomy, illustrated with cited
  reports such as the Gemini 2.5 technical report's Pokémon agent. It
  interprets failures; it does not measure them.
- Source quality and rationale: limited; an expert synthesis, not a study.
- Independent reproduction: not applicable.
- Applicability: long-running agents generally.
- Limitations and unknowns: the categories overlap and are not measured.
- Relations: none. As an illustration only, "distraction" describes the kind
  of degradation that
  [Context Rot](hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks)
  measures; the talk does not show that distraction explains that result.

### Breunig recommends moving context assembly from model calls into deterministic code

- Author's claim, source and locator: "We're moving more and more of the work
  of assembling context from probabilistic model calls to deterministic code";
  six tactics recur: augmentation, tool loadout, quarantine, pruning,
  offloading and summarization (slide "Tactics for Context Engineering").
- Evidence and conditions: argument plus a demonstration adding four tactics
  to a small agent loop, and an anecdote of an enterprise team whose agents
  degraded with 600 skills loaded at startup.
- Source quality and rationale: limited; argued and illustrated, not evaluated.
- Independent reproduction: not applicable.
- Applicability: harness design.
- Limitations and unknowns: no comparison of the tactics' costs or effects.
- Relations: none.

### Breunig hypothesizes context inertia in long-running agents

- Author's claim, source and locator: models "hyper-focus on a hypothesis,
  subtask, or goal in their context, and keep pursuing it after they should
  stop." The examples differ in retained state: Anthropic's Memento harness
  keeps a workspace and note across cleared contexts. His "every hour and a
  half" is the serving experiment's per-iteration timeout (1.5 hours, 6 hours
  total), not a measured iteration time
  ([Anthropic, appendix A](https://www.anthropic.com/research/self-replicating-ai)).
  Fork-and-Flush retains the workspace (Cai et al.,
  [arXiv 2610.07447](https://arxiv.org/abs/2610.07447))
  and Scaling Discovery Requires Forgetting (Tan et al.,
  [arXiv 2610.20563](https://arxiv.org/abs/2610.20563)) retains only the
  best candidate and score (context inertia section).
- Evidence and conditions: the talk cites the papers rather than presenting
  data. Both are now curated:
  [Tan et al.](tan-2026-scaling-discovery-requires-forgetting.md#edits-and-reasoning-shrank-as-a-single-agents-history-grew-and-were-larger-after-forgetting)
  measure shrinking edits in a single agent and larger edits after forgetting,
  and
  [Cai et al.](cai-2026-fork-and-flush.md#after-a-flush-the-winning-branch-jumped-to-a-different-idea-basin-on-one-task)
  measure one run leaving an idea basin after a flush. The AHC014 slide alt
  text calls 1,144,695 a "best mean score"; Tan et al.'s figure 1 gives it as
  the best replicate (rounded to 1,145 × 10³ in table 1), not the replicate
  mean (1,103 × 10³).
- Source quality and rationale: limited; a practitioner's summary. The
  evidence lies in the cited papers.
- Independent reproduction: unknown.
- Applicability: long-running and exploratory agent work.
- Limitations and unknowns: his advice to treat about 200,000 tokens as a
  warning point is personal practice, not a measured threshold. The slide alt
  text credits Fork-and-Flush for a result the transcript attributes to Tan
  et al.; Fork-and-Flush measures idea basins and does not claim that edits
  shrink.
- Relations: none.

## Hypotheses

Breunig's hypothesis: clearing context while retaining useful state helps
long-running agents. Combined strategies in the two cited papers do not
isolate resets. Cai's flush-only comparison improved the average but lost on
five of 11 tasks; Tan's same-state AHC014 comparison also discarded search
state and matched proposals rather than spend. The hypothesis would be
weakened if repeated comparisons at an equal budget, across several tasks,
showed no improvement from clearing context while keeping the workspace.
Human-accepted engineering work remains untested.
