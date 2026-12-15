# Which agent rules help?

## Best-supported answer

Individual rules can matter in a screened benchmark, but the evidence does not
identify a universally helpful wording, rule polarity or file length. A rule
available to an agent is not necessarily followed.

## Scope and currency

- Last checked: 2026-12-15, against the linked Atlas records.
- Scope: screened Python benchmark tasks, whole context files, synthetic
  clarification and hardcoded chat. These are different evaluation targets.
- Revisit for other models, tasks, loading policies, longer agent trajectories
  and independently accepted results.
- Topics: [Context](../TOPICS.md#context), [Intent](../TOPICS.md#intent),
  [Verification](../TOPICS.md#verification).

## Rule ablations and whole files

Zhang et al. [experiment 4a](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate)
removed each of 18 rules from a curated set on 35 screened SWE-bench Verified
tasks, with Claude Code and Opus 4.6. Removing “do not refactor unrelated code”
lowered observed test passes by 20 percentage points, nominal p = 0.016, but
not after strict correction for 18 tests. The other individual comparisons
were not significant; a polarity analysis depends on its chosen threshold.
In [experiment 1](../library/zhang-2026-agent-rules.md#curated-and-random-rules-tied-in-a-screened-comparison),
curated and random rules both passed 63.8% versus 50.0% without rules on 58
screened tasks; no difference was significant. These experiments share a
study, not two independent confirmations.

Whole-file comparisons ask a different question. The
[repository-context synthesis](do-repository-context-files-help-coding-agents.md#agreement-and-conflict)
reports that Gloaguen et al. found no significant main-experiment success gain
over no file while inference cost per instance rose. Generated files improved
average success in a subset when other documentation was removed. Meta
reported fewer tool calls and tokens on six tasks but no success counts. The
different contents, loading conditions and outcomes do not directly test
Zhang's individual rules or establish a contradiction.

## Availability is not compliance

Vijayvargiya et al. [table 2](../library/vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others)
reports that stronger clarification prompting reduced misses for some models
and increased them for Deepseek-v2; for Llama 3.1 70B it reduced misses while
unnecessary interactions rose. This is synthetic clarification detection, not
an AGENTS.md rule ablation; percentage denominators are not specified in the
Atlas record.

Camassa and Shiller [section 3.1](../library/camassa-2026-instruction-induction-conflict.md#every-model-tested-shifted-toward-the-contrary-pattern-in-at-least-some-conditions-at-different-points)
report that every tested model shifted away from an explicit instruction in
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
[worked proposal](../patterns/designing-agents-md.md) compares a rule with
alternatives and asks for observed actions, not file presence alone.

## Open question

[Which repository rules improve accepted work?](../questions/questions.md#which-repository-agent-rules-improve-accepted-work)
