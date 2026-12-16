+++
id = "opencode-2026-release-notes-removals"
title = "OpenCode release notes: removed flags and features, v2.2.0 to v2.5.1"
source = "OpenCode maintainers. OpenCode GitHub release notes, anomalyco/opencode, tags v2.2.0 (2026-10-27) to v2.5.1 (2026-12-09). https://github.com/anomalyco/opencode/releases"
kind = "vendor release notes"
date = "2026-12-09"
topics = ["the-landscape"]
related = ["opencode-v2-5-1-source"]
+++

# OpenCode release notes: removed flags and features, v2.2.0 to v2.5.1

## Scope and currency

- Source date: the 20 OpenCode releases tagged v2.2.0 (2026-10-27) to v2.5.1
  (2026-12-09). The repository has 390 non-prerelease GitHub releases,
  including the v1 line and other packages; only the v2.2.0 to v2.5.1 bodies
  were searched.
- Last checked: 2026-12-16 UTC. Each release body was fetched with
  `gh release view` and searched for "removed", "remove", "deprecat",
  "revert", "retire" and "no longer". Most "no longer" matches are bug fixes
  and are not counted.
- Stale triggers: releases after v2.5.1.
- Topics: [The landscape](../../TOPICS.md#the-landscape).
- Related: the [pinned v2.5.1 source reading](../opencode-v2-5-1-source.md)
  describes the code at the end of this range.

## Evidence

All claims are vendor release text. None gives usage data, defect counts or a
measured cost behind a removal; one gives an approximate token saving. The
outcome measure for each removal is unknown. The linked pull
requests, which may give reasons, were not read.

### Experimental flags were removed when their behaviour became the default

- Author's claim, source and locator: v2.3.1 (2026-11-18) "Background
  compaction is now on by default: as a session nears automatic compaction,
  the summary is written in the background so the next prompt doesn't wait
  for it. Turn it off with `compaction.background: false`; a background
  summary that is never used still costs tokens. The
  `experimental.background_compaction` setting is removed."
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.3.1)).
  v2.4.5 (2026-12-04) describes MCP servers staying usable through dropped
  connections and ends "The `mcp_resilience` flag was removed."; the flag was
  "Added experimental" in v2.4.4 (2026-12-03)
  ([v2.4.5](https://github.com/anomalyco/opencode/releases/tag/v2.4.5),
  [v2.4.4](https://github.com/anomalyco/opencode/releases/tag/v2.4.4)).
  v2.4.4 "Enabled each model's recommended API from `models.dev` by default
  and removed the `recommended_api` flag."
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.4)).
  v2.3.1 also made the new icon set the default, removed the **New icons**
  experiment, and moved **Collapse long messages** out of experimental
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.3.1)).
- Evidence and conditions: background compaction was already present in
  v2.2.7 (2026-11-10), which fixed a defect "With `background_compaction` on"
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.7)).
  `mcp_resilience` existed as a flag for one release, about two days.
- Source quality and rationale: limited; vendor summaries. The background
  compaction entry states its benefit and its token cost; the others describe
  the resulting behaviour only.
- Independent reproduction: not applicable.
- Applicability: here, removing a flag usually means promoting what it
  guarded, not retiring the behaviour.
- Limitations and unknowns: what evidence decided each promotion.
- Relations: none.

### A speed selector was removed two weeks after it shipped, with no reason

- Author's claim, source and locator: v2.4.1 (2026-11-23) added, "With
  `experimental.model_speeds` enabled", `/speed` and `/fast` commands that
  "list the current model’s service tiers and relative prices" and a speed
  dropdown ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.1)).
  v2.4.6 (2026-12-08): "Remove the experimental `model_speeds` flag, `/speed`
  and `/fast` commands, and speed selector."
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)).
- Evidence and conditions: no successor or reason is named.
- Source quality and rationale: limited.
- Independent reproduction: not applicable.
- Applicability: an experiment ended behind its flag.
- Limitations and unknowns: why it ended; pull request #68766 was not read.
- Relations: none.

### Other removals name a replacement or nothing

- Author's claim, source and locator: v2.2.0 (2026-10-27) "The OpenCode
  GitHub Action is no longer published. Remove it from your workflows."
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.0)).
  v2.2.1 (2026-10-29) removed the fal, Black Forest Labs, Replicate and
  Stability providers
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.1)).
  v2.2.7 (2026-11-10) "The model picker no longer has a **Usage** action; use
  `/usage` instead."
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.7)).
  v2.3.1 "Removed time to first token (ttft) from the assistant message
  footer." ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.3.1)).
- Evidence and conditions: examples, not a complete classification.
- Source quality and rationale: limited.
- Independent reproduction: not applicable.
- Applicability: one product's user-facing surfaces.
- Limitations and unknowns: reasons, where none is given.
- Relations: none.

### One relocation states a token saving

- Author's claim, source and locator: v2.4.2 (2026-11-26) "`generate_image`
  and `generate_video` run inside Code Mode instead of as top-level tools, so
  their definitions no longer add about 700 tokens to every request."
  ([release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.2)).
- Evidence and conditions: a vendor estimate of prompt tokens, not a
  measured effect on results.
- Source quality and rationale: limited; the figure is approximate and
  unexplained.
- Independent reproduction: not applicable.
- Applicability: tool definitions moved out of every request.
- Limitations and unknowns: whether the move changed tool use or accepted
  results. Prompt tokens are a proxy for cost, not the outcome.
- Relations: none.

## Findings

OpenCode's notes most often remove a flag by promoting its behaviour to the
default. They describe what remains and occasionally its cost in tokens, but
rarely say why something was removed.
