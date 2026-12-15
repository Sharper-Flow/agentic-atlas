# Integration seams batch

- Origin: an operator question on 2026-12-15 about which parts of an agent
  system should ship as one tested stack, such as omp, and which should be
  separate services. Four lookups searched public vendor, practitioner and
  architecture sources on 2026-12-15 for: what omp builds in and its author's
  tuning evidence; vendor statements on training models with specific tool
  formats; established microservice trade-offs and consolidation case
  reports; and agent-specific separation of subagents, tool servers,
  sandboxes and credentials. Exact queries were not retained.
- Exclusions: sources already curated or awaiting merge in other batches were
  not curated again.

## Dispositions

- [The harness problem](https://blog.can.ac/2026/02/12/the-harness-problem/):
  duplicate — [record](../library/boluk-2026-harness-problem.md) curated in
  the merged
  [omp development history batch](https://github.com/Sharper-Flow/agentic-atlas/pull/61);
  the capability-design section links it.
- [Benchmarking AST-targeted code edits](https://www.geometric.so/research/ast-edits):
  curated — [record](../library/the-landscape/foxabbott-2026-ast-edits.md);
  challenges the hashline gain and introduces per-model format differences.
- [Pi vs OMP](https://composio.dev/content/pi-vs-omp): curated —
  [record](../library/the-landscape/composio-2026-pi-vs-omp.md); qualifies
  the value of an integrated harness on one model.
- [omp README at 19.6.1](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md):
  duplicate source — extended the existing [Oh My Pi record](../library/oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release)
  with a built-ins claim at the same release commit.
- [Pi README](https://github.com/badlogic/pi-mono/blob/20d485b06b10ba1f39fbbd9cc0d119fa1c506ddd/README.md):
  deferred as a source record — Pi's stated position is cited in the
  [Oh My Pi record](../library/oh-my-pi.md#omp-began-as-a-fork-that-added-the-features-pi-declined),
  as the omp development history batch also decided.
- [Codex Prompting Guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide):
  curated — [record](../library/the-landscape/openai-2026-codex-prompting-guide.md).
- [Anthropic bash tool](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/bash-tool):
  curated — [record](../library/the-landscape/anthropic-bash-tool.md).
- [Microservice Trade-Offs](https://martinfowler.com/articles/microservice-trade-offs.html):
  curated — [record](../library/integration-seams/fowler-2015-microservice-trade-offs.md).
- [Goodbye Microservices](https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices):
  curated — [record](../library/integration-seams/noonan-2018-goodbye-microservices.md).
- [Prime Video monitoring service, archived](https://web.archive.org/web/20230504060528/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90):
  curated — [record](../library/integration-seams/kolny-2023-prime-video-monitoring.md).
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system):
  curated — [record](../library/orchestration/anthropic-2025-multi-agent-research-system.md).
- [Beyond permission prompts](https://www.anthropic.com/engineering/claude-code-sandboxing):
  curated — [record](../library/security-and-trust/anthropic-2025-claude-code-sandboxing.md).
- [Claude Code Bash sandboxing](https://code.claude.com/docs/en/sandboxing):
  curated — [record](../library/security-and-trust/claude-code-sandboxing-docs.md);
  qualifies the 2025 sandboxing post.
- [Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents):
  duplicate — [record](../library/orchestration/cognition-2025-dont-build-multi-agents.md)
  curated in the merged
  [Orchestration batch 1](https://github.com/Sharper-Flow/agentic-atlas/pull/36);
  the capability-design section links it.
- [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp):
  duplicate — [record](../library/orchestration/anthropic-2025-code-execution-with-mcp.md)
  curated in the same batch; the capability-design section links it.
- [Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html),
  [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html),
  [Don't start with a monolith](https://martinfowler.com/articles/dont-start-monolith.html),
  [Conway, How Do Committees Invent?](https://www.melconway.com/Home/Committees_Paper.html),
  [Sam Newman on independent deployability](https://samnewman.io/blog/2015/06/22/answering-questions-from-devoxx-on-microservices/),
  [Pact can-i-deploy](https://docs.pact.io/pact_broker/can_i_deploy) and
  [Cockcroft on the Prime Video story](https://adrianco.medium.com/so-many-bad-takes-what-is-there-to-learn-from-the-prime-video-microservices-to-monolith-story-4bd0970423d4):
  deferred — relevant to service seams but not needed for the claims made;
  candidates for a later architecture batch.
- [Codex sandbox docs](https://developers.openai.com/codex/sandboxing) and
  [MCP security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices#token-passthrough):
  deferred — the curated Anthropic sources cover the credential and
  containment point; candidates for a security batch.
- Anthropic's [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)
  and [advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use):
  deferred — they bear on tool description and selection, not on where
  seams belong.
- Fabio Akita's [omp review](https://akitaonrails.com/en/2026/05/25/first-impressions-using-oh-my-pi-and-opencode/)
  and the [Hacker News thread](https://news.ycombinator.com/item?id=46988596)
  on the harness post: rejected — anecdote and discussion without a method.

## Knowledge changes

- Added the [ship together or separate](../patterns/capability-design.md#ship-together-or-separate)
  section to the capability-design proposal, with its evidence limits and
  revisit triggers.
- Added the open question [when does a seam in an agent system cost more than it returns?](../questions/questions.md#when-does-a-seam-in-an-agent-system-cost-more-than-it-returns)
  No source measures one agent system with and without a seam; that remains
  the main gap. No synthesis or glossary term changed.
