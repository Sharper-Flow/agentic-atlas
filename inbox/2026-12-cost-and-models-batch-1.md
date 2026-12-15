# Cost and models batch 1

- Origin: supplied. Primary sources cited in earlier public research notes
  in the Advance v2 research collection:
  [brief 12, budgets and stopping](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/12-budgets-and-stopping.md),
  [cheaper models and the riskiest slot](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/orchestration-and-model-slots/03-cheaper-models-riskiest-slot-and-experiment.md)
  and [gap-filling evidence E10](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-filling/01-external-evidence-2026-12-13.md#L55-L61).
  Not a search; no query to report.
- Selection: the studies that measure what a coding or search agent run
  costs and test a lever against that cost (context reduction, cheaper
  model first, budget signals), chosen because they bear most directly on
  cost per accepted result. Each was read in full on 2026-12-15 from the
  arXiv HTML, including appendices, by direct download of public arXiv URLs;
  only public URLs were sent.
- Overlap check: no record on main or on the open topic branches curates
  these papers. The secondary records
  [advance-briefs-budgets-and-stopping](../library/advance/briefs/budgets-and-stopping.md)
  and [advance-execution-model-slots](../library/advance/execution/model-slots.md)
  summarize two of the citing notes; the new records are primary sources
  and list them as related.

## Dispositions

- [Weinberger and Hozez, Token Reduction Is Not Cost Reduction, arXiv 2607.12161](https://arxiv.org/abs/2607.12161):
  curated as [weinberger-2026-token-reduction-not-cost-reduction](../library/weinberger-2026-token-reduction-not-cost-reduction.md).
  Introduces billed, paired evidence that token reduction did not track
  cost; confirms the notes' figures and adds the Codex sign reversal and the
  edit-anchor failures.
- [Fan et al., SWE-Effi, arXiv 2509.09853](https://arxiv.org/abs/2509.09853):
  curated as [fan-2025-swe-effi](../library/fan-2025-swe-effi.md).
  Qualifies the notes' "failures cost more than successes": two
  configurations in its own table go the other way, and the largest gap
  comes from the one configuration run to a $1 cap.
- [Zhou et al., timeout cascades, arXiv 2611.24324](https://arxiv.org/abs/2611.24324):
  curated as [zhou-2026-timeout-cascades](../library/zhou-2026-timeout-cascades.md).
  Qualifies the notes' "about 16% lower cost": the unit is GPU-hours charged
  per task, the cascade is simulated from single runs, and escalation
  appears to use the grading tests.
- [Son et al., SWE-Router, arXiv 2607.00053](https://arxiv.org/abs/2607.00053):
  curated as [son-2026-swe-router](../library/son-2026-swe-router.md).
  Confirms the notes' reading, now from the full text including appendix B;
  adds that the held-out SWE-bench set is 100 issues and that no realized
  saving is reported.
- [Liu et al., Budget-Aware Tool Use (BATS), arXiv 2511.17006](https://arxiv.org/abs/2511.17006):
  curated as [liu-2025-budget-aware-tool-use](../library/liu-2025-budget-aware-tool-use.md).
  Resolves the notes' open checks: the limitations appendix is read, COLM
  2026 acceptance is confirmed from the arXiv comment, and table 2 matches.
  Adds the SWE-bench check in appendix C.3, which reports no repeats.
- [Decision-compliance proof of concept, arXiv 2605.08112](https://arxiv.org/abs/2605.08112):
  deferred; reports cost per merge-ready task on eight confounded tasks,
  better curated with intent or verification evidence.
- [Agent-as-a-Router, arXiv 2606.22902](https://arxiv.org/abs/2606.22902):
  deferred; multi-model routing with a verifier, next in line for a routing
  batch.
- [Fine-tuned small models versus zero-shot LLMs, arXiv 2406.08660](https://arxiv.org/abs/2406.08660),
  [small model first on low confidence, arXiv 2610.24260](https://arxiv.org/abs/2610.24260)
  and [CodeJudgeBench, arXiv 2507.10535](https://arxiv.org/abs/2507.10535):
  deferred; classification and judging tasks rather than agent runs.
- [Cost-aware early exit, arXiv 2606.30852](https://arxiv.org/abs/2606.30852),
  [Tran and Kiela, arXiv 2604.02460](https://arxiv.org/abs/2604.02460),
  [SAIGE, arXiv 2609.19759](https://arxiv.org/abs/2609.19759) and
  [ZEBRA, arXiv 2605.20485](https://arxiv.org/abs/2605.20485):
  deferred; already summarized at secondary level in
  [advance-briefs-budgets-and-stopping](../library/advance/briefs/budgets-and-stopping.md),
  and mostly math, reasoning or small benchmarks.
- [MeterRouter, arXiv 2611.34327](https://arxiv.org/abs/2611.34327),
  [Agent Contracts, arXiv 2601.08815](https://arxiv.org/abs/2601.08815) and
  [budget-aware value tree search, arXiv 2603.12634](https://arxiv.org/abs/2603.12634):
  deferred; budget mechanisms to curate with orchestration, not cost
  measurement.
- [Claude Agent SDK agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop),
  [Anthropic task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets),
  [LiteLLM budgets](https://docs.litellm.ai/docs/proxy/users),
  [OpenAI Agents SDK run loop](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py)
  and [Codewhale issue 7434](https://github.com/codewhale-hq/Codewhale/issues/7434):
  deferred; cap and limit behaviour of specific products, to curate as
  documentation and source readings, ideally with a run.
- Practitioner posts on loop-limit defaults, load-aware stopping and
  graceful exhaustion, cited in brief 12: rejected; illustrative numbers or
  opinion with no measurement.

## Knowledge changes

- New synthesis:
  [What drives the cost of an agent run, and which levers lower it?](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md)
- New question:
  [When does trying a cheaper model first, or showing the agent its budget, lower cost per accepted change?](../questions/questions.md#when-does-trying-a-cheaper-model-first-or-showing-the-agent-its-budget-lower-cost-per-accepted-change)
- Existing question
  [When does delegation or reduced peak context reduce cost per accepted change?](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change):
  Weinberger and Hozez added as evidence that smaller context did not mean
  lower billed cost.
- Existing lesson
  [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md):
  Weinberger and Hozez added as independent billed evidence; it qualifies
  the lesson's exception for per-token pricing.
- New relation: Zhou et al. supports Son et al. on weak and strong models
  solving different tasks, both from single runs.
- Glossary: no change needed.
- Remaining gaps: no source reports billed cost per accepted change with
  review; no live cascade or router with repeated runs.
