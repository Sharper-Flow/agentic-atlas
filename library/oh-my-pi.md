+++
id = "oh-my-pi"
title = "Oh My Pi: development history, memory and subagent construction"
source = "https://github.com/can1357/oh-my-pi"
kind = "product documentation, source and repository history"
date = ""
topics = ["the-landscape", "context", "state-concurrency-and-recovery", "human-supervision"]
related = ["advance-harness-baseline", "advance-harness-comparison", "boluk-2026-harness-problem", "boluk-2026-snapcompact", "composio-2026-pi-vs-omp"]
+++

# Oh My Pi: development history, memory and subagent construction

## Scope and currency

### Memory and subagent documentation

Pinned to commit `64445e5f4f0457d94d2914cedc18b214aed7e8a9`, dated 2026-09-30. Last checked 2026-12-15. Recheck when memory backends, agent discovery or prompt construction change. Topics: [The landscape](../TOPICS.md#the-landscape), [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Human supervision](../TOPICS.md#human-supervision).

The repository documentation and prompt templates describe product design, not an evaluation. Artifacts are available; functionality and independent reproduction are unknown.

### Development history

- Subject: omp ("oh-my-pi"), the terminal coding agent at [omp.sh](https://omp.sh),
  developed in [can1357/oh-my-pi](https://github.com/can1357/oh-my-pi) by Can
  Bölük. It forked Mario Zechner's Pi, whose repository `badlogic/pi-mono`
  now resolves to [earendil-works/pi](https://github.com/earendil-works/pi).
- Pinned to the v19.6.1 release commit
  `5ab17fa19e9128932c8cf8a923704e82870fd913`, dated 2026-12-14. Last checked:
  2026-12-15.
- Method: Atlas cloned the repository's history on 2026-12-15, read README
  files at selected tags, counted commits, authors, tags and file types with
  Git, and fetched the GitHub release list and release notes through the
  GitHub API. One analyst ran these counts once; the scripts are not
  published, so the counts below are Atlas observations that anyone can
  recompute from the public repository, not reproduced results.
- Counting conventions: GitHub releases use publication dates. The
  v19.6.1 history includes inherited Pi commits, merge commits (about 22%
  of the total) and a separately rooted bot project added as a subtree.
  For contributor figures, group non-merge commits reachable from v19.6.1
  by the calendar month of their Git author date, starting 2026-01-01.
  An author email is not a person, and Git metadata does not show how much
  of a human-attributed commit an agent wrote.
- Motivation: the January README lists what the fork added; the December
  README and three later essays give the project's design rationale. Atlas
  found no statement of what motivated the January decision to fork, or of
  why the project forked Pi rather than extending it with packages.
- Stale triggers: later omp releases, changes to Pi's stated philosophy, or a
  published statement of fork rationale. Topic:
  [the landscape](../TOPICS.md#the-landscape).

### Update and configuration

Atlas inspected the source and release notes for [v19.7.0](https://github.com/can1357/oh-my-pi/releases/tag/v19.7.0)
(released 2026-12-15, [commit 3f8bb10](https://github.com/can1357/oh-my-pi/commit/3f8bb10314a384db288cd724e52bcb93b590217c))
on 2026-12-17. Recheck when the update path or settings schema changes.

## Evidence

### omp's updater verifies installed version, not behavior, and routes plugin upgrades separately

In v19.7.0 the standalone updater [replaces the binary and verifies the
installed version](https://github.com/can1357/oh-my-pi/blob/3f8bb10314a384db288cd724e52bcb93b590217c/packages/coding-agent/src/cli/update-cli.ts#L1240-L1282).
The command [routes `--plugins` to plugin upgrades instead of the core update](https://github.com/can1357/oh-my-pi/blob/3f8bb10314a384db288cd724e52bcb93b590217c/packages/coding-agent/src/commands/update.ts#L25-L38).
The code establishes which path runs, not whether customizations still work.
Atlas ran no upgrade; independent reproduction is unknown.

### omp retired a setting when its behavior became the default

The [v19.7.0 release notes](https://github.com/can1357/oh-my-pi/releases/tag/v19.7.0)
report that `provider.appendOnlyContext` was removed, stable prompts and tool
definitions are now the default, and obsolete values are discarded on load.
This is the maintainer's account of one setting, not a test of configuration
migration. Independent reproduction is unknown.

### omp builds its tools, language server and debugger into one release

The [README](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L29-L31) describes omp as "complete out of the box, open all the way down" and counts "**60+** providers · **31** built-in tools · **14** lsp ops · **28** dap ops · **~80k** lines of Rust core". The language server is "wired into every write": a rename goes through `workspace/willRenameFiles` so imports update before the file moves ([lines 159–161](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L159-L161)). The README describes the built-in `edit` tool with the author's hashline format: "hashline patches with content-hash anchors and stale-anchor recovery" ([lines 227–229](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L227-L229), [line 287](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L287)); the settings reference at the same commit lists `sloppy`, another anchor-based mode, as the default `edit.mode` ([settings, line 883](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/docs/settings.md#L883)). Some built-in tools are "Setting-gated, off by default" ([line 331](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L331)). The README calls omp "a fork of Pi … rewritten as a coding-first surface" and "extended with a batteries-included coding workflow", whose ideas include "Include practical built-ins (tools, sessions, branching, subagents, extensibility)" ([lines 586–608](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L586-L608)).

Extensions use the same surface as built-ins: "Same tool API, same slash-command registry, same hotkey table, same TUI primitives the built-ins use. Nothing is reserved" ([line 590](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L590)). Opening a repository loads its extensions, hooks, tools and MCP configuration by design; `--no-extensions` and `--trusted-extension` narrow that, and the README says these flags do not change the repository-trust model ([lines 610–619](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L610-L619)).

These are the vendor's own counts and descriptions; Atlas did not verify the tool registry or line counts. The README's "Continuously tuned by real-world use" is a claim without a published method here; the author's public tuning evidence is the [edit-format benchmark](boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks). Pi's README leaves subagents and plan mode to packages; see [omp began as a fork that added the features Pi declined](#omp-began-as-a-fork-that-added-the-features-pi-declined). One [whole-harness comparison](the-landscape/composio-2026-pi-vs-omp.md#the-minimal-parent-passed-more-tasks-at-lower-cost-than-the-integrated-fork) found the integrated fork slower and costlier on one model.

### Local memory is model-curated and injected per project

The [memory guide](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/memory.md#L3-L28) says memory defaults to off. With the local backend, a background model extracts decisions, constraints and resolved failures from eligible persisted sessions; another consolidates them into a long-term document, a startup summary and skill playbooks ([pipeline](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/memory.md#L68-L86)). Optional `learn` saves agent-captured lessons separately, with redaction and limits. At a later session start the summary and lessons are injected for the current project; the agent can read full artifacts through `memory://` ([recall and lessons](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/memory.md#L22-L44)).

The cited local pipeline describes no human approval step before writing or injection; absence of a described step is not proof no other control exists. Other backends have different scope and recall. The guide instructs agents to treat memory as heuristic rather than current repository authority. The product documentation establishes neither correctness of generated memories nor independent reproduction.

This claim qualifies the [restricted omp tool-set measurement](../experiences/advance-harness-baseline.md#example-restricting-the-omp-tool-set) and its [source record](advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters): those first-request counts excluded project context and memory, while the guide says that, once the local backend has a summary or lesson, session start injects it into the system prompt as a Memory Guidance block. The measurement used omp 19.4.11; the release matching this commit is unknown, and the added size was not measured.

### Subagent templates combine role, supplied context and assignment

The [subagent system template](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/packages/coding-agent/src/prompts/system/subagent-system-prompt.md#L1-L15) renders the agent role, optional context and optional plan; when assignment and plan conflict, it instructs the child to prefer the assignment. The [user template](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/packages/coding-agent/src/prompts/system/subagent-user-prompt.md#L1-L3) inserts the assignment. The [discovery guide](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/task-agent-discovery.md#L25-L51) describes project and user definitions and optional parent skills injected before the first child prompt.

These templates are source evidence of intended prompt text, not proof of model compliance. Full instruction precedence and whether all parent conversation context is passed were not established from the examined sources. Runtime and independent reproduction are unknown.

### omp began as a fork that added the features Pi declined

- Pi's position: the Pi coding-agent README at the release omp first merged
  lists what Pi "won't do" to "minimize context bloat and avoid
  anti-patterns": no MCP, no sub-agents, no permission popups, no plan mode,
  no built-in to-dos and no background bash. For sub-agents and to-dos it
  points users to tmux, files or their own custom tools
  ([Pi v0.31.1 README, lines 951–966](https://github.com/earendil-works/pi/blob/e32667781bcbcd726152e65d508049866141a543/packages/coding-agent/README.md#L951-L966)).
  Pi's current README keeps that stance: Pi "skips features like sub-agents
  and plan mode. Ask Pi to build what you want, or install a package that does
  it your way"
  ([Pi README, lines 15–19](https://github.com/earendil-works/pi/blob/5b64100ad9036e633a1f74c9e843482ce9007723/README.md#L15-L19)).
- Observation: the maintainer's first commit is dated 2026-01-01
  ([d00dc33](https://github.com/can1357/oh-my-pi/commit/d00dc33aa352e46458c21f46f02e2a28ae71317b)).
  On 2026-01-02 the fork moved from Node.js to Bun
  ([1cee37c](https://github.com/can1357/oh-my-pi/commit/1cee37cf925dd9a50b047532b85f5f098789ebd9)),
  merged Pi through v0.31.1
  ([b85d3f6](https://github.com/can1357/oh-my-pi/commit/b85d3f6aa4ed430160459cd908cf33ef01ab0d78))
  and added MCP support with a plugin system
  ([560c967](https://github.com/can1357/oh-my-pi/commit/560c9670a8fe9df445e10827e69a1d53e8a99716));
  on 2026-01-03 it renamed the binary from `pi` to `omp`
  ([790a537](https://github.com/can1357/oh-my-pi/commit/790a5370bb3fb84a4ee708dac33bbdf733374711)).
  The v1.340.0 README of 2026-01-03 lists "Features added on top of upstream
  pi": MCP and plugins, an LSP tool, a task tool described as a subagent
  system, web search and fetch, a TUI overhaul, git context and the Bun
  runtime
  ([README, lines 19–92](https://github.com/can1357/oh-my-pi/blob/2b3fff9e9eb30221efe02f7a97cda53e455a34ca/README.md#L19-L92)).
- Interpretation: within three days the fork's first feature list included
  MCP and subagents, two features Pi explicitly omits. The README does not
  say whether Pi's extension mechanisms were tried first.
- Source quality: primary repository records with exact dates. They show what
  changed, not why.

### Later READMEs and essays framed omp as a batteries-included Pi tuned through harness engineering

- README framing at v19.6.1: "The Pi _you love_, with **batteries
  included**. … omp adds everything you're missing"
  ([README, lines 149–151](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L149-L151)).
  The Philosophy section describes omp as Pi "extended with a
  batteries-included coding workflow" and lists three ideas: terminal-first
  interaction, "practical built-ins (tools, sessions, branching, subagents,
  extensibility)", and "advanced behavior configurable rather than hidden"
  ([README, lines 600–608](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L600-L608)).
- Essays: in February the maintainer argued that the harness, not only the
  model, decides much of a coding agent's success, and that an open,
  model-agnostic harness can tune for every model
  ([harness-problem record](boluk-2026-harness-problem.md#the-author-argues-that-an-open-model-agnostic-harness-tunes-for-every-model)).
  In August the maintainer credited Pi's edit tool as "designed by someone who
  cares" while using it as an example of an array-argument design. He
  argued that reliable tool calling needs the harness to absorb each
  model's failure modes, and called that a reason to go beyond a minimal
  harness
  ([The minutiae of tool-calling, OK: Batch | Exec](https://blog.can.ac/2026/08/03/the-minutiae-of-tool-calling/#ok-batch--exec);
  [#wontfix](https://blog.can.ac/2026/08/03/the-minutiae-of-tool-calling/#0x4-wontfix)).
- Interpretation: these are later design rationale, not a record of the
  January decision. They describe completeness out of the box plus continual
  harness tuning across models, set against Pi's minimal core that users
  extend. Atlas infers, without testing Pi's extension interfaces, that some
  changes would be hard to deliver as add-on packages: the
  runtime switch to Bun on the second day and, later, an in-process Rust
  search and shell stack. That is consistent with forking rather than
  packaging, but it is an Atlas inference; the maintainer does not state it.
- Source quality: the maintainer's own statements, with a product interest.

### omp merged early Pi history and later ported selected changes

- Observation: Pi v0.31.1 is an ancestor of omp v19.6.1. Three sampled
  later Pi tags present in the clone (v0.40.0, v0.45.0 and v0.50.1) are not.
  Later upstream work arrived as ported commits that name upstream ranges,
  on 2026-01-12
  ([741ab06](https://github.com/can1357/oh-my-pi/commit/741ab06ed2d257457fa258280ce8c708525f0b8b))
  and 2026-03-22
  ([7fb18fa](https://github.com/can1357/oh-my-pi/commit/7fb18faf4c65d6f01ed478be6a67ad947a09db8d)).
  A search of non-merge commit subjects after 2026-03-23 found no mention
  of `pi-mono`, `badlogic` or `earendil`. On 2026-01-06 omp switched to the published upstream
  `@mariozechner/pi-ai` package
  ([5919b0d](https://github.com/can1357/oh-my-pi/commit/5919b0df9491f4e18691b49dcd54b38e971a63ed));
  by v19.6.1 it ships its own `@oh-my-pi/pi-ai`.
- Limitations: a subject search misses ports whose messages do not name the
  upstream. The observation shows the fork diverged from upstream within
  three months; it does not show whether the maintainer still reads upstream
  changes.

### Releases were most frequent at the start, and major versions slowed

- Observation: the [GitHub release list](https://github.com/can1357/oh-my-pi/releases)
  had 722 releases from 2026-01-02 to 2026-12-14, with a
  median of 6.6 hours between releases. There were 125 in January and 126 in
  February, then between 30 and 86 a month, and 16 in December up to the
  14th. Majors v1 to v9 all appeared in January; v16 to v19 appeared on
  2026-06-15, 2026-07-15, 2026-08-22 and 2026-11-19. The repository's 971 tags
  include 187 `v0.x` tags on upstream Pi commits.
- Release notes changed form. The monthly median note was under 100
  characters in January, February and April (229 in March), rising to about 9,000 in June and about 26,700 in
  December. Per-package changelog sections begin at v15.5.0 on 2026-05-26.
  From then to 2026-12-14 those sections hold 9,278 "Fixed", 3,086 "Added",
  391 "Breaking Changes" and 234 "Removed" bullets; one change can appear
  under several packages, so these are bullet counts, not change counts.
- Interpretation: the numbered releases slowed while their notes grew.
  Later notes have many more fixes than additions, alongside breaking-change
  entries. The counts do not separate defects from polish, and the change
  in note format prevents comparing the size of early and late releases.

### The codebase grew from a TypeScript fork into a TypeScript and Rust platform

- Observation: Pi v0.31.1 had 450 tracked files, 327 of them TypeScript and
  none Rust. By v10.0.0 (2026-02-01) the tree had 137 Rust files after a
  native-tools package began on 2026-01-29
  ([978b93b](https://github.com/can1357/oh-my-pi/commit/978b93ba62935fd27abe9217f2443c9392679076)).
  At v19.6.1 it had 12,653 files: 7,623 TypeScript, 516 TSX, 1,590 Rust and
  211 Python. Later infrastructure arrived in steps: a Bazel native build on
  2026-07-27
  ([8facd23](https://github.com/can1357/oh-my-pi/commit/8facd237d5ba1687bdf31b21235a1a2835c6caa6)),
  client SDKs for Go, Python and Rust on 2026-10-03
  ([c4d3204](https://github.com/can1357/oh-my-pi/commit/c4d3204151aaafdc4fc4b91045789ff1fed84c9f)),
  a reorganization into `omp-*` crates on 2026-11-18
  ([35d76dd](https://github.com/can1357/oh-my-pi/commit/35d76ddd82e0619aef3760ffa3ebae59075c404e)),
  and the omp.sh site on 2026-12-08
  ([f37d37c](https://github.com/can1357/oh-my-pi/commit/f37d37cb4959b8072c25551f1a9e1c2fbe5f0186)).
- README claim at v19.6.1: search tools run in-process and the shell is "our
  own bash 5.3 engine" with 58 utilities ported in, "zero fork/exec"
  ([README, line 219](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L219));
  the same README's crate table says 67 utilities
  ([line 707](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L707)).
- Background, not a measurement of omp against Pi: Advance read omp's static
  system template as 17,591 bytes for coding-agent 19.4.11
  ([source comparison](advance/harness/comparison.md#static-source-reading-did-not-measure-a-live-request))
  and counted fewer constructed first-request characters after restricting
  omp's tools
  ([baseline](advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters)).
  Neither measured Pi, so omp's added context over Pi, the cost Pi's
  philosophy cites, is unmeasured.

### The maintainer's share fell as more author identities and a bot appeared

- Observation: of 37,007 non-merge commits since 2026-01-01 on the v19.6.1
  lineage, the maintainer's main email authored 31.4% and the `roboomp` bot
  13.3%; 1,239 distinct author emails appear. The maintainer's monthly share
  fell from 91% in January to 6% in October, then 26% in November and 17% in
  December. Distinct author emails per month rose from 9 in January to 293 in
  September.
- The bot: `roboomp` joined as a subtree on 2026-05-16
  ([2c773a1](https://github.com/can1357/oh-my-pi/commit/2c773a12a466a47841b2275b3ad8c07f118030d3)).
  Its README describes a self-hosted triage bot that drives `omp --mode rpc`
  in a per-issue worktree, labels issues, and opens fix pull requests for
  bugs
  ([roboomp README](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/python/robomp/README.md)).
  Its share of non-merge commits peaked at 33% in July 2026.
- Contribution gating: a pull-request vouching system arrived on 2026-06-19
  ([aca5d5f](https://github.com/can1357/oh-my-pi/commit/aca5d5f48aef55809bd0983937156dd9f7baf241)).
  From v17.0.9 (2026-07-23) the README says pull requests are "temporarily
  open to everyone" as a trial and that the vouch requirement "may return"
  ([v17.0.9 README, lines 30–33](https://github.com/can1357/oh-my-pi/blob/639bac596d94b5993349f3f6696176cb2bf9b5d3/README.md#L30-L33);
  [v19.6.1 README, lines 34–37](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L34-L37)).
  Pi's current README says new contributors' issues and pull requests are
  auto-closed by default
  ([Pi README, line 11](https://github.com/earendil-works/pi/blob/5b64100ad9036e633a1f74c9e843482ce9007723/README.md#L11)).
- Limitations: the same person can use several emails (the maintainer's
  GitHub web identity is counted separately from the main email), merged
  pull requests may be credited to the merger, and the history cannot show agent assistance
  outside the bot. When Pi adopted its auto-close rule is not established
  here.

### The maintainer published harness experiments and shipped them as packages

- Observation: a React mutation benchmark package arrived on 2026-01-19
  ([7a081e1](https://github.com/can1357/oh-my-pi/commit/7a081e1c7c842411da2366cab8d25c11582312ff)),
  the hashline edit mode on 2026-02-10
  ([611e24f](https://github.com/can1357/oh-my-pi/commit/611e24fea04f2691513139260bd38a16e7d0aca5)),
  and the essay reporting its benchmark on 2026-02-12
  ([record](boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks)).
  The `@oh-my-pi/snapcompact` package was added on 2026-06-10
  ([08a941a](https://github.com/can1357/oh-my-pi/commit/08a941a14e0fe281853deee197b3eae1029ab695)),
  the day of the essay reporting its evaluation
  ([record](boluk-2026-snapcompact.md#summary-based-compaction-scored-far-below-a-text-bitmap-for-three-of-four-models-in-an-extractive-qa-test)).
  Both techniques reached defaults: hashline was the documented default edit
  mode until 2026-12-10
  ([f45b353](https://github.com/can1357/oh-my-pi/commit/f45b353eba5f3495cdae6432191456860ca32706)),
  and snapcompact is second in the default compaction order at v19.6.1
  ([settings, line 937](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/docs/settings.md#L937)).
- Company backing: a 2026-08-20 license commit added Stencil Labs, Inc. to the
  MIT copyright alongside Mario Zechner and Can Bölük
  ([b330362](https://github.com/can1357/oh-my-pi/commit/b3303620949c5d35403f2ad724123de6942e5beb);
  [LICENSE at v19.6.1](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/LICENSE)),
  and the v19.6.1 README header reads "Built by Stencil Labs"
  ([line 26](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/README.md#L26)).
- Interpretation: the project paired some changes with a public benchmark and
  its artifacts in the repository. The evaluations are the maintainer's own
  and no independent reproduction was found; Atlas has not checked whether other changes had
  comparable evidence.

## Findings

- omp's progression falls into three overlapping phases visible in the
  records: a feature fork adding what Pi declined (January 2026),
  harness-mechanism experiments
  shipped as packages (February to June), and a native rewrite with company
  backing and a broad contributor base (July to December).
- Pi and omp give opposite answers to the same design question: a minimal
  core that users extend, or a complete surface tuned by its maintainers and
  contributors. Atlas has no evidence comparing their outcomes, costs or
  maintenance burden.
- The project's later design rationale is completeness and harness tuning
  across models. What motivated the January fork, and why forking was
  preferred to extending Pi, are not stated; the depth of later changes is
  consistent with a fork but does not prove that this was the reason.

## Hypotheses

- The fix-dominated release history may reflect breadth outpacing
  stabilization, or a growing user base reporting more defects. Defect rates
  per release or per active user would separate the two; the public history
  does not give them.
- A batteries-included harness may raise the context cost of every request.
  A matched first-request measurement of Pi and omp with equal tasks and
  models would test this; a small difference would count against it.
