# Context

[Subject map](../TOPICS.md#context) — What should an agent know, and when is that context correct?

Start with the [comparison of repository context files](../syntheses/do-repository-context-files-help-coding-agents.md). The [research question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost) asks when such files improve accepted results per unit cost; the answer remains under investigation.

For peak context versus cost per accepted change, see the [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md).

Terms: [Context](../concepts/glossary.md#context) · [Context quality](../concepts/glossary.md#context-quality) · [Context file](../concepts/glossary.md#context-file) · [Compaction](../concepts/glossary.md#compaction) · [Working state](../concepts/glossary.md#working-state) · [Context rot](../concepts/glossary.md#context-rot) · [Lost in the middle](../concepts/glossary.md#lost-in-the-middle) · [Context failure modes](../concepts/glossary.md#context-failure-modes) · [Context reset](../concepts/glossary.md#context-reset) · [Peak request context](../concepts/glossary.md#peak-request-context) · [Constraint survival](../concepts/glossary.md#constraint-survival)

## What should reach an agent?

- The [agentic development lifecycle](../patterns/agentic-development-lifecycle.md) proposes separating active planning from current product knowledge; its effect on stale-context errors is untested.
- For reviewers, compare [prompt context](../library/code-review/kumar-2026-swe-prbench.md), [repository exploration](../library/code-review/zhang-2026-aacr-bench.md) and [implementation history](../library/code-review/luo-2026-trajectory-informed-review.md). The [review synthesis](../syntheses/review-placement.md#what-information-helps-a-reviewer) separates coverage from precision.
- Osmani proposes [auditing instruction files](../library/context/osmani-2026-audit-your-agent-files.md) as models and repositories change and [documenting constraints absent from brownfield code](../library/context/osmani-2026-brownfield-agentic-engineering.md).

- [Communicate outcomes, proof and boundaries](../library/charcoal/02-communicating-with-agents.md)
- [Make the repository root a map](../library/charcoal/05-repository-structure.md)
- [Document where to change and what must remain true](../library/charcoal/06-architecture-documentation.md)
- Concord's [architecture reference proposal](../library/concord/architecture-docs-model.md#architecture-reference-describes-the-delivered-system) keeps system boundaries and rationale findable; agent reliance and retrieval cost were not measured.
- [Select rules for standing attention](../library/charcoal/09-agent-rules.md)
- [Guardrails Beat Guidance](../library/zhang-2026-agent-rules.md) compares rule sets and individual rules in one screened Python benchmark.
- A stale line in an instruction file was followed when the task led through it, and never otherwise ([stale instruction files](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#a-stale-line-was-followed-when-the-task-led-through-it-and-never-when-it-did-not)). Short rules injected when their trigger fired reached 95% against 55% for naive retrieval, outside coding ([Decision Context](../library/decision-governance/vahdat-2026-decision-context.md#compiled-rules-injected-at-the-decision-point-reached-95-against-55-for-naive-retrieval)). Developers who reviewed and scoped what the agent remembered scored higher than automatic memory in one short study ([MemoSync](../library/decision-governance/zhang-2026-memosync.md#reviewed-scoped-memory-scored-higher-than-automatic-memory-or-a-shared-file)).
- Who repairs a stale instruction after a workaround? [Separate recovery from instruction repair](../patterns/repair-stale-instructions.md) proposes an authorized correction and verification route; the procedure is untested.
- [Wu and Shihipar](../library/verification/wu-shihipar-2026-claude-code-fireside.md) describe model-specific prompt changes and evaluations, without comparative data for those changes.
- Synthesis: [Which agent rules help?](../syntheses/which-agent-rules-help.md) Proposal: [design repository agent instructions](../patterns/designing-agents-md.md#worked-example).
- For an agent improving a harness, raw execution traces of earlier attempts outweighed scores or model-written summaries in [Meta-Harness](../library/orchestration/lee-2026-meta-harness.md#raw-execution-traces-mattered-more-than-scores-or-summaries-for-the-proposer) (median accuracy 50.0 against 34.6 and 34.9, one domain, search-set numbers).
- Synthesis: [rule text and enforcement](../syntheses/rule-text-and-enforcement.md) compares written guidance with escalation and tool-call prevention; the [comparison remains open](../questions/questions.md#when-does-enforcing-a-rule-prevent-more-violations-than-stating-it).
- [Separate plans from durable documentation](../library/charcoal/14-plans-versus-durable-docs.md)
- [Charcoal's guide to coding context](../library/charcoal/README.md)
- [When a cited finding misses the decision](../library/charcoal/concern-and-evidence-linkage.md)
- Untagged intent clauses threaten both coverage and context efficiency, argues an Advance [elicitation proposal](../experiences/advance-intent-contract-elicitation.md) that suggests scoped records; the combined workflow was not evaluated. A [source read of Charcoal](../library/advance/intent/advance-intent-charcoal.md) describes concern dispositions and question ordering without running the system.
- How to deliver complete mandatory constraints, and how to expire knowledge without assuming erasure from active context, are among the questions in Advance's [foundational-question crosswalk](../experiences/advance-questions.md#foundational-questions-crosswalk), which records design history rather than validated answers.

## Where does longer context stop helping?

- Synthesis: [length, position and surrounding material](../syntheses/long-input-position-and-length.md) distinguishes their effects and proposes a matched test.
- [Lost in the Middle](../library/liu-2024-lost-in-the-middle.md) reports lower performance when relevant information sits in the middle of a long input.
- [Context Rot](../library/hong-2025-context-rot.md) reports uneven degradation as input length grows, but no notable needle-position effect on one task.
- [The State of Context Engineering](../library/breunig-2026-state-of-context-engineering.md) proposes context failure modes and hypothesizes context inertia in long-running agents.
- [Attention Tax, Handoff Tax](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md) measured per-step failure rising steeply with context on one synthetic ledger task, and a flat arithmetic curve in a padded pilot.
- [LLMs Get Lost In Multi-Turn Conversation](../library/intent/laban-2025-lost-in-multi-turn-conversation.md): requirements spread over turns degraded results more than the same text in one turn.
- Instruction-count effects in synthetic tests do not establish a universal file-size limit. A [transfer screen](../library/advance/governance/transfer-screen.md) contrasts them with a coding study of file length, read through summaries.
- [IFScale](../library/jaroslawicz-2025-ifscale.md#keyword-inclusion-declined-at-high-instruction-counts-in-report-generation) measured exact-word inclusion in synthetic business reports, not repository performance or coding-rule adherence.

## How should context be judged and loaded?

- [CAFE(S) context quality](../library/houck-2026-cafes-context-quality.md) and [Charcoal's discussion](../library/charcoal/17-context-quality-cafes.md)
- [AX session scoring](../library/fu-2026-agent-experience-context-health.md#naturalistic-ratings-depended-on-the-scoring-configuration-and-incomplete-transcripts) operationalizes four CAFE dimensions, but ratings depend on configuration and partial transcripts; security is excluded.
- [Meta's precomputed context files](../library/ganeriwal-2026-meta-precomputed-context-files.md)
- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md)
- [Khatri's small ablation](../library/khatri-2026-context-ablation.md#context-strategy-did-not-significantly-change-gold-test-pass-rates-in-a-small-sample) found no significant pass-rate difference among three context strategies; the study was underpowered to establish equivalence.
- [Dillon and Varanasi](../library/dillon-2026-context-augmented-code-generation.md#a-higher-merge-ready-count-lowered-reported-api-cost-per-merge-ready-task) report API cost per reviewer-rated merge-ready task on eight tasks; the workflows differ in several respects and no actual merges were measured.
- For maintenance beyond a frozen corpus, see the [agent-maintained wiki question](../questions/questions.md#how-is-an-agent-maintained-wiki-kept-accurate-as-code-changes).
- Measurable context-file instructions were mostly followed always or never in real commits ([context-file adherence](../library/decision-governance/voria-2026-context-file-adherence.md#instructions-were-mostly-followed-always-or-never)). In one personal harness, total rule text kept growing after the always-loaded file was capped ([lessons outliving failures](../library/decision-governance/aliabadi-2026-lessons-outlive-failures.md#total-rule-text-kept-growing-after-the-always-loaded-file-was-capped)).
- [Tool server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- Vendor guidance: Anthropic's [code execution with MCP](../library/orchestration/anthropic-2025-code-execution-with-mcp.md) proposes loading tool definitions on demand and keeping intermediate data out of context, with an illustrative, unmeasured example.
- Source reading: [OpenCode v2.5.1 tool placement and compaction](../library/opencode-v2-5-1-source.md).
- Source study: of [eleven harnesses at July 2026 pins](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md), none retrieves code by embeddings, 8 of the 9 with skills load skill bodies on demand and seven compact at a threshold; it read code and measured no outcome.
- Lesson: [judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md).
- [Token Reduction Is Not Cost Reduction](../library/weinberger-2026-token-reduction-not-cost-reduction.md) reports that in billed Claude Code runs, cutting tool output 38% raised cost 6.8%, because cache traffic dominated the bill and trajectories changed.
- [Zandl's add-on test](../library/zandl-2026-claude-code-add-ons.md#an-installed-tool-server-was-never-called-but-lengthened-every-session): an installed tool server for large outputs was never called in twelve runs but added about 14,500 tokens to each session. [JetBrains's RTK test](../library/shiryaev-2026-rtk-claude-code.md#rtk-did-not-lower-cost-at-either-effort-level) found that under a fifth of tool output passed through the shell commands being shortened.
- Vendor rationale: [why OpenCode lets models script tool calls](../library/opencode-2-0-announcement.md#let-models-compose-tools-without-loading-every-schema) and [why the compaction buffer can scale with the model window](../library/opencode-v1-migration-guide.md#a-compaction-buffer-set-as-a-share-of-the-model-window-fits-models-with-different-window-sizes).
- [Skill Retrieval Augmentation](../library/su-2026-skill-retrieval-augmentation.md) separates retrieving, incorporating and applying skills; its abstract reports distractor and execution failures.
- A root context file lowered runtime without lowering total tokens, and correctness was not measured, according to a [context-file review](../library/advance/briefs/context-files.md). The review summarizes studies also cited elsewhere here, not independent replications.
- Context fitness is broader than brevity. The [CAFE(S) review](../library/advance/retrieval/cafes-review.md) describes a conceptual lens, not a validated score; a [context-quality review](../library/advance/retrieval/context-quality.md) applies it to argue that smaller context must stay sufficient and faithful, an interpretation rather than an experiment.
- Delivering a rule, scoping it correctly and obeying it are separate questions. See the comparison of [rule-loading formats](../library/advance/governance/schema-precedents.md), the distinction between [scope, delivery and obedience](../library/advance/governance/constraint-delivery.md), and an [unrun evaluation](../library/advance/briefs/seeded-constraint-evaluation.md) designed to measure them.
- Static index paths do not measure agent lookup: a [static index demonstration](../library/advance/retrieval/static-organization.md) estimates reading paths in one snapshot. A separate [unrun pilot design](../experiences/advance-retrieval-organization-and-code-map.md#example-a-pilot-design-not-a-pilot-result) proposes measuring retrieval and estimates its token cost.
- Peak context differs from completeness and from total tokens, a distinction drawn in [Advance's agreement history](../experiences/advance-agreements.md#example-context-cost-and-elicitation). A proposed [context budget](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness) compares configurations by estimated tokens, not accepted outcomes, and Advance's [context-selection hypotheses](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers) remain unvalidated.
- Concord report: [Instruction effectiveness review](../library/concord/instruction-effectiveness.md) separates external evidence from untested local instruction hypotheses.
- Standing instructions per role: first-hand cases of [Advance's instruction budgets](../experiences/advance-instruction-budget.md) and [Concord's helper standing context](../experiences/concord-standing-load.md) report size cuts, not task outcomes.
- Concord report: [Code Mode discovery benchmark](../library/concord/code-mode-benchmark.md) compares scripted request bytes, not model reliability or billing.

## Can retrieval find enough context?

- Agents sometimes never open a benchmark-relevant file, and retrieval recall is a separate outcome from downstream correctness, according to a secondary [retrieval survey](../library/advance/briefs/retrieval-errors.md).
- No retrieval family wins across tasks in a [graph retrieval review](../library/advance/retrieval/graph-retrieval.md) based mostly on summaries. In a [small graph-search comparison](../library/advance/briefs/decision-ready-evidence.md), a graph was not cheaper than disciplined search; the comparison measured exploration cost, not accepted edits.
- A [code-map measurement](../library/advance/retrieval/code-map-measurement.md) found output and resolution limits on three symbols in one repository, without agent tasks.

## Does experience from earlier tasks help?

- [VibeMemBench](../library/fan-2026-vibemembench.md#four-memory-systems-did-not-show-a-gain-over-no-memory-in-twelve-comparisons): four memory systems showed no reliable gain in passing tests over no memory on 111 repository tasks, although each task was chosen because a useful earlier experience existed.
- [TellOnce](../library/decision-governance/zhou-2026-tellonce.md#reusing-earlier-feedback-raised-first-delivery-quality-slightly-on-new-coding-tasks) reports a small first-delivery gain from reused user feedback.
- Practitioner position: [Liao](../library/context/liao-2026-agents-need-documentation.md#liao-argues-that-maintained-documents-should-replace-recalled-snippets) argues that agents should maintain documents instead of recalling snippets. His plugin has [no published outcome evaluation](../library/context/liao-2026-agents-need-documentation.md#operator-has-no-published-outcome-evaluation).
- The [research question](../questions/questions.md#when-does-experience-stored-from-earlier-tasks-improve-a-coding-agents-accepted-results) states what evidence is missing.

## What survives a handoff or compaction?

- What should a handoff carry beyond the next step? [Derive handoffs from the record](../patterns/handoff-from-the-record.md) proposes carrying constraints and evidence identity; its complete mechanism is untested.
- [Freehand's context ablation](../library/the-landscape/zeng-2026-freehand-paper.md#ablations-vary-multiple-controls-and-do-not-isolate-each-cause) compares model-managed transcript editing with threshold compaction; score equivalence was established on one of two benchmarks at the specified margin.
- [Session compaction](../library/charcoal/16-session-compaction.md)
- Practitioner position: Cognition's [Don't Build Multi-Agents](../library/orchestration/cognition-2025-dont-build-multi-agents.md) argues for sharing full agent traces, not just individual messages, without measurements.
- Original studies: [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md) separates score stability from missed constraints; [Governance Decay](../library/chen-2026-governance-decay.md) measures rule survival and behavior in synthetic cases.
- [Agents Cannot Hand Over What They Have Not Yet Understood](../library/liu-2026-agents-cannot-hand-over.md): in synthetic worlds, for two of three models most of the loss through a chain of 300-character notes came from writing each note from the previous note; a note written from the full record regained most of that loss.
- [Inherited Goal Drift](../library/intent/menon-2026-inherited-goal-drift.md): in a trading simulation, models that held their goal alone adopted another model's drift when they continued its trajectory; in a triage simulation most recovered.
- First-hand cases: [instruction budget](../experiences/goost-instruction-budget.md), [truncated report](../experiences/advance-report-truncation.md), [resume context](../experiences/concord-resume-context.md), and [missing screenshot requirement](../experiences/concord-instruction-pilot.md).
- First-hand count: [repeated reads after compaction](../experiences/repeat-reads-after-compaction.md). In 500 review sessions about 30% of direct-read output, by estimated size, repeated lines already read in the same session, and ten sessions held 89% of that. The count does not show lost context, waste or cost.
- Lessons: [preserve executable instructions](../lessons/preserve-executable-instructions.md), [restore working state](../lessons/restore-working-state.md), [write each handoff from the record](../lessons/write-handoffs-from-the-record.md) and [controls accumulate](../lessons/controls-accumulate.md).
- An instruction mirror can keep a permission after its source is superseded. An Advance case of a [stale permission in the instruction mirror](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror) documents the conflicting guidance and a proposed correction, not proof of correction.
- Lesson: [task recovery does not correct stale instructions](../lessons/recovery-does-not-correct-instructions.md).
- [Oh My Pi](../library/oh-my-pi.md) documents project memory and subagent prompt construction; effectiveness is untested.
- [Yuan et al.](../library/yuan-2026-when-to-use-subagents.md#task-dependency-structure-conditions-the-delegation-comparison) compare conditional delegation against one agent across four benchmarks; outcomes vary by model and task, and accepted changes were not measured.
- [Handoff Debt](../library/kc-budathoki-2026-handoff-debt.md): in one benchmark, handoffs carrying context cut a successor's rediscovery work, while raw traces solved more tasks than notes.
- [Snapcompact](../library/boluk-2026-snapcompact.md): in the omp maintainer's extractive QA test, summaries written from a compaction prompt scored far lower answer F1 than history rendered as text images for three of four models; for GPT-5.5, OpenAI's remote compaction scored 0.896 against 0.822 for the image. Unreproduced, and passage questions are not rules or task outcomes.

## Which rules survive compaction?

- [Constraint survival](../concepts/glossary.md#constraint-survival): the [constraints synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md) finds that summaries keep deliverables and lose behavioural rules.
- [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md) and [Governance Decay](../library/chen-2026-governance-decay.md) measure rule loss in compaction; [Omission Constraints Decay](../library/intent/gamage-2026-omission-constraints-decay.md) measures it as a conversation grows without compaction.
- [Facts Without Rules](../library/intent/wang-2026-facts-without-rules.md): handoff summaries kept facts but dropped boundary markers.
- [AI Guardrail Survival under Self-Summarization](../library/intent/kwartler-2026-guardrail-survival-self-summarization.md): a rule kept only as a vague residue often failed to stop the prohibited action.
- [HANDBOOK.md](../library/intent/panavas-2026-handbook-md.md): without compaction, agents under long policy documents usually failed at least one policy criterion.

## Does clearing context help a long-running agent?

The [context resets synthesis](../syntheses/do-context-resets-help-long-running-agents.md) separates combined strategies from reset-only tests; its [research question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over) asks when to reset and what must carry over.

- [Scaling Discovery Requires Forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md) reports a communicating team with resets leading on four optimization tasks, and a same-state test favouring forgetting on one.
- [Fork-and-Flush](../library/cai-2026-fork-and-flush.md) reports fresh-context branches beating single runs on 12 of 13 graded tasks; clearing context alone helped on average but lost on five of 11.
- [Do as I Say, Not as I Do](../library/camassa-2026-instruction-induction-conflict.md) shows contrary examples in chat history overriding an instruction in at least some conditions for every model tested.
- [Evaluating Goal Drift](../library/arike-2025-goal-drift.md) measures drift through actions and through inaction in a simulated trading agent.
- Vendor guidance: [Anthropic on compaction, notes and sub-agents](../library/rajasekaran-2025-effective-context-engineering.md), without measurements.
- [Horthy](../library/intent/horthy-2026-context-engineering.md) describes starting fresh sessions from phase documents; retention and accepted outcomes were not measured.
- [Ball and Slack](../library/the-landscape/ball-slack-2026-local-dev-env-is-dead.md) report relying on automatic compaction instead of managing context manually; they did not measure retention.
- Breunig's reset hypothesis has no independent test here: an Advance [review of the hypothesis](../library/advance/retrieval/context-inertia.md) reads the same talk and discussion, not his cited studies, and finds no validated threshold.


## Adjacent guides

[Information organization](information-organization.md) · [Intent](intent.md) · [State, concurrency and recovery](state-concurrency-and-recovery.md) · [Cost and models](cost-and-models.md)
