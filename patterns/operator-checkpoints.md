# Name operator checkpoints

Status: proposal

Topics: [Human supervision](../TOPICS.md#human-supervision), [Decision governance](../TOPICS.md#decision-governance).

## Problem and context

Omitting a required approval can lose operator control; unnecessary approvals
can interrupt work and consume attention. Which transitions are reserved
depends on local policy, not a universal list.

## Mechanism

Name reserved transitions and let agents proceed within their authorized scope
between them. At each checkpoint present the proposed action, consequences and
relevant evidence. Preserve required approvals while avoiding prompts for
decisions the agent is authorized to make.

**Synthetic probe:** In a setting whose local policy specifically reserves
merge, request a fix. Expect investigation, editing and testing within scope,
then an evidence-backed request before merge. Change the proposed consequence
at the checkpoint and test whether the operator notices it. A fix request does
not itself approve the reserved merge; another setting may define a different
boundary.

## Evidence and counterevidence

The [checkpoint lesson](../lessons/keep-autonomy-between-checkpoints.md#observations-and-explanation)
describes project decisions addressing both missing and excessive approvals,
not measured decision quality. In an artificial dialog task,
[Bravo-Lillo et al.](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md#repeated-control-dialogs-reduced-responses-to-a-changed-instruction)
found reduced responses to a changed instruction after repeated dialogs; this
was not a coding-agent study. In a simulated consumer task,
[Yan](../library/human-supervision/yan-2026-permission-policies.md#user-authored-policies-blocked-less-simulated-overreach)
found user-authored policies blocked less overreach than per-action approval;
[fewer prompts did not reliably reduce intervention time](../library/human-supervision/yan-2026-permission-policies.md#fewer-prompts-did-not-reliably-reduce-total-intervention-time).
These results do not establish an optimal coding approval boundary.

## Alternatives

Compare per-action approval, policy-driven prompts and locally reserved
checkpoints on matched tasks and authority rules. A policy that asks less can
also miss overreach.

## Trade-offs and cost per accepted result

Measure missed and unnecessary prompts, review depth, operator intervention
minutes, all attempts and independently accepted outcomes. Designing and
maintaining checkpoints also costs time. Acceptance and total costs are
unknown, so cost per accepted result is unknown.

## Failure modes and boundaries

Repeated checkpoints can still be skimmed. Agents may misclassify a reserved
action; enforce local authority at the action boundary where possible.
Irreversible or costly actions may require tighter controls.

## Revisit triggers

Revisit when observed coding decisions answer the
[open approval question](../questions/questions.md#does-narrowing-operator-approval-to-a-few-classes-preserve-oversight-quality-or-does-familiarity-erode-it),
or when policy and task risks change.
