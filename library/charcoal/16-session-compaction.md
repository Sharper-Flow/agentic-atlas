+++
id = "charcoal-session-compaction"
title = "Session compaction: preserve decisions that cannot be recovered"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md"
kind = "research synthesis"
date = ""
topics = ["context", "state-concurrency-and-recovery", "security-and-trust"]
related = ["charcoal-constraints-by-role", "salle-2026-compaction", "chen-2026-governance-decay", "liu-2024-lost-in-the-middle"]
+++

# Session compaction: preserve decisions that cannot be recovered

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas also checked the main text of the Salle and Chen preprints in their linked records; other underlying studies and runs were not checked for this chapter. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Context](../../TOPICS.md#context), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery), [Security and trust](../../TOPICS.md#security-and-trust).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Summaries lost process constraints more often than feature requirements

Salle et al. compared 269 user constraints in 44 Claude Code sessions from SWE-chat with the next summary. A model judge found 19% missing overall (24.5% with a second judge), including 35.9% of process instructions, 36.8% of scope exclusions and 6.2% of feature requirements. The separate OpenCode experiments named four models across a few PaperBench, ProgramBench and PostTrainBench tasks; Gemini rarely compacted. On ProgramBench, about a third of rule categories were absent in the first summary, with increasing loss in later summaries. The authors argue that fixed goals and persistent files make these benchmarks unusually recoverable. [Salle's primary record](../salle-2026-compaction.md#swe-chat-summaries-omit-process-and-scope-constraints-more-often) distinguishes summary omission from violation and describes the separate [benchmark experiment](../salle-2026-compaction.md#benchmark-summaries-lose-rules-even-when-task-scores-hold).

[Charcoal, line 9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L9); [Charcoal, line 82](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L82); [Charcoal register, line 86](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L86); [Salle et al.](https://arxiv.org/abs/2610.31778).

### Pinning restored compliance in synthetic scenarios

Chen’s ConstraintRot reports 1,323 synthetic episodes across seven models and nine tasks. Pooled violations rose from 0% with intact policy to 30% after aggressive compaction. In a separate judged-survival comparison, violations were 0% among 90 summaries judged to retain the rule versus 38% among 315 judged not to retain it; this association does not establish causal mediation. The headline pinning arm had no observed violations, not a guarantee or enforcement. [Chen's primary record](../chen-2026-governance-decay.md#aggressive-compaction-raises-violations-in-synthetic-policy-tasks) details the [survival comparison](../chen-2026-governance-decay.md#judged-rule-survival-is-associated-with-fewer-violations) and [pinning limits](../chen-2026-governance-decay.md#pinning-had-no-observed-violations-in-the-headline-arm). The chapter says the paper was checked against its text, but Charcoal’s source register marks this single-author preprint as read from its abstract only. Synthetic violations are not field estimates for the sessions Salle et al. studied.

[Charcoal, line 9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L9); [Charcoal, line 82](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L82); [Charcoal register, line 87](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L87); [Salle et al.](https://arxiv.org/abs/2610.31778); [Chen's ConstraintRot benchmark](https://arxiv.org/abs/2606.22528).

extends: [A summary can lose the force of a constraint](12-constraints-by-role.md#a-summary-can-lose-the-force-of-a-constraint) — Charcoal line 9; ConstraintRot measures actions after policy loss in a separate synthetic setting.

### A resumable note needs the next safe action

Charcoal proposes keeping the exact decision, authority, scope, exclusions, fallback and next owner alongside the goal, acceptance criteria, progress and blockers. Preserve exact identifiers, failed approaches worth avoiding and a pointer to the live work. Verify state again before acting. Link retrievable documentation instead of copying it. No study tests this template.

[Charcoal, lines 9–42](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L9-L42).

### What reloads depends on the host

Charcoal reports Claude Code reloads root instructions and unscoped rules, with narrower rules returning on matching file access; it also re-reads up to five recently read or edited files. Charcoal calls that product-specific and no substitute for re-checking state. OpenAI’s Responses API uses an opaque encrypted item. OpenHands can retain initial and recent events while condensing the middle. LangGraph’s memory distinction is reviewer-reported. This vendor guidance changes with versions. Vendor documentation describes mechanisms, not reliable human handoffs. Charcoal recommends a readable progress note as well.

[Charcoal, line 15](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L15); [Charcoal, lines 44–59](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L44-L59); [Charcoal, line 82](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L82).

### A summary does not enforce a safety rule

Charcoal lists relying on a summary to enforce a safety rule as a failure mode. It cites Claude Code documentation that `CLAUDE.md` is guidance rather than enforced configuration, and recommends hooks for anything that must be blocked. Claude Code’s PreCompact hook runs before compaction, can block it, and supplies instructions for the summary. Charcoal adds that a hook should be confirmed able to write state safely before relying on it; not every vendor hook can. This is vendor guidance and Charcoal’s judgment; no cited study compares hook-based and summary-based retention.

[Charcoal, lines 55–59](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L55-L59); [Charcoal, line 78](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L78); [Claude Code PreCompact hook](https://code.claude.com/docs/en/hooks#precompact).

### Task-aware compression helped outside coding

Charcoal reports that ACON, which refines a compressor’s guidelines from analysis of agent failures, cut peak tokens by 26–54% while improving task success over other compression baselines on AppWorld, OfficeBench and multi-objective QA. With ACON’s optimized compression, smaller agents such as Qwen3-14B improved by 32% on AppWorld, 20% on OfficeBench and 46% on multi-objective QA. Charcoal checked the paper. These are not coding tasks; the result supports concise, task-aware context, not a compaction guarantee for coding. Charcoal’s short fixed-field format for smaller models remains a proposal.

[Charcoal, line 11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L11); [Charcoal, lines 65–67](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L65-L67); [Charcoal, line 82](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L82); [ACON](https://arxiv.org/abs/2510.00615).

### Pointers only help when their targets return

Charcoal warns against burying constraints under logs, confusing guesses with facts or relying on unavailable instructions. [Liu et al.](../liu-2024-lost-in-the-middle.md#performance-falls-when-relevant-information-sits-in-the-middle-of-a-long-input) found models often performed worse when relevant information was in the middle of long inputs, in multi-document question answering and key-value retrieval; Charcoal infers that a shorter summary buries less, though the study did not examine compaction. Charcoal’s source register marks Liu et al. as read from the abstract only. Charcoal recommends keeping the decisive excerpt or identifier when a reliable reload is uncertain. The authors did not verify current Cursor, Cline or Amp behavior or the local Codex CLI compaction prompt. Client version changes warrant checking what actually survives.

[Charcoal, lines 61–82](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md#L61-L82); [Charcoal register, line 85](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L85); [Liu et al.](https://arxiv.org/abs/2307.03172).
