# Information organization batch 1

- Origin: supplied. Primary sources cited in earlier public research notes on
  naming, grouping and findability, published in the
  [Advance v2 research collection](https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/naming-hierarchy-and-code-maps).
  Not a search; no query to report.
- Selection: the primary studies that measure a controlled change to names,
  code structure, documentation or access structure, chosen because they bear
  most directly on whether organization changes agent cost or correctness.
  Each was read in full from the arXiv HTML on 2026-12-15 with Claude's page
  fetch and direct download of public URLs; only public URLs were sent.
- Search: one Claude web search on 2026-12-15, to locate a citation for a
  deferred paper. Exact query: `Azzopardi Vinay "Retrievability: an
  evaluation measure for higher order information access tasks" CIKM 2008
  doi`. No limits or exclusions.
- Overlap check: no primary record on main curates these papers. The merged
  secondary record
  [advance-retrieval-naming](../library/advance/retrieval/naming.md)
  summarizes the research note that cites Le et al. and Pan et al.; the new
  records are the primary sources, list it as related, and qualify two of
  its readings (see Knowledge changes).

## Dispositions

- [Le et al., "When Names Disappear", arXiv 2510.03178](https://arxiv.org/abs/2510.03178):
  curated as [le-2025-when-names-disappear](../library/le-2025-when-names-disappear.md).
  Introduces single-call evidence that descriptive names carry class intent.
  Qualifies the earlier notes, which cited it for "misleading names are worse
  than no names": in its execution table, wrong-behaviour names were not
  consistently worse than placeholders.
- [Shen et al., Face/Off, arXiv 2609.26388](https://arxiv.org/abs/2609.26388):
  curated as [shen-2026-face-off-lexical-superstition](../library/shen-2026-face-off-lexical-superstition.md).
  Introduces the ordering natural, placeholder, donor names on four snippet
  tasks. The earlier notes' "92.8% to 52.4%" figure is GPT-3.5-turbo's
  accuracy in the two-description selection task (section 5.1, table 9:
  92.84% to 52.39%), not the binary matching task in table 2.
- [Trivedi and Schmitt, code cleanliness, arXiv 2605.20049](https://arxiv.org/abs/2605.20049):
  curated as [trivedi-2026-code-cleanliness-coding-agents](../library/trivedi-2026-code-cleanliness-coding-agents.md).
  Introduces an agent-level paired test: no pass-rate change, fewer pooled
  tokens, mixed per task.
- [Cochran, progressive disclosure, arXiv 2607.04576](https://arxiv.org/abs/2607.04576):
  curated as [cochran-2026-progressive-disclosure-wiki](../library/cochran-2026-progressive-disclosure-wiki.md).
  Introduces a preregistered access-structure ablation. Qualifies the earlier
  notes: the cost cut held, but quality was not shown to hold under preloading
  and the human-judge reliability gate failed.
- [Pan et al., RepoRepair, arXiv 2603.01048](https://arxiv.org/abs/2603.01048):
  curated as [pan-2026-reporepair](../library/pan-2026-reporepair.md).
  Introduces evidence that per-unit documentation improved localization and
  repair in a fixed pipeline at higher token cost. Qualifies the earlier
  notes' "a short summary per file": the documentation is full per-function
  and per-file description, and on Multimodal the ablation also removed
  function-level localization.
- [Lulla et al., root AGENTS.md efficiency, arXiv 2601.20404](https://arxiv.org/abs/2601.20404):
  deferred; a context-file study better curated with the
  [context files question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost).
- [Progressive disclosure, routing depth, arXiv 2607.17598](https://arxiv.org/abs/2607.17598):
  deferred; the earlier notes attribute the flat-versus-deep routing claim to
  it, not to 2607.04576. Not read for this batch.
- [ContextBench, arXiv 2602.05892](https://arxiv.org/abs/2602.05892):
  deferred; a retrieval-precision benchmark, to curate with retrieval
  measures.
- [Agent Retrieval Bench, arXiv 2607.24882](https://arxiv.org/abs/2607.24882):
  deferred; same reason.
- [Embeddings versus grep, arXiv 2611.20455](https://arxiv.org/abs/2611.20455):
  deferred; same reason.
- [LocAgent, ACL 2025, arXiv 2503.09089](https://arxiv.org/abs/2503.09089):
  deferred; a localization method whose hop-distance result needs a full read.
- [Mintlify llms.txt agent benchmark](https://mintlify.com/blog/llms-txt-agent-benchmark):
  deferred; vendor benchmark of index files, lower priority than the
  controlled studies.
- [Azzopardi and Vinay, retrievability, CIKM 2008](https://dblp.org/rec/conf/cikm/AzzopardiV08.html)
  and [tree-testing metrics, Nielsen Norman Group](https://www.nngroup.com/articles/interpreting-tree-test-results/):
  deferred; measurement methods, not agent evidence.
- Practitioner posts recommending feature folders and co-located tests:
  rejected; opinion with no measurements, and no specific post was cited.

## Knowledge changes

- New synthesis:
  [Does organizing code and records change agent cost or correctness?](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md)
- New question:
  [When does reorganizing code or records lower cost per accepted result without losing correctness?](../questions/questions.md#when-does-reorganizing-code-or-records-lower-cost-per-accepted-result-without-losing-correctness)
- Existing context-files synthesis: no change needed. RepoRepair's per-unit
  documentation is compared with Gloaguen et al.'s overview result in the new
  synthesis, not as a revision of the old one.
- New relations to the Advance naming review: Le et al. qualifies its
  "misleading names are worse than no names" reading, and Pan et al.
  qualifies its "short summary per file" reading.
- Self-review on 2026-12-15 found that RepoRepair does report its
  documentation cost ($0.12 of $0.44 per issue on Lite, $0.20 of $0.56 on
  Multimodal); the record, synthesis and question were corrected.
- Glossary: no change needed.
- Remaining gaps: no study compares grouping by feature with grouping by
  layer for agents, or measures retrieval over an agent's own output store.
