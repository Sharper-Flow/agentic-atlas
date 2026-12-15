# Decision governance batch 1: following, checking, approving and retiring standing rules

- Origin: supplied. Sources cited in the TurboGoost project's research notes
  on decision governance (2026-12-11), sources the Intent batch deferred to
  decision governance ([intent batch](2026-12-intent-batch.md)), and
  sources Advance's governance notes summarize secondhand. Not a search.
- Retrieval: each curated paper was read on 2026-12-15 from its public arXiv
  HTML page and abstract record by direct fetch. Titles of deferred papers
  were taken from their public arXiv abstract pages the same day. Only public
  URLs were sent. The operator approved web search and direct page fetch as
  the backends for these batches.
- Search: none.
- Selection: primary sources on what happens to a rule after it is written:
  whether agents follow it, how it is delivered and checked, who approves it,
  and how it goes stale or is retired. Sources on whether context files help
  at all are already recorded
  ([Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md),
  [Zhang et al.](../library/zhang-2026-agent-rules.md)).

## Dispositions

- [Mehtiyev et al., When Instruction Files Go Stale, arXiv 2611.09802](https://arxiv.org/abs/2611.09802):
  curated as [mehtiyev-2026-stale-instruction-files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md).
  Corrects Advance's [promotion and staleness note](../library/advance/governance/promotion-and-staleness.md#stale-instruction-use-did-not-necessarily-change-task-success):
  130 of 133 encounters reached the current target, 98 of them after a
  search; repair suggestions were coded for the 133 encounters, and no file
  was edited in any of the 732 runs.
- [Aliabadi, Lessons Outlive Their Failures, arXiv 2610.32578](https://arxiv.org/abs/2610.32578):
  curated as [aliabadi-2026-lessons-outlive-failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md).
  Introduces one case of add-only rule growth, LLM-audit recall on known
  drift and replay of past failures with and without their fixes; qualifies
  Charcoal's enforcement gap (below).
- [Zhou et al., TellOnce, arXiv 2606.13174](https://arxiv.org/abs/2606.13174):
  curated as [zhou-2026-tellonce](../library/decision-governance/zhou-2026-tellonce.md).
  Introduces a comparison of the same learned rules as text and with
  run-time checks, in simulated-user benchmarks; qualifies Charcoal's
  enforcement gap (below).
- [Vahdat and Vaezipoor, Decision Context, arXiv 2611.08644](https://arxiv.org/abs/2611.08644):
  curated as [vahdat-2026-decision-context](../library/decision-governance/vahdat-2026-decision-context.md).
  Extends TellOnce's diagnostic to a second team and non-coding benchmark:
  compiled rules injected at their trigger were followed far more than
  retrieved text, with fewer tokens.
- [Zhang et al., MemoSync, arXiv 2611.24165](https://arxiv.org/abs/2611.24165):
  curated as [zhang-2026-memosync](../library/decision-governance/zhang-2026-memosync.md).
  Introduces a controlled study of developers reviewing and scoping what a
  coding agent remembers.
- [Voria et al., Do They Do as They Are Told?, arXiv 2611.13709](https://arxiv.org/abs/2611.13709):
  curated as [voria-2026-context-file-adherence](../library/decision-governance/voria-2026-context-file-adherence.md).
  Confirms the two figures Advance's [constraint delivery note](../library/advance/governance/constraint-delivery.md#test-a-checker-not-only-a-traceability-link)
  took from a partial read, and adds that the scripts were the authors'
  measuring instruments.
- Deferred to state, concurrency and recovery (invalidating dependent memory;
  covered secondhand in Advance's promotion and staleness note):
  [Wang et al., PACMI: Provenance-Aware Cascading Memory Invalidation for Long-Term LLM Agents, arXiv 2610.05732](https://arxiv.org/abs/2610.05732).
- Deferred to a later batch on when agents should escalate to a person:
  [Ren et al., Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners, arXiv 2307.01928](https://arxiv.org/abs/2307.01928);
  [Angelopoulos et al., Conformal Risk Control, arXiv 2208.02814](https://arxiv.org/abs/2208.02814).
- Deferred to a later batch on architecture decisions (reported secondhand
  in [Charcoal's constraints chapter](../library/charcoal/12-constraints-by-role.md#planners-need-measurable-scenarios-and-ownership-boundaries)):
  [Su et al., Evaluating Large Language Models for Detecting Architectural Decision Violations, arXiv 2602.07609](https://arxiv.org/abs/2602.07609).

## Knowledge changes

- New synthesis:
  [Once a correction becomes a standing rule, how is it kept followed, current and retired?](../syntheses/rule-lifecycle.md)
- New question:
  [Once a correction becomes a standing rule, how is it kept followed, current and retired?](../questions/questions.md#once-a-correction-becomes-a-standing-rule-how-is-it-kept-followed-current-and-retired)
- [Context files question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost):
  evidence adds stale-line cost and real-commit adherence.
- Charcoal: TellOnce's ablation and Aliabadi's replay **qualify** the
  [agent rules chapter's](../library/charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly)
  note that enforcement and wording have not been compared directly.
- Lesson: [task recovery does not correct stale instructions](../lessons/recovery-does-not-correct-instructions.md)
  now links the primary record and carries the corrected recovery figures.
- Reading guides: each record is listed in the guide of every topic it
  carries, under existing question headings: durable guidance, authority and
  checking in [decision governance](../topics/decision-governance.md); what
  reaches an agent and how context is loaded in [context](../topics/context.md);
  [verification](../topics/verification.md#interpret-checks-and-their-limits);
  constraints over sessions in [intent](../topics/intent.md#do-constraints-survive-compaction-and-handoff);
  rule tokens in [cost and models](../topics/cost-and-models.md#context-tools-and-task-setup);
  and memory oversight in [human supervision](../topics/human-supervision.md#what-does-human-judgment-add-or-lose).
- Glossary: no change needed.
- Remaining gaps: no coding study compares the same rule as text, triggered
  injection and check at matched cost; no retirement method is tested; no
  study covers semantic staleness or team repositories over model upgrades.
