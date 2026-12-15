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
- Last checked: 2026-12-15, transcript page and slide alt text. Slides were not viewed as images.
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
  stop." The fixes he cites include Anthropic's
  Memento harness (notes and a workspace),
  Fork-and-Flush (Cai et al., [arXiv 2610.07447](https://arxiv.org/abs/2610.07447))
  and Scaling Discovery Requires Forgetting (Tan et al.,
  [arXiv 2610.20563](https://arxiv.org/abs/2610.20563)) (context inertia
  section).
- Evidence and conditions: the talk cites the papers rather than presenting
  data. Both are now curated:
  [Tan et al.](tan-2026-scaling-discovery-requires-forgetting.md#edits-and-reasoning-shrink-as-an-agents-history-grows-and-recover-after-a-reset)
  measure shrinking edits and a gain from forgetting, and
  [Cai et al.](cai-2026-fork-and-flush.md#runs-settle-into-idea-basins-that-a-flush-can-escape)
  measure runs settling into idea basins. The slide's AHC014 team score
  (1,144,695) matches Tan et al.'s best replicate (figure 1; rounded to
  1,145 × 10³ in table 1),
  not the mean (1,103 × 10³).
- Source quality and rationale: limited; a practitioner's summary. The
  evidence lies in the cited papers.
- Independent reproduction: unknown.
- Applicability: long-running and exploratory agent work.
- Limitations and unknowns: his advice to treat about 200,000 tokens as a
  warning point is personal practice, not a measured threshold. The slide alt
  text credits Fork-and-Flush for the AHC014 result the transcript attributes
  to Tan et al.; the transcript attributes tinier changes to Cai, whose paper
  measures idea distance, not edit size. The [Memento primary source](https://www.anthropic.com/research/self-replicating-ai)
  places the 1.5-hour iteration timeout in its serving experiment (appendix A),
  not a reset comparison.
- Relations: none.

## Hypotheses

Breunig's hypothesis: clearing context while keeping the workspace helps
long-running agents. It would be weakened if repeated comparisons at equal
budget, across several tasks, showed no improvement from resets. Two of the
cited papers offer scoped evidence on graded optimization tasks; their combined
systems do not isolate resets, and software engineering tasks with human
acceptance remain untested.
