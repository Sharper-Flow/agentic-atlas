+++
id = "advance-briefs-seeded-constraint-evaluation"
title = "Advance proposed evaluation of constraint delivery and compliance"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md"
kind = "research overview"
date = "2026-12-11"
topics = ["verification", "context", "cost-and-models"]
related = []
+++

# Advance proposed evaluation of constraint delivery and compliance

## Scope and currency

This 2026-12-11 Advance report for the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md) specifies a seeded evaluation of whether coding agents receive and obey the mandatory rules in scope for an edit. The report labels the specification a hypothesis and says none of it has been run. This record checked the pinned report on 2026-12-14. The report takes benchmark designs second-hand from earlier Advance research rather than fetching them again. New benchmark methods, model versions or a completed evaluation could change its assessment. Topics: [verification](../../../TOPICS.md#verification), [context](../../../TOPICS.md#context), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### A rule being delivered and a rule being obeyed are different measurements

The report proposes a gold list of in-scope rules for each edit, labeled by two human reviewers before any model runs. It would measure rule-present recall and precision separately from the obeyed rate when a rule is present, and separately count superseded rules that are delivered or obeyed. Controls include oracle delivery, a no-rules baseline, equal-length irrelevant rules and held-out tasks. The report states that no study measures both delivery and obedience for coding agents. These are a research design, not observed results. Mechanically checkable rules are only a subset of real rules, and the report cites a study in which model-written checkers were only about 71% faithful, so each checker needs its own validation. Independent review of the design and a functional evaluation artifact are unknown. [Report, gap](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L14); [measures](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L36-L44); [gold labels](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L48); [controls](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L55-L60); [validity and unrun status](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L77-L89).

### Cost per accepted result must include failed attempts

The proposed evaluation counts an attempt as accepted only when an independent acceptance check passes with no mandatory-rule violation and no tampering with hidden tests or protected files. Its headline measure divides accepted outcomes by total cost: selection, injection, failed attempts, rework and escalation. This is a proposed measure for the combined agent-and-harness system, not an observed saving. The report proposes paired comparisons, mixed-effects models clustered by task, rule and session, interval estimates and predefined stop rules. Its sample sizes come from the author's own unclustered calculation: about 80 observations per arm to detect 0.60 versus 0.80, and about 200 for 0.80 versus 0.90; clustering raises both. The cost list does not name human effort separately, which Atlas's [evidence guide](../../../docs/evidence.md#evaluations) requires; with no accepted result, only total cost can be reported. [Report, acceptance and cost](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L43); [statistical proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L62-L75).
