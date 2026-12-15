# Charcoal research intake

Supplied [public repository](https://github.com/Sharper-Flow/charcoal), checked
2026-12-14 at [this revision](https://github.com/Sharper-Flow/charcoal/commit/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905).
The batch covers every document in its published research directory: 18 chapters,
the reading guide and source register, and three standalone reports. The
[Atlas guide](../library/charcoal/README.md) groups the records by question.
The intake uses the published versions rather than superseded drafts, product
rules or implementation notes. This was a supplied collection, not a new
literature search. Charcoal does not supply a systematic search protocol.

## Knowledge changes

The batch adds evidence on what survives compression and what a passing test
means. In one model-judged study of 44 Claude Code sessions,
[compaction summaries dropped process constraints](../library/charcoal/16-session-compaction.md#summaries-lost-process-constraints-more-often-than-feature-requirements)
more often than feature requirements. [Test provenance mattered](../library/charcoal/03-greenfield-context.md#revealing-reliable-tests-helped-one-library-benchmark)
in one reviewer-reported repair experiment.
[Feedback and acceptance](../syntheses/feedback-and-acceptance.md) separates
repair from proof and adds evidence to the [open verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated).
The existing glossary distinguishes the harness, independent verification and
an accepted result; no new definition is needed.

The [197 register entries](../library/charcoal/sources.md#reference-leads-from-charcoal)
are cited leads, not a count of vetted studies. The initial intake checked
Charcoal’s reports. The follow-up below tracks the originals Atlas separately
read or already holds. Repeated reports of a result are not replications.

## Original-source follow-up

The follow-up prioritizes claims that change a recommendation about when to
ask, what to preserve, or what counts as proof. Each record names the sections
or tables Atlas checked, the conditions tested, and what the result cannot
establish. Atlas did not rerun these experiments. The other register leads are
deferred; their presence in the register does not verify a claim.

### Original records added

- [ReqClarifyBench](../library/chen-2026-reqclarifybench.md) — checked the
  draft and clarification comparisons; used the paper’s prose, not the
  figure cells, for the harness result.
- [Ambig-SWE](../library/vijayvargiya-2026-ambig-swe.md) — checked missed
  clarification and the prose-reported interaction results; the fraction of
  full-information performance is not a percentage-point gain.
- [SWE-Clar](../library/li-2026-swe-clar.md) — checked benchmark pass rates
  and the clarify-before-coding comparison; simulated clients did not accept
  the work on behalf of the original clients.
- [Investigating Test Overfitting on SWE-bench](../library/ahmed-2026-test-overfitting.md)
  — checked hidden failures among generated-test passes, not among all tasks.
- [NL2Repo-Bench](../library/ding-2026-nl2repo-bench.md) — checked the
  one-model comparison where agents saw the suite used for scoring.
- [Type-Error Ablation and AI Coding Agents](../library/krishnamurthi-2026-type-error-ablation.md)
  — checked the seeded repair comparison and its limits.
- [Language-server feedback](../library/barber-2026-language-server-feedback.md)
  — checked the practitioner’s submission-gate experiment in the pinned report.
- [Pyrefly feedback report](../library/nilsen-2026-pyrefly-feedback.md)
  — checked the reported behavior; the source does not consistently attribute
  its numerical improvement to a benchmark.
- [ExecCritic](../library/tao-2026-execcritic.md) — checked the fixed repair
  agent’s results with different sources of tests.
- [Generative Compilation](../library/mundler-sasahara-2026-generative-compilation.md)
  — checked functionality and compiler errors separately in the full-text mirror.
- [Benchmarks Are Surprisingly Compaction-Friendly](../library/salle-2026-compaction.md)
  — checked benchmark runs and the separate assessment of SWE-chat summaries.
- [Governance Decay](../library/chen-2026-governance-decay.md) — checked the
  synthetic policy-retention comparisons; no real-world violation rate follows.
- [Are Harnesses Worth the Cost?](../library/jain-2026-harness-cost.md) —
  checked the original acceptance criterion and API-equivalent cost estimates.
- [Specify First, Code Later](../library/sacouto-2026-spec-driven-coding.md) —
  checked the publisher PDF, including the single-call baseline and the
  difference between weighted scores and full passes.
- [Guardrails Beat Guidance](../library/zhang-2026-agent-rules.md) — checked
  the distinct samples used for the rule-set comparison and individual ablations.

### Existing original records reused

- [Evaluating AGENTS.md](../library/gloaguen-2026-evaluating-agents-md.md),
  [Context Rot](../library/hong-2025-context-rot.md),
  [CAFE(S)](../library/houck-2026-cafes-context-quality.md) and
  [Meta’s context-file report](../library/ganeriwal-2026-meta-precomputed-context-files.md)
  — the Charcoal chapters summarize these sources; they do not add another run.
- [Agent Skills specification](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions)
  — already curated; the register citation is not a second review.

The [feedback and acceptance synthesis](../syntheses/feedback-and-acceptance.md)
links the checked comparisons. [Who checks and escalates?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open: the studies do not isolate check ownership, feedback timing and
human review cost in the same design. No glossary change is needed.

## Dispositions for the supplied Charcoal documents

- [Charcoal’s guide to agentic coding context](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md) — curated: [Choose what the agent must know before a decision](../library/charcoal/README.md#choose-what-the-agent-must-know-before-a-decision)
- [Task briefs: name the outcome and its proof](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md) — curated: [Binding interfaces helped on SWE-bench Pro](../library/charcoal/01-task-briefs.md#binding-interfaces-helped-on-swe-bench-pro)
- [Communicating with agents: outcomes, proof and what agents may not ask](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md) — curated: [Request evidence of the full behavior](../library/charcoal/02-communicating-with-agents.md#request-evidence-of-the-full-behavior)
- [Greenfield context: what to specify before the first slice](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/03-greenfield-context.md) — curated: [Start with users and proof of completion](../library/charcoal/03-greenfield-context.md#start-with-users-and-proof-of-completion)
- [Foundation order: settle constraints before they invalidate work](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/04-foundation-order.md) — curated: [Order decisions by dependency](../library/charcoal/04-foundation-order.md#order-decisions-by-dependency)
- [Repository structure: make the root a map, not a manual](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md) — curated: [Put mandatory constraints in mechanisms and a map at the root](../library/charcoal/05-repository-structure.md#put-mandatory-constraints-in-mechanisms-and-a-map-at-the-root)
- [Architecture documentation: explain where to change and what must remain true](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md) — curated: [Connect architecture invariants to owners and checks](../library/charcoal/06-architecture-documentation.md#connect-architecture-invariants-to-owners-and-checks)
- [Planning decisions: who owns the unanswered questions](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/07-planning-decisions.md) — curated: [Investigate facts but ask about preferences](../library/charcoal/07-planning-decisions.md#investigate-facts-but-ask-about-preferences)
- [Research and elicitation: carry answers into the specification](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md) — curated: [Investigate facts and ask about consequential unknowns](../library/charcoal/08-research-and-elicitation-loops.md#investigate-facts-and-ask-about-consequential-unknowns)
- [Agent rules: what deserves standing attention](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md) — curated: [One negative constraint stood out in one configuration](../library/charcoal/09-agent-rules.md#one-negative-constraint-stood-out-in-one-configuration)
- [Agent tooling: selection, feedback and the cost of exposure](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md) — curated: [The same model can perform differently across harnesses](../library/charcoal/10-agent-tooling.md#the-same-model-can-perform-differently-across-harnesses)
- [Elicitation methods: turn an interview into checkable obligations](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md) — curated: [Separate interviewing from specification writing](../library/charcoal/11-elicitation-methods.md#separate-interviewing-from-specification-writing)
- [Constraints by role: design choices and local obligations](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md) — curated: [Planners need measurable scenarios and ownership boundaries](../library/charcoal/12-constraints-by-role.md#planners-need-measurable-scenarios-and-ownership-boundaries)
- [Static checks: when diagnostic feedback helps](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/13-static-checks.md) — curated: [Separate edit feedback from completion checks](../library/charcoal/13-static-checks.md#separate-edit-feedback-from-completion-checks)
- [Plans versus durable docs: keep knowledge with a continuing use](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/14-plans-versus-durable-docs.md) — curated: [Promote lasting knowledge, not execution mechanics](../library/charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics)
- [Test strategy: separate implementation feedback from acceptance](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md) — curated: [Separate ownership of acceptance from implementation](../library/charcoal/15-test-strategy.md#separate-ownership-of-acceptance-from-implementation)
- [Session compaction: preserve decisions that cannot be recovered](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/16-session-compaction.md) — curated: [Summaries lost process constraints more often than feature requirements](../library/charcoal/16-session-compaction.md#summaries-lost-process-constraints-more-often-than-feature-requirements)
- [Context quality: judge what an agent receives](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md) — curated: [Five properties are review prompts, not a score](../library/charcoal/17-context-quality-cafes.md#five-properties-are-review-prompts-not-a-score)
- [Multi-agent failures: distinguish handoff loss, stopping and bad verification](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md) — curated: [A taxonomy describes the traces used to build it](../library/charcoal/18-multi-agent-failures.md#a-taxonomy-describes-the-traces-used-to-build-it)
- [Charcoal’s source register and verification limits](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md) — curated: [Reading a source is not reproducing a result](../library/charcoal/sources.md#reading-a-source-is-not-reproducing-a-result)
- [Charcoal’s tool surface: server payload versus loaded context](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md) — curated: [The engine did not require a tool per operation](../library/charcoal/charcoal-tool-surface.md#the-engine-did-not-require-a-tool-per-operation)
- [How a cited finding can miss the decision it should inform](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md) — curated: [Choosing a transport left a second question open](../library/charcoal/concern-and-evidence-linkage.md#choosing-a-transport-left-a-second-question-open)
- [OpenCode 2.4.1: what a before-tool hook actually stopped](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md) — curated: [A veto stopped the action but not the turn](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn)
