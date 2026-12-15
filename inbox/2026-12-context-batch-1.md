# Context batch 1

- Origin: supplied. A first selection of public sources on context quality
  and length, drawn from earlier research notes, curated as a pilot for the
  [Context](../TOPICS.md#context) topic. Not a search; no query to report.
- Selection: sources that earlier notes had read in full and that bear on what
  makes context correct, with counterevidence included deliberately. The
  remaining sources from those notes are not yet assessed.

## Dispositions

- [CAFE(S), ACM Queue 24(5), DOI 10.1145/3847288](https://queue.acm.org/doi/10.1145/3847288):
  curated as [houck-2026-cafes-context-quality](../library/houck-2026-cafes-context-quality.md).
  Introduces a five-property definition of context quality; not a measure.
- [Lost in the Middle, TACL 12](https://aclanthology.org/2024.tacl-1.9/):
  curated as [liu-2024-lost-in-the-middle](../library/liu-2024-lost-in-the-middle.md).
  Introduces the position effect for the models tested.
- [Context Rot, Chroma](https://www.trychroma.com/research/context-rot):
  curated as [hong-2025-context-rot](../library/hong-2025-context-rot.md).
  Supports length-related degradation across 18 newer models, and qualifies
  the position effect: no notable variation on one needle task.
- [Engineering at Meta, precomputed context files](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/):
  curated as [ganeriwal-2026-meta-precomputed-context-files](../library/ganeriwal-2026-meta-precomputed-context-files.md).
  Introduces a practitioner cost report for opt-in context files.
- [Evaluating AGENTS.md, arXiv 2602.11988](https://arxiv.org/abs/2602.11988):
  curated as [gloaguen-2026-evaluating-agents-md](../library/gloaguen-2026-evaluating-agents-md.md).
  Challenges the value of context files where documentation is already
  present, and qualifies it with a positive result when documentation is removed.
- [Breunig, The State of Context Engineering](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html):
  curated as [breunig-2026-state-of-context-engineering](../library/breunig-2026-state-of-context-engineering.md).
  Introduces failure modes and context inertia; its cited papers are deferred.
- [Hacker News discussion of the Breunig talk, item 50235780](https://news.ycombinator.com/item?id=50235780):
  deferred; opinion, to revisit only if a comment cites checkable evidence.
- [Camassa and Shiller, "Do as I Say, Not as I Do", arXiv 2605.20382](https://arxiv.org/abs/2605.20382):
  deferred; cited by Breunig on contradictory examples in history, to curate
  in a batch on context resets.
  Update: curated in [Context batch 2](2026-12-context-batch-2.md) as
  [camassa-2026-instruction-induction-conflict](../library/camassa-2026-instruction-induction-conflict.md).
- [Cai et al., "Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents", arXiv 2610.07447](https://arxiv.org/abs/2610.07447):
  deferred; cited by Breunig on context inertia, same later batch.
  Update: curated in [Context batch 2](2026-12-context-batch-2.md) as
  [cai-2026-fork-and-flush](../library/cai-2026-fork-and-flush.md).
- [Tan et al., "Scaling Discovery Requires Forgetting", arXiv 2610.20563](https://arxiv.org/abs/2610.20563):
  deferred; cited by Breunig on context inertia, same later batch.
  Update: curated in [Context batch 2](2026-12-context-batch-2.md) as
  [tan-2026-scaling-discovery-requires-forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md).
- Anthropic's Memento harness, as described in Breunig's talk (context inertia
  section): deferred; no public primary source located yet.
  Update: [Context batch 2](2026-12-context-batch-2.md) links Anthropic's
  [October 2026 report](https://www.anthropic.com/research/self-replicating-ai)
  as the primary source; it stays deferred as a record.

## Knowledge changes

- New synthesis:
  [Do repository context files help coding agents?](../syntheses/do-repository-context-files-help-coding-agents.md)
- New question:
  [When do repository context files improve accepted results per unit cost?](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)
- Glossary: no change needed; the existing [Context](../concepts/glossary.md#context)
  term already says correctness, not size.
- Remaining gaps: the CAFE(S) full text could not be re-fetched on
  2026-12-15; the Lost in the Middle full text was not re-read.
