# Which agent rules help?

## Best-supported answer

One rule stood out on a screened benchmark, but the result did not remain
statistically significant after correction for multiple comparisons
([Zhang et al., experiment 4a](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate)),
so the evidence does not establish that prohibitions generally outperform
positive instructions. Always-loaded files did not significantly
improve benchmark test pass rates in the main comparison
([Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)).
An instruction available to a model is not necessarily followed
([Camassa and Shiller](../library/camassa-2026-instruction-induction-conflict.md#every-model-tested-shifted-toward-the-contrary-pattern-in-at-least-some-conditions-at-different-points)).

## Scope and currency

- Last checked: 2026-12-17, against the linked Atlas records.
- Outcome measure: independently accepted work per unit cost under agent rules.
  No linked study measures that outcome; test passes, tool calls and tokens
  are proxies.
- Scope: screened Python benchmark tasks, whole context files, synthetic
  clarification and hardcoded chat, instruction count and a secondary summary
  of file length. These are different evaluation targets.
- Revisit for other models, tasks, loading policies, longer agent trajectories
  and independently accepted results.
- Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent),
  [Verification](../TOPICS.md#verification).

## Rule ablations and whole files

In [experiment 4a](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate),
Zhang et al. removed each of 18 rules in turn on 35 screened SWE-bench Verified
tasks, with Claude Code and Claude Opus 4.6. Removing “do not refactor unrelated code”
lowered the observed pass rate by 20 percentage points. The nominal p-value
was 0.016, not significant after strict correction for 18 tests. The other
individual comparisons were not significant. The comparison of prohibitions
and positive instructions depends on the authors' chosen threshold.
In [experiment 1](../library/zhang-2026-agent-rules.md#curated-and-random-rules-tied-in-a-screened-comparison),
curated and random rules both passed 63.8% versus 50.0% without rules on 58
screened tasks; no difference was significant. The experiments answer
different questions within one study.

In [IFScale](../library/jaroslawicz-2025-ifscale.md#keyword-inclusion-declined-at-high-instruction-counts-in-report-generation),
models wrote business reports under up to 500 keyword-inclusion instructions.
At 500, gemini-2.5-pro-preview included 68.9% of terms and llama-4-scout
6.7%, averaged over five seeds; these are not perfect-report rates.
Advance's [transfer screen](../library/advance/governance/transfer-screen.md#instruction-count-effects-do-not-establish-a-universal-file-size-effect)
also summarizes a coding study of one easy rule that found no detectable
effect of rule-file length, position or a conflicting instruction. The
differing tasks and measures do not establish a universal rule-count or
file-size threshold. Advance's IFScale account describes the same study, not
an independent replication; the coding study remains a secondary account.

Whole-file comparisons ask a different question. The
[repository-context synthesis](do-repository-context-files-help-coding-agents.md#agreement-and-conflict)
reports that Gloaguen et al. found no significant main-experiment
[benchmark test-pass gain](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)
over no file while
[inference cost per instance rose](../library/gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance),
with Claude Code, Codex and Qwen Code agents. Generated files
[improved average benchmark test-pass rate](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed)
in a subset when other documentation was removed. Meta
[reported fewer tool calls and tokens](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)
on six tasks with an unnamed model but no success counts. The
different contents, loading conditions and outcomes do not directly test
Zhang's individual rules or establish a contradiction.

## Availability is not compliance

Vijayvargiya et al. [report in table 2](../library/vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others)
that stronger clarification prompting reduced misses for Claude Sonnet 4
and Claude Haiku 3.5 and increased them for Deepseek-v2. For Llama 3.1 70B
it reduced misses while unnecessary interactions rose. The study tests
whether models notice deliberately underspecified requests, not what happens
when a rule is removed from AGENTS.md. The Atlas record does not give the
denominators for these percentages.

Camassa and Shiller [report in section 3.1](../library/camassa-2026-instruction-induction-conflict.md#every-model-tested-shifted-toward-the-contrary-pattern-in-at-least-some-conditions-at-different-points)
that every tested model shifted away from an explicit instruction in
some hardcoded-chat conditions as contrary examples accumulated. The
[setup](../library/camassa-2026-instruction-induction-conflict.md#evaluation-setup)
uses 35 seeded question sets per cell and excludes ambiguous judge-scored
outputs; it has no tools or agent harness. This qualifies the assumption that
presence ensures compliance, not a measured failure rate for repository agents.

## Interpretation and limits

The studies use different runs, measures and settings; the Charcoal account
linked from Zhang's record describes the same study, not independent
reproduction. Independent reproduction is unknown. Test passes are not human
acceptance, and human effort and total cost are unknown. Treat rule choice as a
local, testable proposal rather than a universal prescription. A
[worked proposal](../patterns/designing-agents-md.md) separates always-loaded
rules from task routing and tests loading, discovery and actions, not file
presence alone.

## Open question

[Which repository rules improve accepted work?](../questions/questions.md#which-repository-agent-rules-improve-accepted-work)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-17: added the transfer screen's bounded instruction-count comparison.
