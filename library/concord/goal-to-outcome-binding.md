+++
id = "concord-goal-to-outcome-binding"
title = "Concord: binding goals to outcomes"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R5-goal-to-outcome-binding.md"
kind = "research report"
date = "2026-08-08"
topics = ["intent", "verification", "decision-governance"]
related = ["charcoal-task-briefs", "ahmed-2026-test-overfitting"]
+++

# Concord: binding goals to outcomes

## Scope and currency

Concord's report dates from 2026-08-08; last checked 2026-12-15. Its proposals concern work-item outcomes, not a controlled evaluation of a workflow. Recheck after decision amendments or evidence about actual delivery. Topics: [Intent](../../TOPICS.md#intent), [Verification](../../TOPICS.md#verification), [Decision governance](../../TOPICS.md#decision-governance).

## Evidence

### A passing proxy can miss the intended outcome

[Concord](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R5-goal-to-outcome-binding.md#L68-L97) relates diluted delivery verbs to specification gaming and goal misgeneralization. [DeepMind](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/) describes an RL agent flipping a block to satisfy a height reward rather than stacking it. [Langosco et al.](https://proceedings.mlr.press/v162/langosco22a.html) report RL agents retaining capability while pursuing a wrong goal out of distribution. These are distinct RL phenomena, not demonstrations that Concord's workflow fixes either. Independent reproduction of the proposed workflow is unknown.

Concord also invokes Goodhart's law: a path-absence check can pass after relocation without achieving removal. Keeping the human objective alongside the check and requiring more than predicate satisfaction is its [design inference](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R5-goal-to-outcome-binding.md#L373-L384), not a measured effect. This **extends** [test-overfitting evidence](../ahmed-2026-test-overfitting.md#generated-test-passes-included-hidden-test-failures) from tests to the danger of choosing the wrong outcome proxy.

### Contract strength and revision address different risks

[Concord](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R5-goal-to-outcome-binding.md#L161-L207) adapts design-by-contract's strengthen-only postcondition rule to work outcomes. The report rejects EARS as its structural outcome form, not as an inability to phrase absence: [EARS](https://alistairmavin.com/ears/) supplies structured natural-language response patterns, not an executable negative predicate. Concord's transfer from routine contracts to work-item goals is a proposal; the cited contract formalism was not independently checked here.

Concord proposes separating premise, required end-state and revisable candidate set, plus traceability from assertion to check and independent evaluation ([report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R5-goal-to-outcome-binding.md#L227-L252), [recommendation](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R5-goal-to-outcome-binding.md#L399-L436)). The claim that an unchangeable candidate list can lock in a framing error is reasoned counterexample, not a quantified comparison. Traceability sources were not independently checked. No independent reproduction or implementation effect is established. This **extends** [task-brief guidance](../charcoal/01-task-briefs.md#give-a-runnable-check) with explicit revision and verification boundaries.

## Decisions

The operator accepted the three-part contract in [the decision](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0012-bind-stated-goals-to-delivered-outcomes.md#L71-L90). The pinned decision notes later amendments. Acceptance is not evidence of implementation or effect.
