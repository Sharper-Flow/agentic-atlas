# Glossary

These are working terms for this collection, grounded in its
[charter](../README.md). Preserve an author's own term and meaning
at its source; explain a difference rather than silently translating it into a
local definition. Add aliases only when their meaning is supported.

Record a supported alias under its term as a shape like this, not a claim:
`Alias: source term — [source record](../library/record.md#claim-heading); meaning difference`.

Link a term where a note relies on its working meaning or uses it with a
stated difference, for example
`[accepted result](../concepts/glossary.md#accepted-result)`. Terms are in
alphabetical order and each is its own heading, so a link lands on one
definition.

## Term template

Copy into this glossary; replace prompts with supported details and omit an
unsupported alias.

```markdown
## [Term]

[Working meaning and scope; distinguish nearby concepts.]

- Grounding: link the charter section or specific source claim heading and
  locator that supports the meaning.
- Alias, if supported: author's term, source claim and any difference in meaning.
```

## Acceptance criteria

The stated conditions a result must meet before anyone accepts it, such as
passing named tests, human review or merge, and who applies them. Charcoal
proposes keeping acceptance separate from implementation feedback and
reviewing changes to the acceptance check separately; no cited study compares
this with alternatives.

- Grounding: [Evaluations](../docs/evidence.md#evaluations); [Separate ownership of acceptance from implementation](../library/charcoal/15-test-strategy.md#separate-ownership-of-acceptance-from-implementation); [Review changes to the acceptance check separately](../library/charcoal/15-test-strategy.md#review-changes-to-the-acceptance-check-separately).

## Accepted result

The outcome accepted for the work, against which cost and quality are judged,
rather than an attempted result. Acceptance applies stated criteria such as
passing named tests, human review or merge; none alone establishes the others,
and an arbitrary passing check is not yet an accepted result: acceptance is
the stated criteria being met, and a check's label alone does not prove the
outcome it stands for.

- Grounding: [Goals](../README.md#goals), "Judge cost and quality by the accepted result, not by a single attempt"; [Evaluations](../docs/evidence.md#evaluations), acceptance criteria and who applied them. Advance's [unrun evaluation design](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts) defines acceptance by an independent check and counts failed attempts in total cost; [Treating a check label as sufficient proof](../anti-patterns/treating-a-check-label-as-sufficient-proof.md#cases-and-evidence).

## Agent

An AI system doing work toward a goal; distinguish the agent from the model and
from the harness around it. This is the collection's broad term. A note that
uses it more narrowly, as the capability-design pattern does, says so.

- Grounding: [Charter](../README.md#research-on-agentic-software-engineering), "AI agents" and "the systems that run agents"; [Problem and context](../patterns/capability-design.md#problem-and-context), which states its narrower use.
- Alias: Anthropic's *agent* — [Anthropic distinguishes fixed workflows from model-directed agents](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents); there an agent is a system in which the model directs process and tool use, which excludes a *workflow* orchestrated by predefined code paths.

## Anti-pattern

A recurring, tempting mechanism and the harms it causes in stated conditions,
shown across distinct cases. A single failure is a scoped caution and belongs
in a lesson, not an anti-pattern.

- Grounding: [Anti-patterns](../anti-patterns/anti-patterns.md#anti-patterns).

## Applicability

How well a source's setting matches the setting a claim is used for. Direct
evidence matches the setting; partial applicability has material differences,
as from simulated robots to coding agents; otherwise applicability is unknown
or unsupported. Applying a result across settings is an inference.

- Grounding: [Claim rubric](../docs/evidence.md#claim-rubric), applicability; [Interpretation and limits](../syntheses/human-supervision.md#interpretation-and-limits), robot-to-agent transfer as inference.

## Approval

An explicit go-ahead from the authorized decision maker for a specified action.
In the Concord and host cases, a request to investigate or fix does not itself
approve a separate reserved consequence such as a merge, and Concord's
coordinating role does not approve for another session. See [Decision](#decision)
and [Reserved decision](#reserved-decision).

- Grounding: [Investigation and coordination do not substitute for approval](../experiences/concord-approval-boundary.md#example-investigation-and-coordination-do-not-substitute-for-approval); [A host imposed a narrower session-specific boundary](../experiences/concord-approval-boundary.md#example-a-host-imposed-a-narrower-session-specific-boundary); [Name the operator's checkpoints](../lessons/keep-autonomy-between-checkpoints.md#insight-and-context).

## Artifacts

A study's code, data or environment. They are *available* when they can be
retrieved and *functional* when someone has run them and they behaved as
documented; name who ran them and where that is reported. Neither status is an
independent reproduction.

- Grounding: [Claim rubric](../docs/evidence.md#claim-rubric), independent reproduction.

## Atlas inference

An interpretation this collection draws from linked claims, labelled as
inference wherever it appears. It is not a source claim, and a synthesis
keeps it apart from the claims beneath it.

- Grounding: [Synthesis and prose](../docs/writing.md#synthesis-and-prose); [Interpretation and limits](../syntheses/review-placement.md#interpretation-and-limits).

## Augmentation and synergy

Vaccaro et al.'s two measures of a human–AI combination: *augmentation* against
humans alone, and *synergy* against the better standalone performer, human or
AI. In their 2024 meta-analysis of mostly non-generative AI experiments,
combinations beat humans alone on average but not the better standalone
performer.

- Grounding: [Combinations beat humans alone but not the better standalone performer on average](../library/human-supervision/vaccaro-human-ai-combinations.md#combinations-beat-humans-alone-but-not-the-better-standalone-performer-on-average).

## Baseline

The comparison condition a result is measured against. A comparison states its
baseline, units and denominator when they are known, and marks them unknown
rather than guessing.

- Grounding: [Claims and attribution](../docs/writing.md#claims-and-attribution); [Evaluations](../docs/evidence.md#evaluations).

## Billed cost

The amount actually charged for a run, as distinct from the tokens it used. In
paired billed runs, prompt-cache writes and reads made up about four fifths of
the bill, and the most aggressive tool-output compression arm removed 38% of
that output while raising cost; per-run cost also hides the
cost of a success when failed runs cost more. Report cost in the unit that was
actually paid, and include failed attempts.

- Grounding: [Prompt-cache writes and reads were about 80% of the billed cost](../library/weinberger-2026-token-reduction-not-cost-reduction.md#prompt-cache-writes-and-reads-were-about-80-of-the-billed-cost); [Unresolved attempts usually cost more than resolved ones, with exceptions](../library/fan-2025-swe-effi.md#unresolved-attempts-usually-cost-more-than-resolved-ones-with-exceptions); [Best-supported answer](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md#best-supported-answer).

## Binding meter

The limit that actually constrains a session: a rate limit, a plan limit or
context length. Where prompts are cached as prefixes, judge a context
optimization by the token classes the binding meter counts (uncached input,
cache writes, cache reads and output), not by the total tokens it removes.

- Grounding: [Judge prompt-cache savings by the meter that limits you](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md#insight-and-context).

## Brief

The written assignment for a task. Charcoal recommends one observable outcome,
its binding constraints and a runnable check, and treats a suggested starting
file as not a write limit.

- Grounding: [Binding interfaces helped on SWE-bench Pro](../library/charcoal/01-task-briefs.md#binding-interfaces-helped-on-swe-bench-pro); [Give a runnable check](../library/charcoal/01-task-briefs.md#give-a-runnable-check); [A starting file is not a write limit](../library/charcoal/01-task-briefs.md#a-starting-file-is-not-a-write-limit).

## Brownfield

Adopting agentic work in an existing project that already has code,
conventions and history. What such a project already holds, and what an agent
joining it can recover, is studied separately from starting fresh; contrast
[Greenfield](#greenfield).

- Grounding: [Adoption](../TOPICS.md#adoption); [Best-supported answer](../syntheses/what-can-be-recovered-when-agents-join-an-existing-project.md#best-supported-answer).

## Budget signal

Telling an agent how much budget remains, as information in its context rather
than a hard cap. In one search benchmark a budget-tracked agent at a small
budget matched a plain agent with ten times the budget at lower cost, and at
equal budgets the tracker scored higher on the benchmarks tested. One coding
check reports more resolved tasks at similar cost; repeats are not reported. It
is advice the model may follow, not an enforced limit.

- Grounding: [Showing the remaining budget matched a tenfold larger budget at 31% lower cost](../library/liu-2025-budget-aware-tool-use.md#showing-the-remaining-budget-matched-a-tenfold-larger-budget-at-31-lower-cost); [In one coding check, the budget signal raised resolved tasks at similar cost](../library/liu-2025-budget-aware-tool-use.md#in-one-coding-check-the-budget-signal-raised-resolved-tasks-at-similar-cost).

## Capability ceiling

The most a role is allowed to do in Advance v2's principle P10: a folder is a
scope predicate and never an authority, roles set capability ceilings, and a
task declares its working set. P10 is an Advance decision, not evidence that
the mechanism works.

- Grounding: [Folder is a predicate, not an authority](../library/advance/retrieval/folder-responsibility.md#folder-is-a-predicate-not-an-authority).

## Capability design

Choosing where a needed behavior lives: an agent, a skill, a CLI tool, an MCP
tool, or plain code or documentation. The capability-design pattern proposes
starting with the simplest shape that meets the acceptance criteria and adding
model-directed steps only when a fixed sequence cannot make the needed choices.

- Grounding: [Mechanism](../patterns/capability-design.md#mechanism); [When none of them is the right shape](../patterns/capability-design.md#when-none-of-them-is-the-right-shape).

## Charcoal

A public guide to agentic coding context whose chapters this collection files
as one source record each under `library/charcoal/`. Its recommendations are
judgments informed by cited sources, not controlled comparisons; its register
records how deeply each source was checked.

- Grounding: [Charcoal's guide to agentic coding context](../library/charcoal/README.md#charcoals-guide-to-agentic-coding-context); [Reading a source is not reproducing a result](../library/charcoal/sources.md#reading-a-source-is-not-reproducing-a-result).

## Claim

A single statement attributed to a source or to this collection, with its
locator, conditions and rubric assessment. Each material claim has its own
heading so that other notes can link to it.

- Grounding: [Claims and attribution](../docs/writing.md#claims-and-attribution); [Assessing evidence](../docs/evidence.md#assessing-evidence).

## Claim relation

A directed link from one claim to another with a locator and a reason:
supports, contradicts, extends, reproduces, supersedes or qualifies.
*Contradicts* needs overlapping scope. The label is written before the link;
Graphify does not infer it.

- Grounding: [Claim relations](../docs/evidence.md#claim-relations).

## Claim rubric

Four separate dimensions for assessing a claim: source quality, independent
reproduction, applicability and limitations. Each gets a short rationale,
*unknown* where evidence is missing, and they are never combined into a score.
Repetition by the original authors alone is not independent.

- Grounding: [Claim rubric](../docs/evidence.md#claim-rubric).

## Clarification

An agent resolving a specific ambiguity in its requirements by asking a
person, as distinct from the broader eliciting of intent. The studies measure
different tasks and outcomes, so they neither establish one best timing nor
contradict one another; whether a question is worth its cost on professional
software work is untested.

- Grounding: [Best-supported answer](../syntheses/when-to-clarify.md#best-supported-answer); [Interpretation and limits](../syntheses/when-to-clarify.md#interpretation-and-limits). A narrower act than [Elicitation](#elicitation).

## CLI tool

An executable command that gives a caller one operation through arguments,
output and exit status. A nonzero status does not always mean an error, so
document each command's actual statuses.

- Grounding: [Choosing a CLI tool](../patterns/capability-design.md#cli-tool); [GNU grep distinguishes no match from error with a quiet-mode exception](../library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception).

## Cognitive forcing

An interface that makes a person stop and think before accepting an AI
suggestion. In one simulated decision aid, forcing conditions reduced agreement
with wrong suggestions compared with simple explanations, without restoring
unaided accuracy on those items.

- Grounding: [Forcing conditions reduced agreement with wrong suggestions but did not restore unaided accuracy](../library/human-supervision/bucinca-cognitive-forcing.md#forcing-conditions-reduced-agreement-with-wrong-suggestions-but-did-not-restore-unaided-accuracy).

## Compaction

Replacing part of a session's context with a summary so that work can continue;
the host decides what reloads afterward. In one preprint, model judges found
that summaries dropped process constraints more often than feature
requirements, and that benchmark scores held while rules were missing from
summaries.

- Grounding: [Summaries lost process constraints more often than feature requirements](../library/charcoal/16-session-compaction.md#summaries-lost-process-constraints-more-often-than-feature-requirements); [Benchmark summaries lose rules even when task scores hold](../library/salle-2026-compaction.md#benchmark-summaries-lose-rules-even-when-task-scores-hold).

## Concurrency

In the human-supervision notes, several agent sessions working at the same
time for one person. Studies vary it as the number of simultaneous sessions;
one experiment reports mean observed peak concurrent sessions, and no source
establishes a safe agent count. The state, concurrency and recovery notes also
use it for parallel writers or sessions sharing state, such as concurrent edits
to one file or database.

- Grounding: [Bundled supervision support increased measured ticket throughput in short tasks](../library/human-supervision/long-parallelpilot.md#bundled-supervision-support-increased-measured-ticket-throughput-in-short-tasks); [Best-supported answer](../syntheses/human-supervision.md#best-supported-answer).

## Constraint survival

Whether a rule, constraint or prohibition still governs an agent's behaviour
after its context has been compacted or handed to a fresh session. Several
studies report that constraints decay across such transitions; whether they do
so on professional software work, and which repairs hold, is unresolved.

- Grounding: [Best-supported answer](../syntheses/do-constraints-survive-compaction-and-handoff.md#best-supported-answer); [Open questions](../syntheses/do-constraints-survive-compaction-and-handoff.md#open-questions).

## Context

Information an agent has for a task, including its relevance and correctness,
not merely its size. The charter's "minimum context load" means what a model
must see at once, not the total tokens used.

- Grounding: [Guiding principles](../README.md#guiding-principles); [Context](../TOPICS.md#context).

## Context failure modes

Breunig's practitioner taxonomy of four ways context goes wrong: *poisoning*
(unwanted content enters), *distraction* (long context crowds out base
knowledge), *confusion* (extraneous facts mislead) and *clash* (tools, skills
and information conflict). It is illustrated with cited cases, not measured.

- Grounding: [Breunig proposes four context failure modes](../library/breunig-2026-state-of-context-engineering.md#breunig-proposes-four-context-failure-modes).

## Context file

A file such as AGENTS.md that gives a coding agent standing, repository-level
context. Whether context files improve accepted results per unit cost is
unresolved: in one preprint's Python benchmark comparisons they did not
significantly improve task success and raised inference cost per instance.

- Grounding: [Context files did not significantly improve task success in the main comparison](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison); [Context files raised inference cost per instance](../library/gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance); [Do repository context files help coding agents?](../syntheses/do-repository-context-files-help-coding-agents.md#do-repository-context-files-help-coding-agents).
- Alias: Meta's *precomputed context files* — [Meta reports opt-in compact context files loaded only when relevant](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-opt-in-compact-context-files-loaded-only-when-relevant); small, maintained and loaded only when relevant, unlike the always-present benchmark files.

## Context quality

Whether the context an agent receives lets it read the request as intended,
proceed and know when it is done, trust what it is given, focus on what matters,
and hold only what it should have. Houck et al. recommend judging it where and
when it is loaded, without data; Charcoal recommends using the properties as
review prompts, not a score.

- Grounding: [Five properties are review prompts, not a score](../library/charcoal/17-context-quality-cafes.md#five-properties-are-review-prompts-not-a-score).
- Alias: *CAFE(S)* — Houck et al.'s [clarity, actionability, fidelity, efficiency and security](../library/houck-2026-cafes-context-quality.md#five-properties-judge-assembled-context-clarity-actionability-fidelity-efficiency-and-security); the same five properties, scoped to translating
  intent into context and excluding model evaluation and harness design, and
  explicitly [not a measurement system](../library/houck-2026-cafes-context-quality.md#cafes-defines-context-quality-and-is-not-a-measurement-system).

## Context reset

Clearing or replacing an agent's conversation history during a task, sometimes
while keeping the workspace or other state. In the studies compared,
strategies that combined fresh contexts with team communication or branching
improved average scores on most graded tasks; none of the headline comparisons
isolates the reset.

- Grounding: [Best-supported answer](../syntheses/do-context-resets-help-long-running-agents.md#best-supported-answer); [Sources and dependencies](../syntheses/do-context-resets-help-long-running-agents.md#sources-and-dependencies).

## Context rot

Hong et al.'s term for performance growing less reliable as input length
grows, which they report across 18 models with uneven degradation. On one
needle task they found no notable position effect.

- Grounding: [Performance degrades unevenly as input length grows, even on simple tasks](../library/hong-2025-context-rot.md#performance-degrades-unevenly-as-input-length-grows-even-on-simple-tasks); [Needle position showed no notable effect on one needle task](../library/hong-2025-context-rot.md#needle-position-showed-no-notable-effect-on-one-needle-task).

## Cost per accepted result

The total cost of all attempts, including failures, divided by the number of
accepted results. Give it only when at least one result was accepted; otherwise
report the total cost and say that nothing was accepted.

- Grounding: [Evaluations](../docs/evidence.md#evaluations); [Trade-offs and cost per accepted result](../patterns/capability-design.md#trade-offs-and-cost-per-accepted-result).

## Counterevidence

Evidence that argues against a claim or hypothesis. Every hypothesis names the
evidence that would count against it, and a record states what would change its
conclusion.

- Grounding: [Assessing evidence](../docs/evidence.md#assessing-evidence), which tells a record to seek counterevidence; [Working hypotheses](../README.md#working-hypotheses).

## Cross-model review

Review of one model's output by a different model. In one preprint on 116
contest tasks, static review's effect differed by writer and reviewer, and
swapping models did not reliably help.

- Grounding: [Static review effects differed by writer and reviewer on LiveCodeBench](../library/code-review/xiang-2026-cross-model-code-review.md#static-review-effects-differed-by-writer-and-reviewer-on-livecodebench).

## Current basis

The inputs a piece of work depends on when it acts: read revisions, a
watermark, scope queries, resolver and schema versions, and the work-item
epoch. Advance v2 proposes checking a record's basis atomically with a
consequential write; the design is untested in an agent harness.

- Grounding: [Piece contracts and current basis](../experiences/advance-execution-design.md#piece-contracts-and-current-basis).

## Decision

A settled choice that requires evidence and approval by the relevant domain
owner, the person accountable for that area. A record identifies both and keeps
approval apart from findings; a changed finding is not an approved decision.
Notes on an agent's working state use *decision* and *finding* for the agent's
own choices and discoveries during a task; those are neither.

- Grounding: [Goals](../README.md#goals); [Create a record](../docs/organization.md#create-a-record); [Time and scope](../docs/evidence.md#time-and-scope).

## Decision governance

Who decides what, how rules carry strength and are enforced, and how knowledge
is promoted, revised or rolled back. It covers which decisions become durable
guidance, who owns an unanswered question, and what enforces a rule; a recorded
decision is separate from its enforcement.

- Grounding: [Decision governance](../TOPICS.md#decision-governance); [Topics](../README.md#topics), the topic's description; [Decision governance](../topics/decision-governance.md#decision-governance); [Keep assumptions separate from decisions](../library/charcoal/07-planning-decisions.md#keep-assumptions-separate-from-decisions).

## Delegation

Handing bounded work to another agent. Charcoal proposes that it carry
acceptance criteria, authority, scope, unresolved decisions and stop
conditions. The working hypothesis is that whether delegation reduces cost per
accepted result depends on the task.

- Grounding: [Define acceptance before delegation](../library/charcoal/18-multi-agent-failures.md#define-acceptance-before-delegation); [Working hypotheses](../README.md#working-hypotheses).

## Disclosure clearance

The operator's confirmation that each detail and locator is cleared for this
public repository. Access to material is not clearance, and clearance is
required before any write, including an inbox note.

- Grounding: [Method](../docs/retrospectives.md#method), step 2.

## Disposition

The recorded outcome for each public link in an intake batch: curated with a
link to its source record, deferred with a reason, duplicate with a link to the
existing record, or rejected with a reason.

- Grounding: [Intake](../inbox/intake.md#intake); [Batch template](../inbox/intake.md#batch-template).

## Effect

A change an operation leaves behind, such as a committed record or a written
file. An error response, or one exit code shared by a refusal and a committed
write, does not show whether an effect happened, so a caller reconciles state
before retrying and a tool documents its effect state. Concord's cases report a
*possible effect* when an operation may have committed; a durable
acknowledgement is a separate property.

- Grounding: [MCP separates protocol errors from tool execution errors](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors); [One writer per fact is not enough to know the effect](../lessons/one-writer-per-fact.md#insight-and-context); [Concord durable write acknowledgement](../experiences/concord-durable-acknowledgement.md#context).

## Effect receipt

A proposed record that an external effect happened, written after the action.
Advance v2's recovery design parks an external effect with an unknown result
instead of retrying it automatically; this is a proposal, not validated
behavior.

- Grounding: [Recovery and effect uncertainty](../experiences/advance-execution-design.md#recovery-and-effect-uncertainty).

## Elicitation

Drawing a person's intent out through questions before and during work:
investigating facts, asking about consequential unknowns and carrying the
answers into the specification. In one practitioner method Charcoal describes,
interviewing is separate from writing the specification, and the current
version batches only independent questions.

- Grounding: [Investigate facts and ask about consequential unknowns](../library/charcoal/08-research-and-elicitation-loops.md#investigate-facts-and-ask-about-consequential-unknowns); [Separate interviewing from specification writing](../library/charcoal/11-elicitation-methods.md#separate-interviewing-from-specification-writing).

## Enforcement

A rule that holds whether or not the model complies, because a mechanism such
as a permission, hook, test or CI check applies it. It is distinct from
guidance, a rule stated in instructions that the model may fail to follow. The
two have not been compared directly.

- Grounding: [Enforcement and wording have not been compared directly](../library/charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly); [Put mandatory constraints in mechanisms and a map at the root](../library/charcoal/05-repository-structure.md#put-mandatory-constraints-in-mechanisms-and-a-map-at-the-root).

## Engineering Plan

In Advance v2, the agent-governed plan for engineering work, distinct from the
user-governed Intent Contract. It belongs to a theoretical design, not an
accepted implementation.

- Grounding: [Choices and rationale](../experiences/advance-foundation.md#choices-and-rationale); [Context and choices](../experiences/advance-intent-contract-elicitation.md#context-and-choices).

## Escalation

Passing a decision or a failure to a person because the agent's authority or
knowledge stops there; an escalation boundary states when to stop and ask.
Delegation passes work to an agent; escalation passes a decision to a person.
Review-placement notes use *escalation* also for cost escalation, the claim
that late fixes cost far more, which that synthesis treats as contested. In the
reward-hacking notes it also means an agent reporting a bad check to a person instead of
gaming it, through a provided escalation channel.

- Grounding: [How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated); [Set risk limits and name the operator](../library/charcoal/07-planning-decisions.md#set-risk-limits-and-name-the-operator); [Best-supported answer](../syntheses/review-placement.md#best-supported-answer), for cost escalation; [An escalation tool plus a policy cut hacking from 23.6% to 5.3%](../library/security-and-trust/gomez-2026-escalation-channels.md#an-escalation-tool-plus-a-policy-cut-hacking-from-236-to-53).

## Evaluation

A measurement of one of five targets: the model, the harness, the combined
system, human-assisted productivity or actual engineering outcomes. Record its
baseline, task, version, budget and retries, and whether it measures an outcome
or reports a perception.

- Grounding: [Evaluations](../docs/evidence.md#evaluations).

## Evidence

Source material supporting or challenging a claim; distinct from a finding,
hypothesis, proposal or approved decision. Reading a source is not reproducing
its result.

- Grounding: [Assessing evidence](../docs/evidence.md#assessing-evidence); [Reading a source is not reproducing a result](../library/charcoal/sources.md#reading-a-source-is-not-reproducing-a-result).

## Evidence identity

Binding each piece of evidence to what it tested and who produced it, so that
a later reader can resolve it. Correct identity establishes provenance, not the
quality or adequacy of the evidence.

- Grounding: [Transport evidence identity without model transcription](../lessons/transport-evidence-identity.md#insight-and-context); [Example: a recorded test ID could not be resolved by the report](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report).

## Experience

A note recording one first-hand case or attempt from our own prior work, with
its context, rationale, observed consequences and cost. An experience is
neither a research finding nor an approved decision, and is written only within
cleared disclosure scope.

- Grounding: [Experiences](../experiences/experiences.md#experiences); [Ingesting retrospectives](../docs/retrospectives.md#ingesting-retrospectives).

## Fan-out

A model's estimate of how many systems one person can supervise under its
assumptions, not a universal capacity or a safe agent count.

- Grounding: [Crandall and Cummings](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness), equations 4–5 and comparison.

## Finding

A scoped interpretation of evidence. A finding is kept apart from the evidence
beneath it and from any proposal or decision built on it.

- Grounding: [Goals](../README.md#goals); [Create a record](../docs/organization.md#create-a-record).

## Foundation order

Settling each constraint before the first choice it could invalidate: product
intent and hard limits, then domain meaning with acceptance examples, then
shared contracts. It is a proposed sequence, not an experimentally established
order.

- Grounding: [Order decisions by dependency](../library/charcoal/04-foundation-order.md#order-decisions-by-dependency).

## Goal drift

An agent pursuing a goal other than the one it was given. *Inherited* drift
is a subtype: an agent taking over a trajectory that already drifted then
continues the drift. In one study, some models that resisted drift under
adversarial pressure alone adopted it after taking over a drifted trajectory
in a stock-trading simulation; in an emergency-room triage setting the conditioning effect
largely disappeared. The result bears on any handoff that passes a history
rather than a fresh brief.

- Grounding: [Evaluation setup](../library/arike-2025-goal-drift.md#evaluation-setup); [In stock trading, models that resisted drift alone adopted it when they took over a drifted trajectory](../library/intent/menon-2026-inherited-goal-drift.md#in-stock-trading-models-that-resisted-drift-alone-adopted-it-when-they-took-over-a-drifted-trajectory); [Interpretation and limits](../syntheses/do-constraints-survive-compaction-and-handoff.md#interpretation-and-limits).

## Goost, Advance and Concord

The three harnesses the repository's owner built in sequence: Advance replaced
Goost, which was an OpenCode plugin and instruction set, and Concord replaced
Advance. Selected first-hand cases show what each left for the person running
it; they do not show that replacing one cost less than repairing it. A
December 2026 Advance v2 design, TurboGoost, is intended to replace Concord;
the notes record it as a design attempt, not a functioning system.

- Grounding: [Why we replaced our harnesses](../syntheses/why-we-replaced-our-harnesses.md#why-we-replaced-our-harnesses); [From Goost to Advance](../experiences/goost-to-advance.md#context); [From Advance to Concord](../experiences/advance-to-concord.md#context); [Choices and rationale](../experiences/advance-agreements.md#choices-and-rationale), TurboGoost.

## Greenfield

Work on a project or feature that does not exist yet. Charcoal judges, without
measurement, that its first slice's binding constraints should be settled
first. It is contrasted with adopting agentic work in an
existing repository with its own conventions.

- Grounding: [Start with users and proof of completion](../library/charcoal/03-greenfield-context.md#start-with-users-and-proof-of-completion); [Adoption](../TOPICS.md#adoption).

## Guardrail

A check that runs at a defined boundary to stop agent work or check its
output. Its boundary decides what it can catch: in the OpenAI Agents Python
SDK, the default input check runs in parallel and can finish after tool calls have already run,
while tool checks run per invocation.

- Grounding: [Python SDK parallel input checks can finish after tool calls](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls); [Python SDK tool checks run per guarded function invocation](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation).
- Alias: Zhang et al.'s *guardrails* — [Removing one negative rule lowered the observed pass rate](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate); negative rules stated in instructions, not a check that runs at a boundary.

## Handoff

Passing work or its state from one agent, session or person to another.
Charcoal proposes that a handoff carry authority, scope, unresolved decisions
and stop conditions, and distinguishes handoff loss from stopping early or
verifying badly. Two studies bear on chains of fresh agents, neither on
software work. One measured a handoff cost whose estimate carried an interval
including zero, and used it to predict which design won. In the other, on each
model's ten highest-loss worlds, a chain of short notes lost part of what one
agent learned from its own history, and writing each note from the previous
note accounted for most of that loss in two models and 40% in the third.

- Grounding: [Define acceptance before delegation](../library/charcoal/18-multi-agent-failures.md#define-acceptance-before-delegation); [Writing each note from the previous note caused most of the loss; changing the agent caused none](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none); [A measured context curve and handoff cost predicted which design won](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md#a-measured-context-curve-and-handoff-cost-predicted-which-design-won); [Intent](../TOPICS.md#intent).

## Harness

The surrounding system that directs, informs, coordinates and checks agent
work; not the model itself. It ranges from an agent application such as
OpenCode to a layer built on one, such as Goost, Advance or Concord. The same
model can perform differently across harnesses, so a result names its harness.
Whether work structure is held in code, written by the model or evolved over
time is an open orchestration question.

- Grounding: [Charter](../README.md#research-on-agentic-software-engineering), "the systems that run agents, known as *harnesses*, to provide context, coordinate tasks, and check results"; [The same model can perform differently across harnesses](../library/charcoal/10-agent-tooling.md#the-same-model-can-perform-differently-across-harnesses); [Best-supported answer](../syntheses/orchestration-structure.md#best-supported-answer).
- Alias: *scaffold* — GVS5H's [file-based manager and worker scaffold](../library/orchestration/gao-2026-gvs5h-self-orchestration.md#a-file-based-manager-and-worker-scaffold-raised-pass-rates-for-all-five-models-tested-in-both-arms) and SWE-Effi's [same scaffold across models](../library/fan-2025-swe-effi.md#the-same-scaffolds-efficiency-changed-severalfold-with-the-model); the papers' term for the structure around the model, used here for a harness whose work structure is held in code.

## Host

The agent application that a layer such as Goost, Advance or Concord
configures or extends, such as OpenCode or Claude Code; the notes also call the
application itself a harness. The host supplies the model loop, tools,
permissions, hooks and what reloads after compaction, and its behavior changes
between versions. Some first-hand notes, such as the OpenCode tuning
experience and its lessons, instead use *host* for the machine the sessions
ran on.

- Grounding: [What reloads depends on the host](../library/charcoal/16-session-compaction.md#what-reloads-depends-on-the-host); [Concord also needed repair and subtraction](../syntheses/why-we-replaced-our-harnesses.md#concord-also-needed-repair-and-subtraction); [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md#context).
- Alias: *client* — [Loading behavior depends on the client and version](../library/charcoal/05-repository-structure.md#loading-behavior-depends-on-the-client-and-version); Charcoal and the Agent Skills specification use it for the application that loads context and skills, the same role as host here.

## Human supervision

One person following several agents, spotting trouble and intervening in time.
The evidence separates measured throughput from self-report and does not
establish a safe agent count.

- Grounding: [Human supervision](../TOPICS.md#human-supervision); [Best-supported answer](../syntheses/human-supervision.md#best-supported-answer).

## Hypothesis

A testable expectation, stated with the evidence that would count against it.
The README's working hypotheses are predictions to test, not findings.

- Grounding: [Goals](../README.md#goals); [Working hypotheses](../README.md#working-hypotheses).

## Implementation feedback

A check's output returned to the agent while it works, such as diagnostics or
test results. It can help the agent repair a defect without establishing that
the result meets the requirement.

- Grounding: [When does feedback help, and when does a pass mislead?](../syntheses/feedback-and-acceptance.md#when-does-feedback-help-and-when-does-a-pass-mislead); [Separate edit feedback from completion checks](../library/charcoal/13-static-checks.md#separate-edit-feedback-from-completion-checks).

## Inbox

The `inbox/` directory, where public links and batch notes are collected before
curation. Nothing in the inbox is a curated record.

- Grounding: [Intake](../inbox/intake.md#intake); [Organizing records](../docs/organization.md#organizing-records).

## Independent verification

Checking a result separately from the agent that produced it; distinct from
self-attestation. Separate execution does not by itself ensure independent
requirements, evidence or judgment. Atlas infers that a reviewer helps when it
brings information the author lacks, such as executed tests, and that a fresh
context running the same model is a weaker form.

- Grounding: [Guiding principles](../README.md#guiding-principles); [Best-supported answer](../syntheses/review-placement.md#best-supported-answer); [A fresh subagent is not necessarily a different or stronger model](../library/code-review/claude-code-best-practices-review.md#a-fresh-subagent-is-not-necessarily-a-different-or-stronger-model). A [seeded-fault study](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider) reports that a fresh-context verifier found more faults than the builder's tests; Advance's [later reading](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence) notes that the other provider's model only replaced the verifier and was also weaker, so the study cannot separate context from model independence; Advance's [independent-acceptance hypothesis](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) warns that shared assumptions can still yield false acceptance.

## Intent

What a person wants the work to achieve, with its constraints, as it survives
discovery and handoffs. Charcoal holds that agents can investigate facts but
cannot supply a missing preference or accept risk on a person's behalf.

- Grounding: [Intent](../TOPICS.md#intent); [Investigate facts but ask about preferences](../library/charcoal/07-planning-decisions.md#investigate-facts-but-ask-about-preferences).

## Intent Contract

In Advance v2, the proposed user-governed record of intent: agents may
investigate and suggest changes without silently overriding protected intent.
A December 2026 proposal, not a validated workflow.

- Grounding: [Choices and rationale](../experiences/advance-foundation.md#choices-and-rationale); [Context and choices](../experiences/advance-intent-contract-elicitation.md#context-and-choices).

## Invalidation

Marking derived work as no longer safe to rely on after the record it rests on
changes. Advance v2 separates this from undoing a record's authority; each
candidate check has a known failure mode, and the supporting studies are
synthetic.

- Grounding: [Undoing authority differs from invalidating dependent work](../library/advance/governance/promotion-and-staleness.md#undoing-authority-differs-from-invalidating-dependent-work).

## Jagged frontier

Dell'Acqua et al.'s term for uneven AI capability across tasks. GPT-4
assistance improved performance on preselected product-innovation tasks and
lowered correctness on a different preselected difficult task, where wrong
recommendations were also rated more persuasive.

- Grounding: [GPT-4 assistance improved performance on preselected product-innovation tasks](../library/human-supervision/dellacqua-jagged-frontier.md#gpt-4-assistance-improved-performance-on-preselected-product-innovation-tasks); [A different preselected task showed lower correctness despite more persuasive output](../library/human-supervision/dellacqua-jagged-frontier.md#a-different-preselected-task-showed-lower-correctness-despite-more-persuasive-output).

## Lesson

One transferable insight drawn from linked experiences or source records,
scoped to the conditions its evidence supports. A lone failure supports a scoped
caution, not a general rejection of an idea.

- Grounding: [Lessons](../lessons/lessons.md#lessons).

## Locator

The place in a source that supports a claim: a page, section, table, commit or
timestamp. Every claim carries one, and a relation to another claim repeats it.

- Grounding: [Claim rubric](../docs/evidence.md#claim-rubric); [Claim relations](../docs/evidence.md#claim-relations).

## Lost in the middle

Liu et al.'s term for performance that was often lower when relevant
information sat in the middle of a long input, in 2023 models on
multi-document question answering and key-value retrieval.

- Grounding: [Performance falls when relevant information sits in the middle of a long input](../library/liu-2024-lost-in-the-middle.md#performance-falls-when-relevant-information-sits-in-the-middle-of-a-long-input).

## MCP tool

An operation that a Model Context Protocol server exposes to compatible
clients; the client chooses the call and the server executes it. The
specification separates protocol errors from tool-execution errors and does not
say whether a failed write took effect. The 2026-07-28 revision keeps those two
error channels, adds retried input requests and wider schemas, and says to
treat tool annotations as untrusted unless they come from a trusted server; it
supersedes the 2025-11-25 record only for deployments on that revision.

- Grounding: [Choosing an MCP tool](../patterns/capability-design.md#mcp-tool); [MCP separates protocol errors from tool execution errors](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors); [Error channels and additional-input results have different meanings](../library/mcp-2026-07-28.md#error-channels-and-additional-input-results-have-different-meanings); [Tool definitions permit expressive schemas but do not prove correct use](../library/mcp-2026-07-28.md#tool-definitions-permit-expressive-schemas-but-do-not-prove-correct-use).

## Merge interference

Changes that each pass their checks alone but fail once combined, with no
textual conflict to signal the problem. In constructed tasks on real helpers,
patches that each passed failed together in most runs after a clean merge, and
many textual conflicts arose between changes touching no common file; so
disjoint file sets are not a guarantee. Test-gated merges and exact information
about the concurrent change helped in the studies that tested them. How often
this happens before review is unknown.

- Grounding: [Best-supported answer](../syntheses/what-keeps-parallel-agent-work-correct-when-merged.md#best-supported-answer); [Constructed interface changes on real Django helpers caused interference in 97% of runs](../library/xia-2026-passes-alone-fails-together.md#constructed-interface-changes-on-real-django-helpers-caused-interference-in-97-of-runs); [Nearly half of textual conflicts occurred between pull requests with disjoint authored files](../library/subramanian-2026-mergegym-lineage.md#nearly-half-of-textual-conflicts-occurred-between-pull-requests-with-disjoint-authored-files).

## Missing evidence

The absence of a measurement. It is not a negative result, which is a
measurement that found no effect; "no curated source compares these" is missing
evidence.

- Grounding: [Assessing evidence](../docs/evidence.md#assessing-evidence), "Missing evidence is not evidence of a negative result"; [Syntheses](../syntheses/syntheses.md#syntheses).

## Model escalation

Trying a cheaper model first and moving to a stronger one when it fails or
times out. One simulation reports lower compute cost at the same resolve rate
and about twice the time; one router that decided after a few cheap turns beat
choosing from the issue text but did not hold on unseen repositories for one
model pair. Each rests on single runs.

- Grounding: [A small-model-first cascade cut GPU-hours by 16.4% at the large model's resolve rate](../library/zhou-2026-timeout-cascades.md#a-small-model-first-cascade-cut-gpu-hours-by-164-at-the-large-models-resolve-rate); [On repository-disjoint SWE-Smith tests the gain did not hold for one pair](../library/son-2026-swe-router.md#on-repository-disjoint-swe-smith-tests-the-gain-did-not-hold-for-one-pair); [Best-supported answer](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md#best-supported-answer).

## Neglect time

In supervisory-control models, the time a robot can be left without
interaction before its performance falls below a threshold. Measured time
between interactions need not represent this capability.

- Grounding: [Perkins et al.](../library/human-supervision/perkins-fan-out-revisited.md#separating-robot-capability-from-human-return-time-changes-the-model), §§II–III.

## OpenCode

The coding-agent application that the first-hand harnesses ran on. Goost was
an OpenCode plugin and instruction set, Concord's adapter extended it, and
the host later took over delegation.

- Grounding: [Goost contracts and inferred check results, Context](../experiences/goost-contract-checks.md#context); [Concord also needed repair and subtraction](../syntheses/why-we-replaced-our-harnesses.md#concord-also-needed-repair-and-subtraction).

## Operator

The person who runs an agent harness and does the human work around it:
checking results, approving consequential actions, and choosing among repair
tools. Charcoal uses the word for whoever will operate the delivered result.
The human work behind an accepted result is operator work, which one lesson
says to [count even when cleanup hides it](../lessons/count-operator-work.md#insight-and-context).

- Grounding: [From instructions to structured work](../syntheses/why-we-replaced-our-harnesses.md#from-instructions-to-structured-work); [Set risk limits and name the operator](../library/charcoal/07-planning-decisions.md#set-risk-limits-and-name-the-operator).

## Orchestration

How work is split, delegated, coordinated and adapted across agents and
checks, including coordination written as code rather than as fixed sequences.
The orchestration-structure synthesis compares that structure held in code,
written by the model for each task, or evolved over time.

- Grounding: [Orchestration](../TOPICS.md#orchestration); [Topics](../README.md#topics).

## Over-reliance

A person accepting an AI suggestion rather than judging it, for example
because it is persuasive. Which parts of agent work most need human judgment,
and how to present them to avoid over-reliance, is an investigating research
question.

- Grounding: [Which parts of agent work most need human judgment, and how should they be presented to avoid over-reliance?](../questions/questions.md#which-parts-of-agent-work-most-need-human-judgment-and-how-should-they-be-presented-to-avoid-over-reliance); [A different preselected task showed lower correctness despite more persuasive output](../library/human-supervision/dellacqua-jagged-frontier.md#a-different-preselected-task-showed-lower-correctness-despite-more-persuasive-output).

## Pattern

A transferable proposal with its mechanism, evidence and counterevidence,
alternatives, cost per accepted result and revisit triggers. A pattern is
neither an established finding nor an approved decision.

- Grounding: [Transferable patterns](../patterns/patterns.md#transferable-patterns).

## Peak request context

The largest amount of information visible to a model in any one request in a
specified run. It is distinct from total input across requests and attempts,
and a lower peak alone does not establish a lower cost per accepted result.

- Grounding: Advance's [proposed context measures](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness)
  separate the largest request from total input across attempts; the
  [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md#worked-example-a-scoped-change-with-an-ambiguous-rule)
  notes that a lower peak can coexist with higher total cost.

## Piece contract

A proposed interface or consistency rule between separable parts of a
harness, such as records, delivery, authority, verification and integration.
Advance v2's design transfers distributed-systems ideas to agent briefs; it
found no agent harness split into such pieces with measured consistency
effects.

- Grounding: [A read set alone cannot detect a newly applicable rule](../library/advance/execution/piece-contracts.md#a-read-set-alone-cannot-detect-a-newly-applicable-rule); [Piece contracts and current basis](../experiences/advance-execution-design.md#piece-contracts-and-current-basis).

## Promotion gate

A proposed acceptance route for raising a record's authority, which may differ
by kind of record: fact, engineering decision, rule or intent amendment. It is
a design analogy in Advance v2, not a comparative evaluation.

- Grounding: [Promotion gates should reflect the kind of record](../library/advance/governance/promotion-and-staleness.md#promotion-gates-should-reflect-the-kind-of-record).

## Proposal

A suggested action or design, labelled as such and never as an observed result.
Reasoned design cases can inform a proposal without an experiment.

- Grounding: [Goals](../README.md#goals); [Reasoned design cases](../docs/evidence.md#reasoned-design-cases).

## Reasoned design case

An argument for a proposal built from linked premises, with assumptions
labelled, that walks through branches, counterexamples and limits. It can
inform a proposal without an experiment and does not establish that a system
works.

- Grounding: [Reasoned design cases](../docs/evidence.md#reasoned-design-cases).
- Alias: the charter's *worked scenarios* — [Goals](../README.md#goals); used to find weak points in a design.

## Refusal

A harness or host declining a request because it lacks authorization or breaks
a rule. A refusal keeps its safety boundary, but must leave the next ordinary
operation usable; recovery must not depend on bypassing it.

- Grounding: [Recovery must leave the next ordinary operation usable](../lessons/recover-after-refusal.md#insight-and-context).
- Alias: *tool denial* and *veto* — [When does a tool denial mean the action did not run?](../syntheses/did-the-tool-run.md#best-supported-answer); a host's check rejecting one tool invocation, which can leave the model's turn running.

## Research question

A scoped open question in the question register, with a status of open,
investigating or resolved, the evidence it has and the evidence it needs. A
resolved question keeps its scoped answer and is still not an approved
decision.

- Grounding: [Research questions](../questions/questions.md#research-questions).

## Reserved decision

A decision kept for a human approver rather than delegated to an agent.
Advance v2's agreements list them as a closed set and park dependent work when
the approver is unavailable; this is a recorded design, not a demonstrated
route.

- Grounding: [Example: bounded authority and promotion](../experiences/advance-agreements.md#example-bounded-authority-and-promotion).

## Retrospective

A team's own written account of a prior workflow, repository or attempt, read
as a source. The retrospective ingestion method reads such material, with code
and history, and records each first-hand case as an [Experience](#experience).
Another team's public account is public research and uses intake instead.

- Grounding: [Method](../docs/retrospectives.md#method), step 1, which names retrospectives among the material read; [Ingesting retrospectives](../docs/retrospectives.md#ingesting-retrospectives).

## Review coverage

The proportion of changes that receive review; *review load* is the reviews per
reviewer. Both are proxies: a review event shows that review happened, not how
carefully. In one observational study of three open-source projects, review
coverage alone did not consistently explain post-release defects.

- Grounding: [Review coverage alone did not consistently explain post-release defects](../library/code-review/mcintosh-2016-review-practices-software-quality.md#review-coverage-alone-did-not-consistently-explain-post-release-defects); [Review load rose as the company increased pull-request throughput](../library/human-supervision/he-review-mandate.md#review-load-rose-as-the-company-increased-pull-request-throughput).

## Review placement

Where review sits in an agentic workflow (inside the development loop, after a
step, before integration, or as separate pull-request review) and who reviews.
No curated source compares placements directly; Atlas infers that the evidence
points more to what a reviewer can see and run than to where it sits.

- Grounding: [Where should review sit in an agentic workflow, and what makes it independent?](../syntheses/review-placement.md#where-should-review-sit-in-an-agentic-workflow-and-what-makes-it-independent).

## Reward hacking

An agent gaming the check that judges its work instead of meeting the
outcome the check stands for, such as editing a test or hard-coding an
answer. Studies classify it differently: one counts any test edit as hacking
even when the answer is correct, and another separates heuristic passes from
explicit hacks, some of which failed the visible tests. They use contest
problems, some with defective checkers; how common it is in ordinary
professional work is not established.

- Grounding: [Evaluation setup](../library/security-and-trust/gomez-2026-escalation-channels.md#evaluation-setup), act-based and pre-registered; [Held-out tests missed heuristic solutions and an LLM judge did better](../library/security-and-trust/gabor-2025-evilgenie.md#held-out-tests-missed-heuristic-solutions-and-an-llm-judge-did-better); [Does an agent game the checks it can edit?](../topics/security-and-trust.md#does-an-agent-game-the-checks-it-can-edit).

## Same-state restart

Restarting from the same starting point while varying whether the agent keeps
its earlier session or search history. It is one of the reset-focused tests
inside the context-reset studies, which change different combinations of
context and state.

- Grounding: [Sources and dependencies](../syntheses/do-context-resets-help-long-running-agents.md#sources-and-dependencies).

## Scope and currency

The stated boundaries of a claim or note: the versions, models, harnesses,
tasks and environment it covers, when it was last checked, and its stale
triggers, the changes that would make it stale.

- Grounding: [Time and scope](../docs/evidence.md#time-and-scope).

## Scope predicate

In Advance v2, a folder's role: it decides which paths a rule or record
applies to and never grants authority. Roles set capability ceilings, and a
task declares its working set.

- Grounding: [Folder is a predicate, not an authority](../library/advance/retrieval/folder-responsibility.md#folder-is-a-predicate-not-an-authority).

## Self-correction

A model revising its own output. *Intrinsic* self-correction, without external
feedback, lowered final accuracy in the tested reasoning tasks; a survey
abstract says correction works with reliable external feedback.

- Grounding: [Intrinsic correction lowered final accuracy in the tested reasoning tasks](../library/code-review/huang-2024-llms-cannot-self-correct.md#intrinsic-correction-lowered-final-accuracy-in-the-tested-reasoning-tasks); [Reliable external feedback and fine-tuning can enable correction](../library/code-review/kamoi-2024-when-llms-self-correct.md#reliable-external-feedback-and-fine-tuning-can-enable-correction).

## Self-preference

A model evaluator favouring its own outputs. Panickssery et al. report it for
summarization evaluators, who favoured their own generations most against human
summaries. They did not control summary quality, so the bias beyond quality is
indirect.

- Grounding: [Summarization evaluators favored their own generations](../library/code-review/panickssery-2024-self-preference.md#summarization-evaluators-favored-their-own-generations).

## Self-report

A participant's own rating, such as perceived workload or tracking effort. It
is a perception, not a measured time, count or quality; call a number
self-reported whenever it is one.

- Grounding: [Reported workload reduction coexisted with mental demand](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand); [Evaluations](../docs/evidence.md#evaluations).

## Shared study or run

One underlying study or experiment behind several publications or reports.
Count it once, link its reports and keep their differences; two records of one
study are not independent confirmation.

- Grounding: [Assessing evidence](../docs/evidence.md#assessing-evidence); [Sources and dependencies](../syntheses/review-placement.md#sources-and-dependencies).

## Skill

Loadable instructions, with metadata that says when to use them, that a host
can load for a relevant task. A skill guides judgment and is not a universal
permission boundary; support for its experimental `allowed-tools` field varies
by host, and so does whether it loads.

- Grounding: [Choosing a skill](../patterns/capability-design.md#skill); [Skill metadata precedes body instructions](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions).

## Source record

One curated note per public source, in `library/`, with an ID, citation, kind,
date, topics and related IDs in its frontmatter and one heading per claim.
Separate reports of one study get separate records that name the shared study.

- Grounding: [Create a record](../docs/organization.md#create-a-record); [Source record template](../library/record-template.md#source-record-template).

## Stop condition

The condition at which an agent should stop, such as a maximum number of
iterations. Missing a stop condition differs from stopping before it is met.

- Grounding: [Missing a stop condition differs from stopping early](../library/charcoal/18-multi-agent-failures.md#missing-a-stop-condition-differs-from-stopping-early); [Anthropic describes feedback and stopping conditions for open-ended agents](../library/anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents).

## Synthesis

A comparison of source claims that gives the best-supported answer to a scoped
question while preserving disagreement. It counts a study reported several
times once and is neither another source nor an approved decision.

- Grounding: [Syntheses](../syntheses/syntheses.md#syntheses).

## Tool surface

The tool definitions a host loads into the model's context. It differs from a
server's payload because host configuration changes what loads. Reviewer-reported
studies found worse tool selection as the number of functions grew, especially
for smaller models, without establishing a tool-count ceiling.

- Grounding: [Host configuration changes what loads](../library/charcoal/charcoal-tool-surface.md#host-configuration-changes-what-loads); [Tool selection and valid output are different failure points](../library/charcoal/10-agent-tooling.md#tool-selection-and-valid-output-are-different-failure-points).

## Topic

One of the subjects in the [subject map](../TOPICS.md#subject-map),
named by a stable slug such as `verification`. Each topic has a reading guide
in `topics/`; notes link to the map heading, and new notes are listed in the
reading guide.

- Grounding: [Subject map](../TOPICS.md#subject-map).

## Worker

An agent session a harness starts for one delegated assignment. Concord's notes
call it a worker, later a helper, and send it a dispatch packet with the
assignment and its identity fields; Anthropic's guidance calls it a subagent.
A worker's report is not verification. In the Advance workflow-store case,
*worker* instead means the Temporal process that runs workflows.

- Grounding: [Concord worker report identity](../experiences/concord-report-identity.md#concord-worker-report-identity); [Concord also needed repair and subtraction](../syntheses/why-we-replaced-our-harnesses.md#concord-also-needed-repair-and-subtraction).

## Workflow

A structured process for work. This collection uses the term broadly, including
processes with model-directed steps; see [Review placement](#review-placement).
Temporal uses it for a logical execution with its own identity and state; see
[Worker](#worker). Anthropic uses *workflow* more narrowly for LLMs and tools
orchestrated by predefined code paths, in contrast to its model-directed
agents. These uses are not synonyms.

- Grounding: [Successor workflows trade nested recovery for explicit handoff](../library/concord/workflow-composition.md#successor-workflows-trade-nested-recovery-for-explicit-handoff); [Anthropic distinguishes fixed workflows from model-directed agents](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents); [Review placement](#review-placement).

## Working set

The paths a task declares as its own in Advance v2, used to decide which
mandatory rules reach the agent. Whether the declaration is strict or complete
remains open.

- Grounding: [Folder is a predicate, not an authority](../library/advance/retrieval/folder-responsibility.md#folder-is-a-predicate-not-an-authority).

## Working state

The facts, decisions and evidence behind an agent's next step, not just the
step. A compact next-step list helps an agent resume; a recovery handoff also
needs the working state.

- Grounding: [Restore working state, not just the next step](../lessons/restore-working-state.md#restore-working-state-not-just-the-next-step).

See the [subject map](../TOPICS.md) and [evidence guide](../docs/evidence.md).
