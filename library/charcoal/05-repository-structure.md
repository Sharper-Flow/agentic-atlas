+++
id = "charcoal-repository-structure"
title = "Repository structure: make the root a map, not a manual"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md"
kind = "research synthesis"
date = ""
topics = ["context", "information-organization"]
related = ["charcoal-architecture-documentation", "charcoal-context-quality-cafes", "gloaguen-2026-evaluating-agents-md"]
+++

# Repository structure: make the root a map, not a manual

## Scope and currency

Charcoal's publication date is unknown; this pinned revision was checked on 2026-12-14. The subject is repository knowledge for coding agents, not runtime data. Client releases, loading rules, or a revised source could change the guidance. Topics: [context](../../TOPICS.md#context) and [information organization](../../TOPICS.md#information-organization).

Charcoal's [register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md) distinguishes primary-text checks from reviewer reports; neither implies reproduction. Apart from Gloaguen et al., which has its own [Atlas record](../gloaguen-2026-evaluating-agents-md.md) from the primary text, Atlas has not independently checked underlying sources, artifacts, or results.

## Evidence

### Put mandatory constraints in mechanisms and a map at the root

[Placement rules](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md#placement-rules) gives Charcoal's judgment: enforce must-hold rules through hooks, permissions, tests or CI, and use concise root instructions for commands, boundaries and pointers. Keep package facts with their owner, procedures in on-demand skills, and detailed reference in files. A roughly 100–200-line root is an editorial target, not an experimentally established optimum. These practices are recommendations supported by practitioner and vendor accounts, not a controlled evaluation; applicability depends on the repository and client. Charcoal notes, under [gaps and uncertainty](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md#gaps-and-uncertainty), that OpenAI cautions against generalizing its harness results without similar investment.

This **extends** [Charcoal's architecture-documentation recommendation](06-architecture-documentation.md#connect-architecture-invariants-to-owners-and-checks) from architecture rules to the whole repository: root map, package-owned facts, on-demand procedures and client-specific files. Both are judgments from the same report, not independent evidence.

### Loading behavior depends on the client and version

[Practical layout](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md#a-practical-layout) and [placement rules](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md#placement-rules) distinguish nested instructions, on-demand skills, imported files and invoked tools. Charcoal reports that Codex truncates its instruction chain at a 32 KiB budget, and that a Claude `@` import loads the imported file with its importer, so the import does not by itself reduce loaded context. Anthropic's reviewer-reported skill guidance recommends a skill body under 5,000 tokens and 500 lines and notes that a skill suited to Opus may need more detail for Haiku; Codex shortens or drops skill descriptions past its context budget. Charcoal treats such limits as ceilings, not targets. A pointer does not guarantee loading; direct Claude loading of `.agents/skills/` was unverified and a cited Cursor page had redirected. Vendor documentation is version-sensitive; check actual behavior before relying on a layout. These are reported product behaviors and caveats, not Atlas tests.

### Existing-repository evidence does not isolate nested files or skills

[Maintain the knowledge](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/05-repository-structure.md#maintain-the-knowledge) cites [Gloaguen et al., v3](https://arxiv.org/html/2602.11988v3) for no earlier discovery of eventual patch files from always-loaded overviews. Charcoal labels the finding measured and its register says the relevant primary text was read. Atlas records the same result from the primary text as [overviews do not speed up finding files](../gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files) (section 4.3): a navigation trace, not a task-success outcome. Independent reproduction is unknown. The tasks concern existing Python repositories, not an isolated test of monorepo nested files or skills. This **qualifies** [the location-sensitive context proposal](17-context-quality-cafes.md#evaluate-context-in-the-location-where-it-is-received): the only measured evidence cited concerns always-loaded overviews, so the claimed benefit of placing a fact near its subject remains untested.
