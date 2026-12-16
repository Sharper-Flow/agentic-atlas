# What the harness evolution selected for

## Question and scope

The owner of Goost, Advance and Concord asked what he was trying to avoid,
capture or move toward across those harnesses, what the changes were
discovering, and how research bears on those pressures. This synthesis reads
the generations as evolution: what kept being rebuilt, what survived every
rewrite, what was added and later removed, and what the removals taught.

It covers Goost (December 2025–January 2026), Advance (January–October 2026),
Concord (July 2026 onward) and the OpenCode host layer that ran the sessions
(May 2026 onward). [Why we replaced our harnesses](why-we-replaced-our-harnesses.md)
covers the individual replacement decisions; this synthesis looks across them.
Here evolution means changes people made over successive generations. Harnesses
that an agent searches or edits automatically are compared in the
[orchestration structure synthesis](orchestration-structure.md#best-supported-answer).

## Best-supported answer

Across the generations, surviving changes aimed to make the operator's checking
cheaper and removed machinery that needed tending; the cases do not measure
checking cost. Changes that produced unverified claims of completion or a
second copy of authority were removed.

1. **Proof moved from documents to behaviour.** Checks that a document was
   cited, hashed or registered were removed after they cost upkeep without
   proving behaviour. Remaining proof requirements aim to bind evidence to
   what ran; the records do not establish that every check does so. One removal
   ran the other way: retiring Concord's worker launcher gave up mechanical
   attestation of which subagent produced a result
   ([report identity](../experiences/concord-report-identity.md#uncertainty-and-follow-up)).
2. **Autonomy and human checkpoints changed together.** Agents gained room to
   work between checkpoints. Removing the last checkpoint, or requiring a
   separate approval for every item, each drew a correction.
3. **State moved out of the conversation.** Summaries and context snapshots
   lost authority; durable records, a bounded start-up packet and on-demand
   reads replaced them.
4. **Machinery that needed tending was deleted, and deletion became governed.**
   Workflows, mirrors and ledgers that drifted were removed, and later
   removals recorded why.
5. **Parallel sessions moved cost onto shared resources.** Running many
   sessions on one machine exposed contention for CPU, storage and tokens.

Research supports parts of this direction and qualifies others. In
simulated tasks, constantly reliable automation reduced failure detection, and
repeated dialogs reduced responses to a changed instruction. In one benchmark,
handing over context cut successor agent events and prompt tokens. In safety
organizations, controls accumulated; the authors attribute this to adding
them being easier than removing them. None of these settings is multi-session
software work. The research does not show that agents can settle their own
questions, and it warns that a short list of familiar approvals can still be
rubber-stamped.

## Scope and currency

- Last checked: 2026-12-15 UTC.
- Outcome measure: accepted results, operator checking time and defects
  prevented across harness changes. No linked case measures these outcomes;
  mechanism survival and prompt size are proxies.
- Evidence: Goost commits; Advance commits, issues and pull requests; Concord
  decisions, instructions, commits and pull requests; cleared summaries of the
  owner's private host records; and six research records added in this pass.
- Revisit triggers: controlled comparisons of harness designs on the same tasks
  and acceptance rubric; field studies of approval prompts in coding agents;
  measurements of recovery after refusals.

## Sources and dependencies

- Cases: [Goost](../experiences/goost-contract-checks.md),
  [Advance](../experiences/advance-mechanism-culls.md),
  [Concord](../experiences/concord-subtraction-wave.md) and the
  [host layer](../experiences/host-removal-records.md), with the other cases
  linked in the table below.
- Cleared private summaries: [status visibility](../experiences/agent-status-visibility.md#example-a-host-status-plugin-froze-tab-creation),
  [session approval rules](../experiences/concord-approval-boundary.md#example-a-host-imposed-a-narrower-session-specific-boundary),
  [host instruction load](../experiences/concord-standing-load.md#example-host-instructions-removed-duplicated-obligations),
  [parallel load](../experiences/host-parallel-load.md),
  [removal records](../experiences/host-removal-records.md) and
  [unverified effects](../experiences/host-unverified-effects.md). They come
  from one machine and have no public locator. The separate
  [host tuning case](../experiences/opencode-host-tuning-across-a-major-upgrade.md)
  covers the same host's configuration choices and their staleness after an
  upgrade.
- Research: [Bainbridge 1983](../library/human-supervision/bainbridge-1983-ironies-of-automation.md),
  [Parasuraman and Manzey 2010](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md),
  [Bravo-Lillo et al. 2014](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md),
  [Yan 2026](../library/human-supervision/yan-2026-permission-policies.md),
  [Rae et al. 2018](../library/rae-2018-safety-clutter.md),
  [KC and Budathoki 2026](../library/kc-budathoki-2026-handoff-debt.md), and
  existing records such as [Wu et al.](../library/human-supervision/wu-action-approval.md),
  [Liu et al.](../library/liu-2024-lost-in-the-middle.md),
  [Liu 2026](../library/liu-2026-agents-cannot-hand-over.md),
  [Hong et al.](../library/hong-2025-context-rot.md) and
  [Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md).

## Pressures across the generations

| Pressure | Kept and strengthened | Tried and reversed | What it taught |
|---|---|---|---|
| 1. Away from "done" that was not done | Proof bound to persisted, attributable evidence ([Advance](../experiences/advance-evidence-handoff.md#example-proof-gains-persistence-and-writer-attribution)) and stated goals bound to delivered outcomes ([Concord](../experiences/concord-goal-binding.md#example-a-different-problem-or-weaker-verb-can-displace-the-goal)) | A specification-citation gate ([Advance](../experiences/advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled)) and per-decision coverage records ([Concord](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire)) | A record that a document is cited or unchanged does not prove the behaviour ([anti-pattern](../anti-patterns/proving-the-document-instead-of-the-behaviour.md)) |
| 2. Away from approving everything, without losing the checkpoint | Six operator-reserved approval classes and an optional coordinator ([Concord](../experiences/concord-approval-boundary.md#example-investigation-and-coordination-do-not-substitute-for-approval)) | Apply treated as approval ([Goost](../experiences/goost-loop-guard.md#example-strict-apply-instructions-lost-human-confirmation)); coordinator approval for every item ([Concord](../experiences/concord-approval-boundary.md#example-investigation-and-coordination-do-not-substitute-for-approval)); a session re-tightened after a request was treated as approval ([host](../experiences/concord-approval-boundary.md#example-a-host-imposed-a-narrower-session-specific-boundary)) | Agents can work freely between checkpoints but should not cross one ([lesson](../lessons/keep-autonomy-between-checkpoints.md)) |
| 3. Toward seeing the fleet | Fixed closing lines, a sidebar with an explicit "unknown" state and a quiet-subagent monitor ([host](../experiences/agent-status-visibility.md#example-a-host-status-plugin-froze-tab-creation)) | Tab colour ([Goost and Advance](../experiences/agent-status-visibility.md#example-terminal-colour-gave-way-to-other-indicators)) and a status plugin that froze tab creation ([host](../experiences/agent-status-visibility.md#example-a-host-status-plugin-froze-tab-creation)) | The need for status outlived every rendering of it; status moved into structured text and harness state |
| 4. Away from loops that run away or stop early | Narrower failure tracking and restored loop instructions ([Goost](../experiences/goost-loop-guard.md#example-a-repetition-guard-gave-way-to-narrower-failure-tracking), [Advance](../experiences/advance-task-loop.md#example-softened-continuation-followed-by-explicit-loop-restoration)) | A repetition guard on every tool call ([Goost](../experiences/goost-loop-guard.md#example-a-repetition-guard-gave-way-to-narrower-failure-tracking)) and softened continuation ([anti-pattern](../anti-patterns/compressing-away-control-flow.md#cases-and-evidence)) | Loop control fails in both directions; a blanket guard broke ordinary work |
| 5. Toward state outside the chat | A bounded, core-derived boot packet and on-demand documents ([Concord](../experiences/concord-resume-context.md#example-core-derived-boot-replaces-summary-carried-authority)) | Summary-carried authority and context snapshots ([Concord](../experiences/concord-resume-context.md#example-core-derived-boot-replaces-summary-carried-authority)) | Summaries are advisory; authority comes from durable records ([lesson](../lessons/restore-working-state.md)) |
| 6. Away from duplicate truth | One planning authority outside the harness ([Concord](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire)) | A planning mirror ([Concord](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire)); a host rule file that Concord came to restate ([host](../experiences/concord-standing-load.md#example-host-instructions-removed-duplicated-obligations)) | Each copy adds a way to fall out of sync ([lesson](../lessons/one-writer-per-fact.md)) |
| 7. Away from machinery that needed tending | Successor criteria, do-not-revive entries and retiring clauses ([host](../experiences/host-removal-records.md#example-removal-named-what-could-replace-the-status-plugin), [Concord](../experiences/concord-subtraction-wave.md#example-other-coordination-surfaces-were-retired)) | Dead workflow surfaces ([Advance](../experiences/advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled)), the Temporal store ([Advance](../experiences/advance-workflow-store.md#example-recovery-queried-the-workflow-it-needed-to-recover)) and much of Concord's coordination machinery ([Concord](../experiences/concord-subtraction-wave.md#example-other-coordination-surfaces-were-retired)) | Trace what a control protects and record why it went; neither the host nor Concord records show that this prevented a revival ([lesson](../lessons/retire-duplicate-controls.md#observations-and-explanation)) |
| 8. Away from the standing cost of instructions | Role-partitioned instructions and generator budgets that refuse regrowth ([Concord](../experiences/concord-standing-load.md#example-helper-loads-shrink-and-profile-growth-is-bounded)) | A ratcheting line guard, removed at the owner's request after repeated compression ([Advance](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)) | Size is not behaviour: each cut reported bytes, lines or tokens, and Concord's review restored five weakened obligations ([lesson](../lessons/preserve-executable-instructions.md#observations-and-explanation)) |
| 9. Parallel sessions moved cost onto shared resources | A host-wide test gate and per-project state ([host](../experiences/host-parallel-load.md#example-parallel-tests-and-shared-state-strained-the-host)) | Uncapped parallel test runs, one shared store, per-session language servers ([host](../experiences/host-parallel-load.md#example-local-savings-changed-the-cost-boundary)) and context pruning that wrote roughly 10 to 17 cache tokens per token it removed ([host tuning](../experiences/opencode-host-tuning-across-a-major-upgrade.md#example-pruning-tool-output-multiplied-cache-writes)) | Many sessions turn the machine and the token meter into the bottleneck ([lesson](../lessons/count-operator-work.md), [cache lesson](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md)) |

## What the owner was finding out

These are inferences from the sequence of changes, not statements recorded at
the time.

- **Operator attention and trust were the scarce resource, not model
  capability.** Each generation added mechanisms to save attention, then cut
  those that consumed it: the culls in pressures 7 and 8 removed machinery the
  operator had to maintain or approve.
- **Trust moved from words to derived records.** Instructions, summaries and
  claims of enforcement lost authority to records derived from what ran. The
  host layer shows the plainest form: a plugin installed but never loaded, an
  enforcement plugin that instructions cited but that did not exist
  ([installed plugin](../experiences/host-unverified-effects.md#example-an-installed-plugin-and-an-imagined-enforcer-did-nothing)),
  and a change deployed but not yet in effect
  ([registration](../experiences/host-unverified-effects.md#example-registration-was-mistaken-for-live-effect)).
- **Some host practice reappears as harness law.** Host removal records and
  Concord's rule that a test deletion cite its retiring clause share a shape,
  and Concord's corpus came to restate obligations from a host rule file that
  the owner then retired ([removal records](../experiences/host-removal-records.md#uncertainty-and-follow-up),
  [host instruction load](../experiences/concord-standing-load.md#example-host-instructions-removed-duplicated-obligations)).
  Causation between the two is not established.

## Agreement and conflict

### Where research confirms the direction

- **Proof bound to behaviour.** Rae et al. argue that visible safety activity
  can stand in for operational safety and produce compliance on paper
  ([visible activity](../library/rae-2018-safety-clutter.md#visible-safety-activity-can-displace-evidence-of-operational-safety)).
  That matches the removal of document-proof checks in pressure 1.
- **Bounded state for handoff.** KC and Budathoki report that context-bearing
  handoffs cut successor agent events by 20–59% and prompt tokens by 42–63%
  against repository-only takeovers, and present handoff text as evidence to
  verify ([handoffs](../library/kc-budathoki-2026-handoff-debt.md#context-bearing-handoffs-reduced-measured-rediscovery-in-the-reported-benchmark),
  [evidence to verify](../library/kc-budathoki-2026-handoff-debt.md#handoff-text-was-presented-as-evidence-to-verify)).
  That fits Concord's derived boot packet and advisory summaries.
- **Summaries are not authority.** The
  [constraints synthesis](do-constraints-survive-compaction-and-handoff.md#best-supported-answer)
  finds that compaction and handoff summaries lose behavioural rules. Two
  studies found rules lost more readily than adjacent requirements or facts;
  a third found a formatting prohibition followed less often than a
  requirement, without measuring retention. One compaction comparison found
  rules outlasted mostly numerical facts. This supports Concord's rule that
  summaries are advisory, though realistic studies show the loss more clearly
  than the resulting violations.
- **Smaller context is not cheaper.** The
  [cost synthesis](what-drives-agent-run-cost-and-which-levers-lower-it.md#best-supported-answer)
  reports billed runs in which prompt-cache traffic was about 80% of the
  bill and the most aggressive tool-output compression raised cost. That
  matches the direction of the host pruning measurement in pressure 9.
- **Governed removal.** Rae et al. describe controls that are easier to add
  than to remove, producing a ratchet, and a higher evidence demand for removal
  than addition ([ratchet](../library/rae-2018-safety-clutter.md#addition-and-removal-pressures-produce-a-ratchet),
  [evidence demand](../library/rae-2018-safety-clutter.md#removal-faced-a-higher-evidence-demand-than-addition)).
  Recorded removal reasons are one response to that asymmetry; no record
  here shows that they worked.

### Where research qualifies it

- **A checkpoint needs a capable human.** Bainbridge argues that automation can
  leave people the hardest residual tasks with less support and weaker skills
  ([residual tasks](../library/human-supervision/bainbridge-1983-ironies-of-automation.md#automation-can-leave-difficult-residual-tasks-without-adequate-support),
  [skills](../library/human-supervision/bainbridge-1983-ironies-of-automation.md#rare-intervention-can-weaken-skills-and-situational-knowledge)).
  Parasuraman and Manzey report a study in which, alongside competing manual
  tasks, detection of automation failures was 82% when reliability varied and
  33% when it stayed constant
  (a second-hand figure; [complacency](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md#competing-manual-tasks-can-reduce-detection-of-automation-failure)).
  By analogy, a checkpoint may be weakest when the agent has seemed reliable.
- **Fewer prompts help only if the dropped ones were noise.** Bravo-Lillo et
  al. found that repeated dialogs cut responses to a changed instruction
  ([habituation](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md#repeated-control-dialogs-reduced-responses-to-a-changed-instruction)).
  Yan found user-authored policies cut runtime prompts but blocked less
  simulated overreach and did not reliably cut total intervention time
  ([overreach](../library/human-supervision/yan-2026-permission-policies.md#user-authored-policies-blocked-less-simulated-overreach),
  [time](../library/human-supervision/yan-2026-permission-policies.md#fewer-prompts-did-not-reliably-reduce-total-intervention-time)).
- **Bounded notes are smaller, not more successful.** In KC and Budathoki's
  main comparison, raw traces passed held-out tests on more tasks than notes,
  while notes had a much smaller initial prompt; initial prompt size is not
  full takeover cost
  ([raw traces](../library/kc-budathoki-2026-handoff-debt.md#raw-traces-solved-more-than-notes-in-the-main-aggregate-comparison)).
  In Liu's synthetic text worlds, a chain of short notes learned less than one
  agent with its whole history, mostly because each note was written from the
  previous note; a note written from the full record regained most of the loss
  ([chain](../library/liu-2026-agents-cannot-hand-over.md#every-model-learned-less-through-a-chain-of-notes-than-with-its-whole-history),
  [cause](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none)).
  That fits deriving the start-up packet from durable records rather than
  from the last summary; the study measured no cost and does not claim
  transfer to software work.

### Where research challenges it

- **No source here supports agents settling their own questions.** The owner's
  recorded aim was self-sufficient agents with a defined set of reserved
  decisions ([approval boundary](../experiences/concord-approval-boundary.md#context)).
  None of the research in this pass tests that aim.
- **Familiarity can erode a short approval list.** Parasuraman and Manzey
  report that experience and ordinary practice did not remove observed
  complacency ([experience](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md#experience-and-ordinary-practice-did-not-eliminate-observed-complacency)).
  Six reserved classes do not guarantee careful review of each prompt.
- **A control that looks redundant may carry load.** Rae et al. note that
  redundancy can contribute to safety
  ([redundancy](../library/rae-2018-safety-clutter.md#redundancy-can-contribute-to-safety)).
  Concord restored a required dependency scan that had existed only in a
  disabled nightly job, during a period of simplification; the record does not
  establish that a particular removal caused the gap
  ([coordination scope](../experiences/concord-coordination-scope.md#example-simplifying-coordination-without-removing-every-check)).

## Interpretation and limits

- Public commits, issues and decisions show that mechanisms changed and what
  their authors reported. They do not measure accepted results, operator time
  or defects prevented. Public vendor release histories share the gap: they
  record what was removed, rarely why
  ([convergence limits](what-does-harness-convergence-show.md#interpretation-and-limits)).
- The cases are first-hand and project-authored. The host summaries come from
  one machine and have no public artifacts.
- The research comes from process control, aviation, security dialogs,
  simulated agent tasks and benchmarks. It offers mechanisms, not measurements
  of multi-session software work.
- Several pressures are inferred from what was built and removed. A different
  reading of the same changes, such as ordinary churn in fast-moving tools,
  cannot be excluded.
- Survival across these rewrites, like
  [convergence across shipped harnesses](what-does-harness-convergence-show.md#interpretation-and-limits),
  records what builders chose, not which designs produce accepted changes.

## Open questions

- [Does narrowing operator approval to a few classes preserve oversight quality, or does familiarity erode it?](../questions/questions.md#does-narrowing-operator-approval-to-a-few-classes-preserve-oversight-quality-or-does-familiarity-erode-it)
- [After a refusal or failed gate, how often does the documented recovery path work without the failed component?](../questions/questions.md#after-a-refusal-or-failed-gate-how-often-does-the-documented-recovery-path-work-without-the-failed-component)
- [When do repository context files improve accepted results per unit cost?](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost),
  extended in this pass to per-role standing instructions.

## Revisions

- 2026-12-15: First version, from the second retrospective pass and six new
  research records.
- 2026-12-15: review. Compared the pressures with the constraints, cost and
  convergence syntheses, added Liu's hand-over study and separated automated
  harness evolution.
- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-16: linked the vendor release histories of removals.
