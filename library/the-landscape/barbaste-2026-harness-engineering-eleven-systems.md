+++
id = "barbaste-2026-harness-engineering-eleven-systems"
title = "Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents. A Source-Code Study of Eleven Systems"
source = "Barbaste, P., Darrigol, T., Vu, G., Wiltberger, T. Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents -- A Source-Code Study of Eleven Systems. arXiv:2609.00006, v1 2026-07-15. https://arxiv.org/abs/2609.00006"
kind = "preprint"
date = "2026-07-15"
topics = ["the-landscape", "context", "security-and-trust"]
related = ["opencode-v2-5-1-source", "advance-harness-comparison"]
+++

# Harness Engineering: a source-code study of eleven coding harnesses

## Scope and currency

- Source date: 2026-07-15 (v1, the only version on 2026-12-15). The arXiv
  comment calls it the "second, substantially expanded edition of an April
  2026 study"; no venue is given, so review status is unknown. The arXiv
  identifier is in the September 2026 range although the listed submission
  date is in July; the abstract page was checked directly and gives
  15 July 2026.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  methodology (section 4), observations 5 to 9, sections 13.2 and 14.5, and
  threats to validity (section 15.6). The per-system deep dives were read
  only where a claim below cites them; appendix A's detailed comparison
  tables were not read, so per-system cells are not relied on.
- Version and environment: see [study setup](#study-setup).
- Stale triggers: any later edition; the authors themselves say inventory
  claims "decay in weeks" (section 14.5). Every studied harness has shipped
  releases since the July 2026 pins.
- Topics: [The landscape](../../TOPICS.md#the-landscape),
  [Context](../../TOPICS.md#context),
  [Security and trust](../../TOPICS.md#security-and-trust).

## Study setup

Shared by the claims below (sections 4 and 15.6, table 3).

- Corpus: eleven harnesses pinned to July 2026 releases: Claude Code,
  Codex CLI (rust-v0.144.1), Gemini CLI (v0.50.0), Mistral Vibe (v2.19.1),
  OpenHands (V1 SDK v1.34.0), Aider (v0.86.3.dev), Mini-SWE-Agent (v2.4.5),
  Hermes (0.18.2), Pi (v0.80.6), OpenCode (v1.17.18) and OpenClaw
  (v2026.6.11), plus Omnigent (v0.4.0) as a meta-harness contrast point.
  OpenClaw is a messaging assistant, not a coding agent; the authors give
  10-system counts where its inclusion matters (section 4.1).
- Longitudinal sample: the eight systems of the April 2026 edition were
  re-pinned and source-diffed across one quarter (section 14.5).
- Method: source reading and qualitative scoring along seven dimensions;
  manifest checks and import grep for the absence findings, repeated three
  months apart. No system was run; benchmark numbers come from the systems'
  own documentation and were removed from the comparison table (section 5).
- Claude Code: read from "a publicly circulated source snapshot from March
  2026 rather than an official release"; the authors call it "the weakest
  link on reproducibility" (section 15.6).
- AI assistance: the paper was written "with substantial assistance from
  Anthropic's Claude (via the Claude Code CLI), which was used both for the
  source-code analysis and for drafting"; the authors say findings were
  verified against the codebases (acknowledgments).
- Target: how harnesses are built and how that changed in one quarter, not
  whether any design produces better or cheaper accepted changes.
- Unknown: who scored each system and with what agreement; line numbers are
  deliberately not cited; dynamic imports, internal forks and transpiled
  distributions were not traced (section 15.6).
- Source quality: limited as evidence of what works, moderate as a
  description of shipped code. Authors list Wavestone AI Lab (a consulting
  firm's lab) and Inclusive Brains; no product of theirs is studied, and no
  funding is stated.
- Artifacts and reproduction: pins are given for every system; no analysis
  scripts or scoring sheets were found in the text; independent
  reproduction unknown. Rombaut's concurrent taxonomy of thirteen
  open-source scaffolds is the closest related study (section 3.3) and is
  not curated here.

## Evidence

### No studied harness imports an agent framework or retrieves code by embeddings

- Author's claim, source and locator: "Across roughly 4 M lines of Python,
  TypeScript, and Rust, no production agent code path imports any of"
  thirteen named agent frameworks; for code retrieval through vector stores
  or embeddings, "the result is unchanged and now spans eleven systems:
  zero" (section 13.2, observation 9).
- Evidence and conditions: [study setup](#study-setup). Boundary cases:
  Aider can install llama-index for help over its own documentation, and
  OpenCode uses Vercel's AI SDK for provider plumbing. Embeddings appear
  only for conversation memory, on by default in one system (OpenClaw); code
  is found with ripgrep, glob, tree-sitter and context files.
- Source quality and rationale: moderate for presence and absence at the
  pins; the sweep was repeated three months apart. The authors' link to
  vendor guidance is, in their words, "suggestive but does not by itself
  establish causation" (section 15.6).
- Independent reproduction: unknown.
- Applicability: the eleven pinned systems; plugins and extensions loaded
  at run time were not traced.
- Limitations and unknowns: absence of adoption is not evidence that
  embedding or graph retrieval performs worse; the paper measures no
  retrieval outcome. The authors' reasons (stale indexes, deterministic
  structure, operational cost) are argument, not measurement.
- Relations: none.

### Skill bodies load on demand, and some harnesses activate skills by path

- Author's claim, source and locator: "9/11 systems implement SKILL.md
  bundles ... versus 8/11 for MCP"; "deferred loading is now the
  near-universal strategy (8 of 9 adopters)"; conditional activation by
  touched paths or runtime requirements appears in Claude Code, OpenHands
  and OpenClaw (section 12.5, observation 8).
- Evidence and conditions: [study setup](#study-setup). Pi loads skill
  metadata eagerly as an index and reads bodies with the ordinary read tool;
  OpenClaw loads eagerly but filters ineligible skills before the prompt.
- Source quality and rationale: moderate for what the code does; counts are
  inventory claims dated to July 2026.
- Independent reproduction: unknown.
- Applicability: the extension layer of these harnesses.
- Limitations and unknowns: no measurement of context size, cost or task
  outcome with and without deferred loading.
- Relations: none.

### Seven harnesses compact at a threshold; they differ in who may write persistent memory

- Author's claim, source and locator: "seven of eleven systems use
  threshold-triggered LLM summarization"; "what now differentiates the field
  is the memory write path", with four governance models: agent-maintained
  (Codex), human-gated through a patch inbox the user reviews (Gemini CLI),
  model-direct but bounded (Hermes, OpenHands, Claude Code) and pre-turn
  recall by a sub-agent (OpenClaw) (sections 9.1 and 9.6, observation 5).
- Evidence and conditions: [study setup](#study-setup).
- Source quality and rationale: moderate as a description; the grouping is
  the authors'.
- Independent reproduction: unknown.
- Applicability: these harnesses' defaults at the pins.
- Limitations and unknowns: no measurement of memory quality, staleness or
  wrong recall under any model.
- Relations: none.

### OS-level isolation is a choice, and several large harnesses ship none

- Author's claim, source and locator: OS-level sandboxing "is a choice
  rather than a consequence of scale": Hermes ships "zero OS-level isolation
  primitives", OpenCode is "policy-only", and Pi documents the refusal;
  Codex and Gemini CLI build native sandboxes and Claude Code wraps an opt-in
  one (observation 6; sections 10.8 and 10.9).
- Evidence and conditions: [study setup](#study-setup). OpenCode's default
  at the pin allows everything inside the project, with asks for outside
  directories, `.env` reads and repeated loops; a parallel v2 engine denies
  by default. Pi's one built-in gate is project trust for repository
  configuration, which it calls "not a sandbox"; context files load
  regardless (sections 10.8 and 10.9).
- Source quality and rationale: moderate; source and documentation reading,
  not an adversarial test.
- Independent reproduction: unknown.
- Applicability: OpenCode v1.17.18 and Pi v0.80.6; the atlas's other
  OpenCode records read the 2.x line.
- Limitations and unknowns: whether a deployment adds isolation outside the
  harness is out of scope.
- Relations: supports
  [tool hooks do not establish process isolation](../advance/harness/comparison.md#tool-hooks-do-not-establish-process-isolation)
  — sections 10.8 and 10.9; a separate group's source reading also found no
  OS sandbox in OpenCode's tree and documented block hooks only. Different
  releases (OpenCode v1.17.18 here, 2.5.1 there), so the agreement is
  consistent, not a reproduction.

### In one quarter, rules moved from prompts to configuration and three observations were revised

- Author's claim, source and locator: across the re-pinned systems,
  "behavioral policy is moving from the prompt (where the model reads it) to
  configuration (where the platform enforces it)"; three April observations
  "required substantive revision in place"; "inventory claims (tool counts,
  feature cells, version pins) decay in weeks, while structural claims ...
  have so far proven durable" (section 14.5).
- Evidence and conditions: [study setup](#study-setup); eight systems
  diffed between April and July 2026. Examples: Codex's newest prompts
  dropped no-commit and anti-gold-plating rules for feature flags; Mistral
  Vibe deleted its "Never Commit" rule.
- Source quality and rationale: limited; one quarter, eight systems, and
  examples chosen by the authors.
- Independent reproduction: unknown.
- Applicability: provider-native and large open-source harnesses in 2026.
- Limitations and unknowns: whether configuration-enforced rules are
  followed more reliably than prompt rules is not measured.
- Relations: none.

## Findings

- At the July 2026 pins, none of eleven harnesses used an agent framework or
  embedding retrieval over code; that records what was built, not what
  performs better.
- Most harnesses that support skills load only their descriptions until
  needed, and some activate them by the paths being touched.
- Persistent memory writes are governed in four different ways, one of them
  a human-reviewed inbox.
- Several large harnesses, including OpenCode and Pi, ship no OS-level
  isolation.
- Inventory facts about harnesses went stale within one quarter.

## Hypotheses

- The authors' thesis that the harness "completed a turn from tool to
  platform" in early 2026 (section 14) is an interpretation of adoption
  signals; a decline in cross-harness importers, marketplaces or shared
  formats would weaken it.
