# Research questions

This register tracks questions, not findings or decisions. Link each question
to [subject map](../TOPICS.md) headings and relevant source claims or
[syntheses](../syntheses/syntheses.md) as evidence arrives.

Use **open** when unresolved, **investigating** when work is underway, and
**resolved** only with a linked, scoped answer and its evidence. Record what
evidence would resolve the question, and what new evidence or change in scope
would reopen it. Keep the earlier answer and evidence when reopening; a
resolved [research question](../concepts/glossary.md#research-question) is not an approved decision.

## Question template

Copy this form into the register; replace prompts with supported details.

```markdown
## [Scoped research question?]

- Topic: [Subject map heading](../TOPICS.md#heading-anchor), one per relevant heading.
- Status: open, investigating or resolved.
- Evidence: link specific claim headings or syntheses, with their locators,
  conditions and limitations; distinguish an unresolved question from a
  negative result.
- Evidence needed: what would resolve the question, and which outcome measure
  must the answer use?
- Scoped answer: when resolved, link its evidence and state remaining uncertainty.
- Reopen if: what evidence or scope change would challenge the answer?
- Earlier answers: retain prior answers and evidence when reopening.
```

## When should a coding agent clarify incomplete requirements?

- Topic: [Intent](../TOPICS.md#intent), [Verification](../TOPICS.md#verification).
- Status: open.
- Evidence: [clarification synthesis](../syntheses/when-to-clarify.md#sources-agreement-and-differences)
  compares drafts before answers, clarification before versus during coding,
  and missed versus unnecessary interaction in simulated benchmarks.
  [ClarifyGPT](../library/intent/mu-2024-clarifygpt.md#asking-clarifying-questions-when-sampled-programs-disagreed-raised-pass-rates)
  asked when sampled programs disagreed; answers from ten participants raised
  GPT-4 Pass@1 on MBPP, but the simulated user in four benchmarks saw ground-truth tests.
  Added cost is unknown.
- Evidence needed: matched real-client tasks varying draft, timing and
  reconciliation of later answers; count missed and unnecessary questions,
  accepted outcomes, all attempts, client effort and total cost.
- Reopen if: models, task mix, client access or reconciliation protocols change.

## Which repository agent rules improve accepted work?

- Topic: [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification).
- Status: open.
- Evidence: [rule synthesis](../syntheses/which-agent-rules-help.md#rule-ablations-and-whole-files)
  compares screened rule ablations and whole-file results; its
  [compliance discussion](../syntheses/which-agent-rules-help.md#availability-is-not-compliance)
  covers synthetic prompting and chat, not accepted repository work.
- Evidence needed: matched rule-level, whole-file and task-routed comparisons
  on varied repositories and agents, with actual loading, discovery of routed
  documents and compliance observed;
  independently assess accepted work, failures and all-attempt cost.
- Reopen if: models, client loading policy, rule content or task mix change.

## When does another concurrent coding agent stop saving human time per independently accepted change at equal quality?

- Topic: [Human supervision](../TOPICS.md#human-supervision)
- Status: open.
- Evidence: the [comparison](../syntheses/human-supervision.md) covers coding
  experiments, observation and review records, and simulated robot models;
  none measures this cost at equal quality.
- Evidence needed: vary [concurrency](../concepts/glossary.md#concurrency) in the same harness; measure switching,
  intervention, review, rework and failures through independent acceptance and
  quality follow-up, including all human time.
- Reopen if: task, harness, model or quality standards materially change.

## Which parts of agent work most need human judgment, and how should they be presented to avoid over-reliance?

- Topic: [Human supervision](../TOPICS.md#human-supervision)
- Status: investigating.
- Evidence: the [judgment synthesis](../syntheses/human-judgment-with-agents.md)
  compares mixed collaboration results, incorrect persuasive output and
  interventions that did not eliminate [over-reliance](../concepts/glossary.md#over-reliance). Expert debugging of
  human-written Pascal and a conceptual account of intuition do not directly
  measure experts judging agent output.
- Evidence needed: matched studies of expert and novice judgment, presentation,
  verification, independent outcomes and all human effort in agent work.
- Reopen if: models, tasks, expertise or presentation change, or new evidence
  challenges a scoped answer.

## How are results independently checked and escalated?

- Topic: [Verification](../TOPICS.md#verification), [Decision governance](../TOPICS.md#decision-governance).
- Status: open.
- Evidence: the [Advance synthesis](../syntheses/advance-delegation-and-verification.md)
  compares a narrow seeded-fault study, model-judge errors and an untested
  escalation proposal. A separate checker can share the builder's mistaken
  requirements or stale evidence.
  In [Goost](../concepts/glossary.md#goost-advance-and-concord), [static code inspection](../experiences/goost-contract-checks.md#example-missing-exit-status-can-yield-a-green-inferred-result)
  found that missing exit status and empty output could yield green; runtime
  frequency is unknown. In Concord, a [review baseline](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation)
  paired historical runs with a different digest; the correction was not a new
  evaluation. The [instruction pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
  omitted a screenshot requirement from its rubric; the small, combined
  comparison establishes neither regression nor safety. [Feedback and acceptance](../syntheses/feedback-and-acceptance.md)
  compares checks that helped repair with checks that missed defects.
  [Protected acceptance tests](../library/charcoal/15-test-strategy.md#separate-ownership-of-acceptance-from-implementation)
  are a proposal, not a tested assignment of decision rights. The
  [review placement synthesis](../syntheses/review-placement.md) covers who
  reviews and where, for the narrower
  [review placement question](#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent).
  The [independent verification synthesis](../syntheses/independent-verification.md)
  compares the primary studies: in
  [one small registered study](../library/verification/sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests)
  a fresh-context verifier found more seeded faults than the builder's tests,
  and a [verifier from another provider](../library/verification/sion-2026-who-verifies-the-builder.md#a-verifier-from-another-provider-detected-fewer-faults-than-the-same-model-verifier),
  used as a replacement, found fewer.
  [Mathews and Nagappan](../library/verification/mathews-2024-test-generators-validate-bugs.md#coverage-driven-generators-that-discard-failing-tests-kept-tests-that-validated-bugs)
  found that filtering tests against buggy current code retained tests validating
  bugs. [Kim et al.](../library/verification/kim-2025-correlated-errors.md#different-models-often-chose-the-same-wrong-answer-more-so-when-accurate-or-related)
  found shared wrong answers across models on multiple-choice questions and
  ratings, not code; a different provider alone does not establish independent errors.
  [Did the tool run?](../syntheses/did-the-tool-run.md) separates action from turn exit and check timing.
  [Overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md#cases-and-evidence)
  traces tool statuses that promised more than the next reader could check.
- Evidence needed: matched checker evaluations with known faults, ambiguous
  requirements, false acceptances and rejections, version changes and unavailable
  owners; include source claims, actual [escalation](../concepts/glossary.md#escalation) outcomes and independent
  adjudication, with their scope and limitations. In particular, on
  repository-scale tasks where builders make real errors, compare the
  builder's tests, a fresh-context verifier writing from the specification,
  and a verifier from another model, both as a replacement and as an
  addition, with the builder unable to see or edit the verifier's checks.
  Count escaped defects, false blocks, all attempts and human review time
  against accepted results.
- Reopen if: such a comparison reverses the fresh-context or cross-provider
  result, or a new model or harness changes how often builders game visible
  checks.

## When does enforcing a rule prevent more violations than stating it?

- Topic: [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification),
  [Security and trust](../TOPICS.md#security-and-trust).
- Status: open.
- Scope: coding agents making repository changes, starting with restrictions
  on which files they may edit.
- Evidence: the [rule text and enforcement synthesis](../syntheses/rule-text-and-enforcement.md)
  distinguishes test passes under written guidance from changes in hacking
  rates with voluntary escalation and prevention of direct calls in a mock
  tool-veto test. These outcomes do not rank the controls.
  [TellOnce compared the same rules as text and with run-time checks](../syntheses/rule-text-and-enforcement.md#what-changes-when-the-rules-stay-the-same)
  for simulated preferences, not repository edits, and the checks used more
  computation. [ImpossibleBench varied
  file access](../syntheses/rule-text-and-enforcement.md#what-would-settle-the-comparison)
  but measured more than forbidden edits. [Zhao et al. found a check could
  break a different task type](../syntheses/rule-text-and-enforcement.md#when-a-check-travels-to-the-wrong-task)
  but did not compare the check with prose.
  A [synthetic editing comparison](../examples/enforcement/README.md) replays
  three readers' choices; it does not observe real edits or establish reliability.
- Evidence needed: compare the same restriction as written guidance, a tool
  veto and both at a matched budget. Include authorised exceptions and tasks
  outside the rule's scope. Independently measure violations, false blocks,
  recovery and accepted changes; count total cost across all attempts.
- Reopen if: models, rules, tool boundaries or task conditions change.

## When does moving evidence help more than shortening the input?

- Topic: [Context](../TOPICS.md#context), [Cost and models](../TOPICS.md#cost-and-models).
- Status: open.
- Evidence: the [long-input synthesis](../syntheses/long-input-position-and-length.md#position-effects-differ-across-tested-tasks)
  compares position findings in different retrieval tasks and models; neither
  establishes the best arrangement for a coding agent.
- Evidence needed: matched engineering tasks comparing evidence movement at
  fixed length with shortening at fixed position, preserving necessary evidence
  and instructions; measure accepted outcomes and total cost across all attempts.
- Reopen if: models, harnesses, tasks or acceptance standards change.

## When does delegation or reduced peak context reduce cost per accepted change?

- Topic: [Cost and models](../TOPICS.md#cost-and-models),
  [Context](../TOPICS.md#context), [Orchestration](../TOPICS.md#orchestration).
- Status: open.
- Evidence: the [Advance synthesis](../syntheses/advance-delegation-and-verification.md#sources-dependencies-and-competing-evidence)
  contrasts a model-free prompt-size probe with mixed orchestration and serving
  results. None measures the complete accepted-change cost for Advance.
  The [human supervision comparison](../syntheses/human-supervision.md#best-supported-answer)
  examines the human-time component separately. The
  [combined-change proposal](../patterns/check-the-combined-change.md#trade-offs-and-cost-per-accepted-result)
  adds integration checks to parallel writing; its cost per accepted result is
  unknown.
  On one synthetic sequential task, fresh agents passing notes beat one
  long-context agent at matched per-step budgets
  ([Anchan and Sen](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md#a-chain-of-fresh-agents-beat-one-long-context-agent-on-a-20--to-100-step-ledger-task)),
  and a code-run manager and worker loop raised coding pass rates at about
  three times the cost
  ([GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md#the-scaffold-roughly-tripled-cost-but-some-scaffolded-cheaper-models-matched-a-frontier-single-call-at-lower-cost));
  neither counts accepted changes. See the
  [orchestration structure synthesis](../syntheses/orchestration-structure.md#agreement-and-conflict).
  In billed Claude Code runs, compressing tool output by 38% raised cost by
  6.8%, because cache traffic dominated the bill and trajectories changed
  ([Weinberger and Hozez](../library/weinberger-2026-token-reduction-not-cost-reduction.md#the-most-aggressive-compression-cut-tool-output-38-and-raised-billed-cost-68)).
- Evidence needed: matched single-loop, parallel-reader and parallel-writer
  comparisons with equal acceptance criteria, actual request sizes and serving
  costs, all attempts, integration, verification, rework and human effort.
- Reopen if: a different model, serving regime, task mix or acceptance standard
  challenges a scoped answer.

## When does experience stored from earlier tasks improve a coding agent's accepted results?

- Topic: [Context](../TOPICS.md#context).
- Status: open.
- Evidence: on 111 repository tasks chosen because a useful earlier experience
  existed, four memory systems showed no reliable gain in passing tests over no
  memory; one of twelve comparisons showed a loss
  ([Fan et al.](../library/fan-2026-vibemembench.md#four-memory-systems-did-not-show-a-gain-over-no-memory-in-twelve-comparisons)).
  A short preselected record, written with the target task in view, gave gains
  of up to 4.5 points that were
  [not separable from zero](../library/fan-2026-vibemembench.md#selected-experience-gave-small-gains-whose-intervals-all-include-zero).
  In another setting, reused user feedback raised first-delivery scores by
  under two points, with no significance test
  ([TellOnce](../library/decision-governance/zhou-2026-tellonce.md#reusing-earlier-feedback-raised-first-delivery-quality-slightly-on-new-coding-tasks)).
  Resuming the same interrupted task is a different question, covered by
  [Handoff Debt](../library/kc-budathoki-2026-handoff-debt.md#context-bearing-handoffs-reduced-measured-rediscovery-in-the-reported-benchmark).
  Liao argues that documents the agent maintains should replace recalled
  snippets, but his plugin has
  [no published outcome evaluation](../library/context/liao-2026-agents-need-documentation.md#operator-has-no-published-outcome-evaluation).
- Evidence needed: tasks not selected for memory benefit, comparing no memory,
  existing repository documentation, documents the agent maintained during
  earlier tasks, and stored experience, with retrieval available during the
  task; count accepted changes and total cost, including what each method
  spends on extraction, upkeep, retrieval and human steering.
- Reopen if: a scoped answer is recorded and a new memory system, retrieval
  policy or model changes it.

## When do repository context files improve accepted results per unit cost?

- Topic: [Context](../TOPICS.md#context),
  [Information organization](../TOPICS.md#information-organization)
- Status: investigating.
- Evidence: [synthesis](../syntheses/do-repository-context-files-help-coding-agents.md).
  With documentation in place on Python benchmarks, files did not
  significantly improve success and raised inference USD per instance
  ([Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison));
  with other documentation removed, generated files improved average success
  ([appendix B](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed)).
  Meta reports fewer tool calls and tokens per task on six tasks, with no
  success counts
  ([Ganeriwal et al.](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)).
  A stale line in a file changed agent behaviour without changing test
  outcomes; the one effort cost resolved was about two extra tool calls per
  run for one model on one stale command
  ([Mehtiyev et al.](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#the-stale-test-command-failed-silently-and-task-success-did-not-show-the-cost)),
  and measurable instructions were mostly followed always or never in real
  commits
  ([Voria et al.](../library/decision-governance/voria-2026-context-file-adherence.md#instructions-were-mostly-followed-always-or-never));
  see the [rule lifecycle synthesis](../syntheses/rule-lifecycle.md#best-supported-answer).
  Stale files add a maintenance question: agents often followed a stale test
  command, task success was essentially unchanged and no run corrected the file
  ([lesson](../lessons/recovery-does-not-correct-instructions.md#observations-and-explanation)).
  Per-role standing instructions raise the same question inside a harness:
  Concord cut its implement helper's measured load from 28,726 to 19,068
  tokens, but measured no task outcome, and review restored five weakened
  obligations ([helper load](../experiences/concord-standing-load.md#example-helper-loads-shrink-and-profile-growth-is-bounded)).
  Advance reported byte and line reductions and removed a line guard at the
  owner's request ([instruction budget](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)).
  The [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#open-questions)
  extends this question to per-role standing instructions.
  In one small test, a 7 KB file instead of a 67 KB one cut a short task's
  modelled cost by a third, but the files' contents also differed and longer
  tasks showed no clear effect
  ([Zandl](../library/zandl-2026-claude-code-add-ons.md#a-shorter-instruction-file-cut-the-cost-of-a-short-task-and-the-article-omits-a-failed-counterpart)).
- Evidence needed: matched tasks comparing no file, always-loaded and opt-in
  files while varying how much other documentation is available; count all
  attempts and their cost, and state what qualifies as an accepted result
  (passing tests, human review or merge). For harness instructions, compare
  a shared instruction set with role-partitioned budgets, measuring
  obligations kept, accepted results and cost.
- Reopen if: a new model, loading policy or level of existing documentation
  changes the success and cost trade-off.

## Where should review sit in an agentic development workflow, and what makes it independent?

- Topic: [Code review](../TOPICS.md#code-review), [Verification](../TOPICS.md#verification),
  [Orchestration](../TOPICS.md#orchestration)
- Status: open.
- Scope: compares review inside the development loop, after each step and
  before integration, with a separate review of the pull request. Covers
  human-authored and agent-authored changes, and reviews by humans, the same
  model or a different agent. Narrows
  [How are results independently checked and escalated?](#how-are-results-independently-checked-and-escalated)
- Evidence: the [review placement synthesis](../syntheses/review-placement.md#best-supported-answer)
  distinguishes when people discovered bugs from when agents reviewed the
  change. [Reviewer context](../syntheses/review-placement.md#what-information-helps-a-reviewer)
  can improve precision while reducing recall. No curated study compares
  feedback timing under matched conditions. That is missing evidence, not
  evidence that timing makes no difference.
- Evidence needed: [paired runs](../examples/verification/README.md#how-could-we-test-review-placement)
  with the same reviewer, budget and repair opportunity. Judge the final
  results independently, separating misses at review from later regressions,
  and count all attempts and human effort per accepted change.
- Reopen if: new evidence or changed conditions materially challenge a
  scoped answer.

## How should a harness keep prohibitions and boundaries intact across compaction, handoff and long sessions?

- Topic: [Intent](../TOPICS.md#intent), [Context](../TOPICS.md#context),
  [Security and trust](../TOPICS.md#security-and-trust)
- Status: investigating.
- Evidence: [synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md).
  Summaries lose behavioural rules more than facts or deliverables in real
  sessions, handoffs and synthetic benchmarks
  ([Salle et al.](../library/salle-2026-compaction.md#swe-chat-summaries-omit-process-and-scope-constraints-more-often);
  [Wang et al.](../library/intent/wang-2026-facts-without-rules.md#handoff-summaries-kept-facts-but-dropped-boundary-markers-and-the-two-were-uncorrelated)),
  although against prominence-matched facts rules survived more often
  ([Kwartler et al.](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md#rules-survived-summarization-more-often-than-prominence-matched-facts-but-most-were-still-dropped)).
  Pinning rules outside compaction prevented violations on a synthetic
  benchmark but not an operator impersonation
  ([Chen](../library/chen-2026-governance-decay.md#an-operator-impersonation-and-an-optimized-injection-defeated-the-defenses)).
  In realistic tasks, the link from a dropped rule to a violation pointed the
  same way but was not significant
  ([Salle et al.](../library/salle-2026-compaction.md#dropped-rules-were-broken-about-twice-as-often-but-violations-were-rare-and-not-significant)).
  Without compaction, [formatting prohibitions](../library/intent/gamage-2026-omission-constraints-decay.md#in-one-model-a-formatting-prohibition-fell-from-73-to-33-compliance-with-depth-while-a-requirement-held-at-100)
  decayed with conversation depth in some models on a synthetic task.
  In synthetic handoffs, an [authorization check](../library/intent/sun-2026-must-becomes-maybe.md#restoring-the-stop-label-and-fields-restored-the-blocker-an-authorization-check-prevented-the-action-but-left-the-handoff-damaged)
  prevented nearly all forbidden actions while leaving the handoff damaged; outcome-only
  checking would miss the loss.
- Evidence needed: a realistic coding study with user-given process
  instructions and scope exclusions that compares rules left in history,
  pinned after compaction, and held in a preserved channel; measure
  violations among rules that become relevant again, task outcome, refusals
  and added tokens; include an in-context attempt to rescind a rule.
- Reopen if: a harness changes how it preserves system or developer messages;
  a trusted operator channel is tested; or a larger realistic sample finds a
  significant effect, or none.

## When should an agent clear its context, and what must carry over?

- Topic: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)
- Status: investigating.
- Evidence: [synthesis](../syntheses/do-context-resets-help-long-running-agents.md).
  Combined strategies that reset context beat single or parallel runs on most
  graded optimization tasks, but neither headline comparison isolates the
  reset. Reset-focused tests are narrower: clearing context alone raised Cai
  et al.'s 11-task average at a matched credit budget but lost on five tasks
  ([flush only](../library/cai-2026-fork-and-flush.md#clearing-context-alone-beat-single-runs-on-average-but-not-on-every-task)),
  and forgetting from the same plateaued AHC014 state gained more than
  continuing over the same number of proposals
  ([Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend)).
  On timing, small development runs found that a plateau trigger often never
  fired and that two fixed schedules both beat single runs
  ([schedules](../library/cai-2026-fork-and-flush.md#fixed-schedules-beat-single-runs-in-development-runs-a-plateau-trigger-often-never-fired));
  which timing rule generalizes is unknown. On carry-over, the studies keep
  the workspace or the best candidate, and
  [Memento](https://www.anthropic.com/research/self-replicating-ai) keeps the
  workspace and a short note. Salle et al. report that summaries omit process
  and scope constraints more often than feature requirements
  ([primary analysis](../library/salle-2026-compaction.md#swe-chat-summaries-omit-process-and-scope-constraints-more-often));
  omission is not itself a violation, and this measures retention, not resets.
  In synthetic worlds, writing each note from the previous note caused most
  of the hand-over loss for two of three models, while a note written from the full record regained
  most of that loss
  ([Liu](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none)),
  which bears on what a carried-over note is written from.
  On the carrier, the omp maintainer reports that in an extractive QA test
  history rendered as text images scored 0.601 to 0.882 answer F1 across four
  models, while model-written compaction summaries scored 0.000 to 0.406 and
  OpenAI's remote compaction 0.896
  ([Snapcompact](../library/boluk-2026-snapcompact.md#summary-based-compaction-scored-far-below-a-text-bitmap-for-three-of-four-models-in-an-extractive-qa-test));
  the test is unreproduced and measures recall, not task outcome.
  No source covers human-accepted
  engineering work.
- Evidence needed: matched-budget comparisons on software engineering tasks
  that vary reset timing and what is carried over (workspace, notes, best
  result, and the user's constraints and exclusions); measure both the
  outcome and whether the agent still obeys the original constraints after
  the reset; count all attempts and their cost; define acceptance (passing
  tests, review or merge).
- Reopen if: a new model or harness changes whether resets help, an adaptive
  trigger fires reliably and beats a fixed schedule, or a reset that carries
  constraints forward fails to preserve compliance.

## Does convergence among production harnesses indicate which designs work?

- Topic: [The landscape](../TOPICS.md#the-landscape),
  [Context](../TOPICS.md#context)
- Status: open.
- Evidence: the [landscape synthesis](../syntheses/what-does-harness-convergence-show.md).
  At July 2026 pins, none of eleven harnesses used an agent framework or
  embedding retrieval over code, and 8 of the 9 with skills loaded skill
  bodies on demand
  ([Barbaste et al.](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md#no-studied-harness-imports-an-agent-framework-or-retrieves-code-by-embeddings);
  [skills](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md#skill-bodies-load-on-demand-and-some-harnesses-activate-skills-by-path)),
  but the study ran nothing and records imitation between vendors. The one
  curated vendor report of large multi-agent runs gives output size and CI
  status, and one merged change without stated acceptance criteria
  ([Cursor](../library/the-landscape/lin-2026-cursor-scaling-agents.md#cursor-reports-week-long-runs-producing-large-codebases-only-one-result-is-reported-as-merged)).
  [Vals](../library/vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model)
  compared whole stock harnesses without extensions on 155 selected tasks;
  per-model score ranges, up to 4.97 points, were about the size of its error
  bars, and it isolated no design and no cost per human-accepted change.
  No curated source compares a shared design with alternatives on outcomes;
  that is missing evidence, not a negative result. Pi omits MCP
  and subagents by design, and its fork omp added both within three days
  ([Oh My Pi](../library/oh-my-pi.md#omp-began-as-a-fork-that-added-the-features-pi-declined));
  no curated source compares the two on outcomes. Vendor release histories
  of Claude Code, Codex CLI and OpenCode record removals, but rarely why, and
  none reports the outcome behind one
  ([convergence limits](../syntheses/what-does-harness-convergence-show.md#interpretation-and-limits)).
- Evidence needed: head-to-head runs of harness designs on a shared task
  set, varying one subsystem at a time (retrieval, skill loading, isolation,
  merge strategy), with accepted changes, total cost and attempts counted.
- Reopen if: a scoped answer is recorded and a later source study or
  outcome comparison changes which designs are shared or which perform.

## Should agent adoption on an existing project start with an inventory or per change?

- Topic: [Adoption](../TOPICS.md#adoption),
  [Decision governance](../TOPICS.md#decision-governance)
- Status: open.
- Evidence: the [adoption synthesis](../syntheses/what-can-be-recovered-when-agents-join-an-existing-project.md).
  Recovery from code is incomplete
  ([UCRBench](../library/adoption/xiao-2025-ucrbench-use-case-recovery.md#models-left-44-to-65-of-user-goal-use-cases-unmatched));
  owner files are rare and weakly followed
  ([CODEOWNERS](../library/adoption/lulla-2025-codeowners-review-assignments.md#designated-owners-took-part-in-a-minority-of-pull-requests));
  Google's static analysis
  [adopts per change](../library/adoption/sadowski-2018-static-analysis-lessons.md#google-shows-findings-only-on-code-being-changed-and-enforces-a-check-only-after-cleanup).
  No curated source compares the two orders for agents; that is missing
  evidence, not a negative result.
- Evidence needed: matched adoptions on existing repositories, one starting
  with an inventory of rules, owners and conventions and one adopting per
  area on first change, measuring owner hours, rejected or reworked agent
  changes and accepted changes per unit cost; recovery studies that report
  precision and recall on undocumented code.
- Reopen if: a scoped answer is recorded and recovery recall, repository
  size or the cost of owner review changes materially.

## When does reorganizing code or records lower cost per accepted result without losing correctness?

- Topic: [Information organization](../TOPICS.md#information-organization),
  [Cost and models](../TOPICS.md#cost-and-models)
- Status: open.
- Evidence: [synthesis](../syntheses/does-organizing-code-and-records-change-agent-cost-or-correctness.md).
  Cleaner code left one agent's pass rate unchanged and cut pooled input
  tokens by 7.1%, with mixed per-task results
  ([Trivedi and Schmitt](../library/trivedi-2026-code-cleanliness-coding-agents.md#per-task-effects-varied-widely-and-11-of-27-tasks-reversed-the-pooled-saving));
  page summaries and a retrieval tool cut wiki answer cost by 30% to 58%
  across access conditions, with a small correctness and completeness loss
  ([Cochran](../library/cochran-2026-progressive-disclosure-wiki.md#answer-quality-held-overall-but-was-not-shown-to-hold-when-the-catalog-was-preloaded));
  generated documentation raised tokens and resolved issues in a fixed
  pipeline ([Pan et al.](../library/pan-2026-reporepair.md#documentation-raised-localization-and-repair-tokens)).
  None reports changes accepted by review or merge. Only RepoRepair reports
  a cost for producing the aid: documentation generation averaged $0.12 of
  $0.44 per issue on SWE-bench Lite and $0.20 of $0.56 on Multimodal,
  amortized over each repository's issue sequence.
- Evidence needed: the same tasks run by more than one model or harness on
  matched variants (names, structure, per-unit summaries or documentation,
  retrieval tool), counting every attempt, the cost of writing and
  maintaining the aid, and accepted results defined as review or merge rather
  than passing tests alone.
- Reopen if: not applicable while open. Revisit when a replication with a
  second model or a study of an agent's own output store reports accepted
  results per unit cost.

## When does a structural boundary against untrusted content hold, and at what utility cost?

- Topic: [Security and trust](../TOPICS.md#security-and-trust),
  [Orchestration](../TOPICS.md#orchestration)
- Status: open.
- Evidence: the [boundaries synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md).
  The [execution sandbox synthesis](../syntheses/what-execution-sandboxes-isolate.md)
  offers partial evidence about coverage across execution paths, not independent
  adversarial or utility measurements.
  Recognition-based defenses
  [failed under adaptive attack](../library/security-and-trust/nasr-2025-attacker-moves-second.md#twelve-defenses-were-bypassed-by-adaptive-attacks-most-above-90).
  Plan-first designs stopped fixed attacks
  ([CaMeL](../library/security-and-trust/debenedetti-2025-camel.md#camel-stopped-agentdojos-injection-attacks-within-its-threat-model),
  [multi-CaMeL](../library/security-and-trust/peters-gill-2026-multi-camel.md#multi-camel-had-no-successful-attacks-on-multiagentdojo))
  but were not attacked adaptively, and leave
  [branch steering](../library/security-and-trust/foerster-2026-camel-computer-use.md#untrusted-data-steered-execution-among-planned-branches).
  For agents gaming their own checks, an
  [escalation tool with a policy](../library/security-and-trust/gomez-2026-escalation-channels.md#an-escalation-tool-plus-a-policy-cut-hacking-from-236-to-53)
  reduced hacking on defective contest problems.
- Evidence needed: an adaptive red-team of a plan-first design within its
  threat model; a coding-agent evaluation on real repositories that injects
  instructions through issues, dependencies or files, reporting attack
  success, task success and cost per accepted change; branch-steering rates
  for coding tasks; escalation uptake and misuse with several agents.
- Reopen if: a scoped answer is recorded and an adaptive attack, a
  non-tree topology or a new model family changes the attack-success or
  utility trade-off.

## Should the structure of agent work be held in code, written by the model, or evolved?

- Topic: [Orchestration](../TOPICS.md#orchestration),
  [Cost and models](../TOPICS.md#cost-and-models).
- Status: open.
- Evidence: the [orchestration structure synthesis](../syntheses/orchestration-structure.md#best-supported-answer).
  With mid-size models, structure held in an executor was kept and helped
  more than a plan given as context, but the models chose planning modes no
  better than a fixed preference. Per-query generated workflows beat fixed
  ones with strong models and lost with a weak one, without a described
  held-out split. Evolved harnesses gained on the tasks used to select them
  and lost much of that performance when evolution moved to another task
  type. Newer harness-search methods mostly report on the tasks they
  searched; frozen harnesses transferred unevenly in a few held-out tests, and one
  evolving agent could not foresee its own regressions. All results are
  benchmark scores; none counts accepted changes.
- Evidence needed: on held-out repository tasks, a comparison of a fixed
  code-held workflow, a model-written per-task workflow and an evolved
  workflow, with the same models and acceptance criteria, counting all
  attempts, cost and human review; and a test of whether rules an evolving
  harness promotes from one task type harm others.
- Reopen if: a model-written or evolved workflow beats a fixed one on
  held-out professional tasks at equal or lower cost per accepted change.

## How often do parallel coding agents produce changes that pass alone but fail together before review, and what information prevents it?

- Topic: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Verification](../TOPICS.md#verification)
- Status: open.
- Evidence: [synthesis](../syntheses/what-keeps-parallel-agent-work-correct-when-merged.md).
  Constructed interface changes on real Django helpers failed together in 105
  of 108 runs, against 1 of 834 runs mined from reviewed pull-request pairs
  ([Xia et al.](../library/xia-2026-passes-alone-fails-together.md#constructed-interface-changes-on-real-django-helpers-caused-interference-in-97-of-runs));
  a message describing the completed change recovered 82% of the constructed
  runs ([Xia et al.](../library/xia-2026-passes-alone-fails-together.md#a-message-describing-the-completed-change-recovered-82-of-constructed-runs)),
  and exact contract changes given up front recovered a breaking change that
  a vague warning did not
  ([Muku](../library/muku-2026-np-bench-coordination-planner.md#given-exact-contract-changes-up-front-live-agents-integrated-a-breaking-change-that-both-baselines-missed)).
  Disjoint authored files did not prevent 47.3% of sampled textual conflicts
  ([Subramanian et al.](../library/subramanian-2026-mergegym-lineage.md#nearly-half-of-textual-conflicts-occurred-between-pull-requests-with-disjoint-authored-files)).
  An [Advance summary](../library/advance/execution/parallel-merging.md#clean-text-merges-do-not-establish-a-working-integration)
  reports Brun's human-team baseline: its claim that a third of clean merges
  broke builds or tests cannot be derived from its breakdown.
  No source measures the rate in parallel agent work before review.
- Evidence needed: execution records of parallel agents captured before
  review, with the combined result built and tested; messages written by the
  agents during work rather than supplied after it; and the cost of all
  attempts and checks per accepted change.
- Reopen if: not applicable while open. Revisit when a study reports the
  pass-alone, fail-together rate on unreviewed parallel agent work with the
  combined result built and tested, or compares agent-written messages with
  supplied ones on the same tasks.

## When does trying a cheaper model first, or showing the agent its budget, lower cost per accepted change?

- Topic: [Cost and models](../TOPICS.md#cost-and-models),
  [Orchestration](../TOPICS.md#orchestration)
- Status: open.
- Evidence: [synthesis](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md).
  A simulated small-model-first cascade cut GPU-hours by 16.4% at the large
  model's resolve rate, escalating on what appear to be the grading tests
  ([Zhou et al.](../library/zhou-2026-timeout-cascades.md#a-small-model-first-cascade-cut-gpu-hours-by-164-at-the-large-models-resolve-rate));
  a router reading a cheap model's first turns beat issue-only routers on
  held-out SWE-bench Verified but not on unseen repositories for one pair
  ([Son et al.](../library/son-2026-swe-router.md#on-repository-disjoint-swe-smith-tests-the-gain-did-not-hold-for-one-pair));
  a budget signal in context raised resolved tasks at similar cost in one
  coding check without reported repeats
  ([Liu et al.](../library/liu-2025-budget-aware-tool-use.md#in-one-coding-check-the-budget-signal-raised-resolved-tasks-at-similar-cost)).
  In billed runs, tool-output reduction weakly predicted cost change, which
  the authors attribute to changed trajectories
  ([Weinberger and Hozez](../library/weinberger-2026-token-reduction-not-cost-reduction.md#the-most-aggressive-compression-cut-tool-output-38-and-raised-billed-cost-68)).
- Evidence needed: live (not simulated) cascades or routers with an
  escalation signal available before acceptance, repeated runs, billed cost
  in the unit that binds, all attempts counted, and accepted changes
  defined by review or merge rather than benchmark tests.
- Reopen if: not applicable while open. Revisit when a live cascade or
  router reports billed cost per accepted change with repeated runs, or
  when a budget signal is tested on coding tasks with repeated runs and
  review.

## Once a correction becomes a standing rule, how is it kept followed, current and retired?

- Topic: [Decision governance](../TOPICS.md#decision-governance),
  [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification).
- Status: open.
- Evidence: the [rule lifecycle synthesis](../syntheses/rule-lifecycle.md#best-supported-answer).
  Measurable context-file instructions were mostly followed always or never
  in real commits. Learned rules checked at run time or injected when their
  trigger fired were followed more than rules or corrections given as text,
  in simulated-user and non-coding benchmarks. Stale paths changed agent
  behaviour without changing test outcomes, and agents never repaired them.
  In one personal harness, rule text kept growing and most replayed past
  failures no longer occurred on a current model. Developers reviewing
  proposed memories did better than automatic memory in one short study.
- Evidence needed: on repository tasks over months and model upgrades, the
  same rules compared as text, triggered injection and checks at matched
  cost; a tested retirement step that replays a rule's trigger without it;
  semantic staleness, not only paths; counts of accepted changes and human
  review time.
- Reopen if: a rule kept only as text is followed as reliably as a checked
  one on coding tasks, or a retirement method removes rules without
  regressions.

## Does narrowing operator approval to a few classes preserve oversight quality, or does familiarity erode it?

- Topic: [Human supervision](../TOPICS.md#human-supervision),
  [Decision governance](../TOPICS.md#decision-governance)
- Status: open.
- Evidence: Concord reserved six decision classes for the operator and made
  per-item coordinator approval optional
  ([approval boundary](../experiences/concord-approval-boundary.md#example-investigation-and-coordination-do-not-substitute-for-approval));
  no decision-quality measure exists. Repeated dialogs reduced responses to a
  changed instruction in one experiment
  ([Bravo-Lillo et al.](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md#repeated-control-dialogs-reduced-responses-to-a-changed-instruction)).
  In a simulated agent study, user-authored policies cut prompts but blocked
  less overreach and did not reliably cut intervention time
  ([Yan](../library/human-supervision/yan-2026-permission-policies.md#user-authored-policies-blocked-less-simulated-overreach)).
  Experience did not remove observed complacency
  ([Parasuraman and Manzey](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md#experience-and-ordinary-practice-did-not-eliminate-observed-complacency)).
  In a [survey](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand),
  101 of 203 coding-agent users reported reduced workload and rated at least
  five of ten supervision activities very or extremely mentally demanding;
  these are self-reports, and the survey did not measure approval-class quality.
  None of these studies tests coding-agent approval classes. The
  [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#open-questions)
  leaves this question open and
  [notes](../syntheses/what-the-harness-evolution-selected-for.md#where-research-challenges-it)
  that six reserved classes do not guarantee careful review of each prompt.
- Evidence needed: observed coding-agent decisions under per-action approval,
  policy rules and reserved classes, counting missed and unnecessary
  approvals, review depth and operator time.
- Reopen if: a study measures review quality for a small set of recurring
  approvals in coding work.

## After a refusal or failed gate, how often does the documented recovery path work without the failed component?

- Topic: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)
- Status: open.
- Evidence: Advance recovery could hang querying the workflow it needed to
  recover ([workflow store](../experiences/advance-workflow-store.md#example-recovery-queried-the-workflow-it-needed-to-recover)).
  The [recovery lesson](../lessons/recover-after-refusal.md#observations-and-explanation)
  collects cases where a refusal or guard trapped the next operation. Rae et
  al. describe rules that left no compliant way to complete a task
  ([no compliant path](../library/rae-2018-safety-clutter.md#rules-can-leave-no-compliant-way-to-complete-a-task)).
  These are cases, not a rate. The
  [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#open-questions)
  also lists it as open and
  [names](../syntheses/what-the-harness-evolution-selected-for.md#scope-and-currency)
  measurements of recovery after refusals as a revisit trigger.
- Evidence needed: a count of refusals and failed gates in real runs, and of
  how each was recovered: by the documented route, by manual repair or not
  at all.
- Reopen if: recovery routes are shown to run independently of the guarded
  component in practice.

## When does a seam in an agent system cost more than it returns?

- Topic: [The landscape](../TOPICS.md#the-landscape),
  [Cost and models](../TOPICS.md#cost-and-models),
  [Orchestration](../TOPICS.md#orchestration).
- Status: open.
- Evidence: the [ship together or separate](../patterns/capability-design.md#ship-together-or-separate)
  proposal. The [integration boundaries synthesis](../syntheses/choosing-integration-boundaries.md)
  offers partial evidence from service cases and an unequal whole-harness comparison,
  not a controlled agent-seam comparison. Vendors say models do best with
  [the tools they were trained on](../library/the-landscape/openai-2026-codex-prompting-guide.md#openai-says-the-model-performs-best-with-the-tools-it-was-trained-on),
  but publish no comparison. Edit-format benchmarks
  [disagree on the best format](../library/the-landscape/foxabbott-2026-ast-edits.md#hashline-variants-gave-no-consistent-improvement-over-their-plain-formats).
  One whole-harness comparison
  [favored a minimal parent over its integrated fork](../library/the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork)
  under unequal settings. Service case reports
  ([Segment](../library/integration-seams/noonan-2018-goodbye-microservices.md#per-destination-services-raised-operating-cost-with-each-one-added),
  [Prime Video](../library/integration-seams/kolny-2023-prime-video-monitoring.md#consolidating-the-distributed-pipeline-cut-its-infrastructure-cost-by-over-90))
  concern conventional services, not agents.
- Evidence needed: one agent system run with and without a given seam (a
  separate tool server, subagent, extension package or credential proxy)
  under the same acceptance criteria, reporting accepted changes, tokens,
  latency, failures attributed to each side and maintenance effort across at
  least one harness or model upgrade.
- Reopen if: a scoped answer is recorded and a new model family, harness
  release or protocol changes the cost of crossing the seam.

## Does agent-assisted learning persist beyond an immediate quiz?

- Topic: [Human supervision](../TOPICS.md#human-supervision).
- Status: open.
- Evidence: [Shen and Tamkin](../library/human-supervision/shen-tamkin-2026-skill-formation.md#ai-assistance-lowered-immediate-quiz-scores-on-one-unfamiliar-library-task) found a lower immediate quiz score after assisted work on one unfamiliar library; they did not measure delayed retention.
- Evidence needed: delayed unaided retention and transfer tests across tasks and coding experience, with matched assistance conditions.
- Reopen if: models, tasks or experience levels change a scoped result.

## Do agent adoption metrics track independently accepted releases?

- Topic: [Adoption](../TOPICS.md#adoption), [Verification](../TOPICS.md#verification).
- Status: open.
- Evidence: [Ramp](../library/adoption/orosz-2026-ramp-ai-transformation.md#ramp-reports-wide-agent-adoption-while-product-releases-stayed-flat) reports rising code volume but flat releases; [Wu and Shihipar](../library/verification/wu-shihipar-2026-claude-code-fireside.md#anthropic-reports-claude-tag-lands-65-of-its-claude-code-product-teams-prs) report one team's PR share without independent audit. [Galster et al.](../library/adoption/galster-2026-harness-engineering-configuration.md#study-setup) measure configuration presence, not use.
- Evidence needed: longitudinal, independently audited releases, quality and all-attempt cost alongside comparable adoption and PR measures.
- Reopen if: teams, release practices or acceptance standards change.

## How is an agent-maintained wiki kept accurate as code changes?

- Topic: [Information organization](../TOPICS.md#information-organization), [Context](../TOPICS.md#context).
- Status: open.
- Evidence: [Cochran](../library/cochran-2026-progressive-disclosure-wiki.md#evaluation-setup) tested answers against a frozen wiki, not its maintenance. In a different setting, [Mehtiyev et al.](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#agents-worked-around-stale-lines-but-none-repaired-the-file) observed agents working around stale instructions without repairing them. [Operator Memory](../library/context/liao-2026-agents-need-documentation.md#operator-asks-the-agent-to-consult-and-update-documents-but-does-not-check-that-it-did) instructs the working agent to rewrite changed facts but, in the four adapters we checked, does not check that it did; its author [reports steering agents by hand](../library/context/liao-2026-agents-need-documentation.md#liao-claims-agents-keep-documents-fresh-but-reports-steering-them-by-hand) and gives no drift rate. Wiki accuracy differs from the [standing-rule lifecycle](#once-a-correction-becomes-a-standing-rule-how-is-it-kept-followed-current-and-retired).
- Evidence needed: longitudinal code and wiki changes, with and without an instruction to maintain the wiki; independently assessed drift and corrections, and maintenance cost per accepted answer.
- Reopen if: the update mechanism, codebase or acceptance criteria change.

## How often do tool results disagree with effects in real runs?

- Topic: [Verification](../TOPICS.md#verification), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).
- Status: open.
- Evidence: [MCP's error contract](../library/mcp-2026-07-28.md#error-channels-and-additional-input-results-have-different-meanings) does not establish write effects. In [Charcoal's mock-provider hook test](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn), a veto prevented actions while the process still exited zero. This controlled test is not a field rate.
- Evidence needed: real-run observations comparing each reported result with independently checked effects, by channel and timing, including delayed effects and unknowns.
- Reopen if: implementations, channels or effect timing change.
