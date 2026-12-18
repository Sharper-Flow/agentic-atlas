+++
id = "concord-instruction-effectiveness"
title = "Concord: instruction effectiveness review"
source = "https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md"
kind = "research report"
date = "2026-11-10"
topics = ["context", "information-organization", "verification"]
related = ["gloaguen-2026-evaluating-agents-md", "zhang-2026-agent-rules", "charcoal-agent-rules", "su-2026-skill-retrieval-augmentation"]
+++

# Concord: instruction effectiveness review

## Scope and currency

The report states no date; Concord committed it on 2026-11-10 ([commit](https://github.com/Sharper-Flow/concord/commit/2835d126de49a0091c5caef9d3178a97eb35b57e)), the date its external evidence was checked. Last checked: 2026-12-15. The [report](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md#L1-L17) says no rewrite was adopted and its candidate benefits are hypotheses. Publication is not acceptance or evidence of effect. Recheck after changed models, serialized prompt or independently evaluated variants. Topics: [Context](../../TOPICS.md#context), [Information organization](../../TOPICS.md#information-organization), [Verification](../../TOPICS.md#verification).

## Evidence

### Instruction volume and position have task-specific evidence

The [primary IFScale record](../jaroslawicz-2025-ifscale.md#keyword-inclusion-declined-at-high-instruction-counts-in-report-generation)
describes the same study, not an independent replication.

[Concord's review](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md#L93-L128) cites instruction-count and placement experiments without claiming they measure Concord. In [IFScale](https://arxiv.org/html/2507.11538v1#S4), 20 models generated business reports subject to 10–500 keyword inclusion constraints; the authors report position effects and a best 68.9% keyword accuracy at 500. Five seeds and retries under stated conditions do not establish a safe count for complex agent rules. The report's review **qualifies** [Zhang's no-decline result up to 50 rules](../zhang-2026-agent-rules.md#no-decline-appeared-across-tested-rule-counts): tasks, models and measurements differ, so the results do not contradict one another. It also relates to [context-file success and cost](../gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison). Independent reproduction of the proposed Concord changes is unknown.

### Skill discovery and application are separate uncertainties

[Concord](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md#L138-L146) reports a retrieval comparison and [cautions](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md#L84-L87) against assuming progressive disclosure always wins. [Su et al.'s abstract](https://aclanthology.org/2026.findings-emnlp.1955/) reports sensitivity to distractors and failures applying relevant skills; the full comparison was not checked here. This **extends** [the Su record](../su-2026-skill-retrieval-augmentation.md#agents-can-miss-useful-skills-or-fail-to-apply-them-correctly) with Concord's proposed catalog experiment, not an independent replication. The report counts source bytes and catalog code points separately, not actual serialized prompt tokens ([measurements](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md#L28-L67)).

### Proposed edits require outcome and safety evaluation

[Concord](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/instruction-effectiveness.md#L148-L173) designs paired experiments with pinned prompts and models, not a completed experiment. Its 24-case smoke design cannot validate every rule or skill. The separate [instruction pilot experience](../../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation) reports a later confounded candidate and a rubric omission, not proof that consolidation is safe or harmful. Source quality is adequate for documenting the proposal, not for establishing its effect; independent replication is unknown. This **qualifies** [Charcoal's instruction budget discussion](../charcoal/09-agent-rules.md#instruction-counts-do-not-define-a-safe-budget) with an explicit design for local evidence.
