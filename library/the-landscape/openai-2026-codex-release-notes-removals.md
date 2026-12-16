+++
id = "openai-2026-codex-release-notes-removals"
title = "Codex CLI release notes: removals and deprecations, rust-v0.152.0 to rust-v0.178.0"
source = "OpenAI. Codex CLI GitHub release notes, openai/codex, tags rust-v0.152.0 (2026-09-01) to rust-v0.178.0 (2026-12-15). https://github.com/openai/codex/releases"
kind = "vendor release notes"
date = "2026-12-15"
topics = ["the-landscape"]
related = []
+++

# Codex CLI release notes: removals and deprecations, rust-v0.152.0 to rust-v0.178.0

## Scope and currency

- Source date: the 48 non-prerelease GitHub releases visible on 2026-12-16:
  47 CLI releases from rust-v0.152.0 (2026-09-01) to rust-v0.178.0
  (2026-12-15) and one Python SDK release, python-v0.154.0. Earlier releases
  were not listed by the query and were not read. The repository's
  [`CHANGELOG.md`](https://github.com/openai/codex/blob/ff3e811ce13dde4bde497c60014bd83809e02346/CHANGELOG.md)
  points to the releases page.
- Last checked: 2026-12-16 UTC. Each release body was fetched with
  `gh release view` and searched for "removed", "remove", "deprecat",
  "revert" and "no longer".
- Each release has summary sections (New Features, Bug Fixes, Documentation,
  Chores) and a full list of merged pull requests. Many "Remove" lines in the
  pull-request lists concern tests, helpers or internal code and are not
  counted here.
- Stale triggers: releases after rust-v0.178.0.
- Topics: [The landscape](../../TOPICS.md#the-landscape).

## Evidence

All claims are vendor release text. None gives usage data, defect counts or a
measured cost behind a removal, so the outcome measure for each is unknown. Pull-request
descriptions, which may give reasons, were not read.

### Summary entries name a successor but not a reason

- Author's claim, source and locator: rust-v0.175.0 (2026-12-09) "Removed the
  legacy `codex cloud` and `codex apply` commands. Use `codex exec --cloud`
  for non-interactive Cloud runs." and "Deprecated `-c` and `--config` and
  restricted them to legacy configuration keys. Use dedicated flags or
  `config.toml` for other settings."
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.175.0)).
  rust-v0.163.0 (2026-10-15): "Codex now uses its standard shell executor and
  no longer bundles a patched `zsh`. Configurations using the retired shell
  flags receive a migration notice."
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.163.0)).
  rust-v0.172.0 (2026-11-24): "Code Mode now uses gRPC for all host
  connections. The `code_mode_host_grpc` setting is deprecated."
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.172.0)).
- Evidence and conditions: each entry names what replaces the removed surface;
  none says why it was removed.
- Source quality and rationale: limited; vendor summaries.
- Independent reproduction: not applicable.
- Applicability: user-facing commands and settings of one CLI.
- Limitations and unknowns: when the removed commands were added is outside
  the releases read.
- Relations: none.

### Some removals give neither a reason nor a successor

- Author's claim, source and locator: rust-v0.159.0 (2026-09-29) "Removed
  automatic follow-up prompt suggestions and the `tui.prompt_suggestions`
  setting." and "Removed the bundled `plugin-creator` skill."
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.159.0)).
  rust-v0.154.0 (2026-09-09): "The deprecated `codex mcp-server` entry point
  is no longer available."
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.154.0)).
- Evidence and conditions: summary entries only.
- Source quality and rationale: limited.
- Independent reproduction: not applicable.
- Applicability: as above.
- Limitations and unknowns: the linked pull requests (#48621, #48604, #42993)
  were not read.
- Relations: none.

### Several features were retired in stages across releases

- Author's claim, source and locator: personality styles. rust-v0.156.0
  (2026-09-22) lists "#44935 Remove personality selection from the TUI" and
  "#45809 Retire the personality feature flag and document deprecated
  settings", and its summary says deprecated `friendly` and `pragmatic`
  settings "no longer select response styles"
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.156.0)).
  rust-v0.161.0 lists "#49876 Remove personality plumbing from the TUI" and
  rust-v0.162.0 lists "#51223 Remove legacy personality template metadata"
  ([v0.161.0](https://github.com/openai/codex/releases/tag/rust-v0.161.0),
  [v0.162.0](https://github.com/openai/codex/releases/tag/rust-v0.162.0)).
  Detached review delivery: "#42602 Deprecate detached review delivery" in
  rust-v0.154.0, then "#57667 Remove detached delivery from `review/start`" in
  rust-v0.166.0 (2026-10-29)
  ([v0.154.0](https://github.com/openai/codex/releases/tag/rust-v0.154.0),
  [v0.166.0](https://github.com/openai/codex/releases/tag/rust-v0.166.0)).
- Evidence and conditions: pull-request titles in the release lists.
- Source quality and rationale: limited; titles, not descriptions.
- Independent reproduction: not applicable.
- Applicability: shows deprecation preceding removal by about seven weeks
  for review delivery and over several releases for personality styles.
- Limitations and unknowns: why the features were retired.
- Relations: none.

### Experiments, features and warnings were removed without stated results

- Author's claim, source and locator: rust-v0.174.0 (2026-12-04) lists
  "#63993 Remove the shadow skill ranking experiment"
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.174.0));
  rust-v0.173.0 lists "#62808 Remove model-selected Search MCP routing"
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.173.0));
  rust-v0.164.0 lists "#55355 Remove the long-thread accuracy warning after
  compaction"
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.164.0));
  rust-v0.162.0 lists "#51329 Remove partial-history subagent forks"
  ([release notes](https://github.com/openai/codex/releases/tag/rust-v0.162.0)).
- Evidence and conditions: pull-request titles only; the experiment's result
  is not published in the release.
- Source quality and rationale: limited.
- Independent reproduction: not applicable.
- Applicability: these touch skill selection, tool routing, compaction
  warnings and subagent context, which Atlas compares elsewhere.
- Limitations and unknowns: whether any outcome measurement informed the
  removals.
- Relations: none.

## Findings

Codex's release summaries describe removals as migrations: what to use
instead. Over these releases no summary entry states why a feature went,
and removals of experiments carry no reported result.
