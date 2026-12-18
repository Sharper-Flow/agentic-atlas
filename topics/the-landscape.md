# The landscape

[Subject map](../TOPICS.md#the-landscape) — What can existing harnesses, methods and tools teach us?

Start with [Charcoal’s guide to agentic coding context](../library/charcoal/README.md) and its [source register and verification limits](../library/charcoal/sources.md).

Terms: [Harness](../concepts/glossary.md#harness) · [Host](../concepts/glossary.md#host) · [Tool surface](../concepts/glossary.md#tool-surface) · [Capability design](../concepts/glossary.md#capability-design) · [Charcoal](../concepts/glossary.md#charcoal)

## Choose and examine tooling

- [What changes for users between omp and OpenCode V2?](../syntheses/omp-vs-opencode-v2.md) compares tool placement, editing, compaction, delegation and trust boundaries without ranking the harnesses.
- [Audit a SWE-bench submission](../library/swe-bench-2026-mini-gemini-run.md#one-instance-joins-submission-patch-and-recorded-verdict) from one agent trace through the predicted patch to the recorded tests.
- [Public repository survey](../inbox/2026-12-public-repository-landscape.md): what to borrow or test from [peer indexes](../inbox/2026-12-public-repository-landscape.md#priorities-peer-knowledge-collections), [workflows](../inbox/2026-12-public-repository-landscape.md#adjacent-workflow-repositories-and-experience), and [benchmark artifacts](../inbox/2026-12-public-repository-landscape.md#harnesses-traces-and-measurement). Includes uncurated leads and exclusions.
- [Which parts of specification workflows are worth keeping?](../syntheses/what-to-keep-from-spec-workflows.md) compares exercise results with what teams used and retired.
- [Willison](../library/security-and-trust/willison-2026-stateless-mcp.md) reports building tools against stateless MCP; [Ball and Slack](../library/the-landscape/ball-slack-2026-local-dev-env-is-dead.md) describe remote environments and automatic compaction from the vendor's perspective.
- Karpathy reports a [visual scene](../library/the-landscape/karpathy-2026-visual-world.md) that the model struggled to audit and a [US map](../library/the-landscape/karpathy-2026-civilization-map.md) that omitted some states and territories.
- [Agent tooling: selection, feedback and exposure cost](../library/charcoal/10-agent-tooling.md)
- [Charcoal’s tool surface: server payload versus loaded context](../library/charcoal/charcoal-tool-surface.md)
- [OpenCode 2.4.1: what a before-tool hook stopped](../library/charcoal/opencode-v2-tool-hook.md)
- Source reading: [OpenCode v2.5.1 placement, compaction and file edits](../library/opencode-v2-5-1-source.md).
- [What OpenCode learned while redesigning its harness](../syntheses/opencode-team-lessons.md) connects the team's stated reasons to the resulting design.
- Vendor sources: [OpenCode 2.0 announcement](../library/opencode-2-0-announcement.md), [OpenCode Reloaded](../library/opencode-reloaded.md), and [V1 migration guide](../library/opencode-v1-migration-guide.md).
- First-hand case: [OpenCode host tuning across a major upgrade](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
- Lesson: [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md).
- [Why we replaced our harnesses](../syntheses/why-we-replaced-our-harnesses.md) compares selected first-hand cases and their limits.
- [MCP 2026-07-28](../library/mcp-2026-07-28.md) records the revision's tool-definition, schema, ordering and caching changes; it supersedes the [2025-11-25 record](../library/mcp-tools-2025-11-25.md) for the newer revision.
- Product documentation: [Beads](../library/beads.md) (agent issue graph) and [Oh My Pi](../library/oh-my-pi.md) (curated memory and subagent prompts); neither is an evaluation.
- A [source comparison of OpenCode and omp](../library/advance/harness/comparison.md) examines hooks and prompt templates without running either harness. The [omp hook inventory](../library/advance/harness/hooks.md) describes a later version's documented coverage, not a runtime test or process isolation.
- A [Concord source review](../library/advance/harness/concord-review.md) reports mechanisms and their trade-offs; the author did not run Concord or independently validate outcomes.
- A [Pi package audit](../library/advance/harness/package-audit.md) probes extension loading in omp, not task value. The vendor cost and retrieval claims it relays were not independently verified.
- Concord report: [Mechanism hardening](../library/concord/mechanism-hardening.md) compares documented durable-execution and state mechanisms without treating product adoption as proof.
- Concord report: [Code Mode discovery benchmark](../library/concord/code-mode-benchmark.md) measures one host's request bytes for direct and scripted tool calls.
- Specification workflows: [Asana's reported handoffs](../library/li-batra-2026-asana-spec-driven.md#asana-used-persistent-state-and-scripts-for-handoffs) and [one team's retirement of its pipeline](../library/ocallaghan-2026-retiring-spec-pipelines.md#retiring-the-pipeline-retained-intent-and-evidence) are practitioner accounts, not controlled comparisons.
- [OpenSpec's archive incident](../library/openspec-2025-archive-overwrite.md#archiving-concurrent-changes-replaced-earlier-scenarios) reports lost scenarios in a historical commit; current behavior is not established.
- [Vals AI's harness benchmark](../library/vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model) compares pinned stock harnesses on selected tasks; the proprietary report does not establish general engineering outcomes.

## What does a harness add to a request?

- [omp and OpenCode V2](../syntheses/omp-vs-opencode-v2.md#size-cost-and-outcomes): a matched synthetic probe compares first-request proxy tokens; initial size does not establish cost per accepted change.
- [First-request measurements across harnesses](../library/advance/harness/first-requests.md) combine single stub captures with separately constructed requests. The methods are not a controlled comparison; token conversions are estimates, not measured costs or task outcomes.
- The [restricted-tool omp baseline](../library/advance/harness/baseline.md) and [first-hand case](../experiences/advance-harness-baseline.md) report fewer constructed request characters with four tools in an empty project, not provider tokens or accepted results. The repeated baseline is not an independent reproduction.

## What do shipped harnesses share, and does it show what works?

- [Cherny](../library/the-landscape/cherny-2026-building-claude-code.md) describes retesting and removing prompt instructions as models change; the interview does not publish comparison data.

Start with the [landscape synthesis](../syntheses/what-does-harness-convergence-show.md) and its [open question](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work).

- Eleven harnesses read at source: [Barbaste et al.](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md) (no frameworks or code embeddings, on-demand skills, memory write paths, isolation).
- Many agents on one repository: [Cursor's scaling report](../library/the-landscape/lin-2026-cursor-scaling-agents.md), with outside checks of its browser by [Willison](../library/the-landscape/willison-2026-fastrender-build.md) and [SIG](../library/the-landscape/heijstek-2026-fastrender-maintainability.md).
- What shipped harnesses removed, and whether they said why: [Claude Code's changelog](../library/the-landscape/anthropic-2026-claude-code-changelog-removals.md), [Codex CLI's release notes](../library/the-landscape/openai-2026-codex-release-notes-removals.md) and [OpenCode's release notes](../library/the-landscape/opencode-2026-release-notes-removals.md).
- Documentation against wiring: [Gas Town's merge queue](../library/the-landscape/gastown-2026-source-reading.md).
- A fork against a minimal design: [Oh My Pi's history](../library/oh-my-pi.md#omp-began-as-a-fork-that-added-the-features-pi-declined) shows a fork adding MCP and subagents within three days of leaving Pi, which omits them by design, then diverging from upstream. It records builders' choices and stated reasons, not outcomes.

## Does the harness change what the same model achieves?

- [Freehand's benchmark paper](../library/the-landscape/zeng-2026-freehand-paper.md) compares pinned harnesses and bundled interventions; the [Microsoft summary](../library/the-landscape/microsoft-2026-freehand-summary.md) matches an earlier cost figure, and the [preview release](../library/the-landscape/microsoft-2026-freehand-release.md) is not a replication.
- A whole-harness comparison relayed in [Agent tooling](../library/charcoal/10-agent-tooling.md#the-same-model-can-perform-differently-across-harnesses) reports up to 44 percentage points between harnesses for the same model.
- [Edit-tool format across 16 models](../library/boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks): varying only omp's edit tool changed pass rates on single-file mutation fixes, most for the models that did worst with patch-style edits. The maintainer designed both format and benchmark; no independent run is known.

## What ships together, and what stands apart?

Start with the proposal [ship together or separate](../patterns/capability-design.md#ship-together-or-separate) and its [open question](../questions/questions.md#when-does-a-seam-in-an-agent-system-cost-more-than-it-returns).

- When does a seam earn its cost? [Choosing integration boundaries](../syntheses/choosing-integration-boundaries.md) compares service cases and a whole-harness benchmark; agent seam cost per accepted result is unknown.
- [When should you configure, extend, embed or fork an agent?](../patterns/capability-design.md#worked-decision-which-customization-surface-earns-its-cost) Test the behavior you need after an upgrade.
- Models and their tools: OpenAI's [Codex prompting guide](../library/the-landscape/openai-2026-codex-prompting-guide.md) and Anthropic's [bash tool](../library/the-landscape/anthropic-bash-tool.md) describe models trained on specific tool interfaces; vendor statements, not measurements.
- Edit formats: [Bölük's harness benchmark](../library/boluk-2026-harness-problem.md) reports large gains from one format; [Foxabbott's benchmark](../library/the-landscape/foxabbott-2026-ast-edits.md) found no consistent gain and a different best format per model.
- Integrated or minimal: [omp's built-ins](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release) against [Pi's minimal core](../library/oh-my-pi.md#omp-began-as-a-fork-that-added-the-features-pi-declined), and one [whole-harness comparison](../library/the-landscape/composio-2026-pi-vs-omp.md) on one model under unequal settings.

## Adjacent guides

[Adoption](adoption.md) · [Context](context.md) · [Orchestration](orchestration.md) · [Security and trust](security-and-trust.md)
