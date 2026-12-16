# Harness changelog removals

- Origin: a search on 2026-12-15 and 2026-12-16 (UTC) of three vendors'
  public release histories, using the GitHub CLI (`gh api`, `gh release list`
  and `gh release view`) and public GitHub pages. No paid search service was
  used.
- Search: entries starting "Removed", "Deprecated" or "Reverted" in
  [Claude Code's `CHANGELOG.md`](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md)
  at commit `6db6a63d593b8ec418e01b68639f16b63ca2f21c`; the case-insensitive
  strings "removed", "remove", "deprecat", "revert", "retire" and
  "no longer" in the bodies of Codex CLI releases rust-v0.152.0 to
  rust-v0.178.0 and OpenCode releases v2.2.0 to v2.5.1. Earlier searches by
  a research helper also used "max_tokens", "automatic retry", "codex cloud",
  "exec --cloud", "--config", "model_speeds", "mcp_resilience",
  "recommended_api" and "experimental.background_compaction".
- Limits and exclusions: Codex releases before rust-v0.152.0 were not listed
  by the query; OpenCode's v1 line and other packages were not searched.
  Linked pull requests were not read. Claude Code removals worded other than
  "Removed", "Deprecated" or "Reverted" were not counted. Aider and Cline
  were not investigated, for lack of time.

## Dispositions

- Claude Code changelog at `6db6a63`: curated —
  [Claude Code changelog removals](../library/the-landscape/anthropic-2026-claude-code-changelog-removals.md).
  Introduces a removal-and-restore sequence and four reverts that state the
  harm the reverted change caused.
- [Codex CLI release notes](https://github.com/openai/codex/releases),
  rust-v0.152.0 to rust-v0.178.0: curated —
  [Codex CLI release-note removals](../library/the-landscape/openai-2026-codex-release-notes-removals.md).
  Introduces removals that name successors but not reasons, and experiments
  removed without a stated result.
- [OpenCode release notes](https://github.com/anomalyco/opencode/releases),
  v2.2.0 to v2.5.1: curated —
  [OpenCode release-note removals](../library/the-landscape/opencode-2026-release-notes-removals.md).
  Introduces flags removed as their behaviour became the default.
- [Aider release history](https://github.com/Aider-AI/aider/blob/main/HISTORY.md)
  and [Cline releases](https://github.com/cline/cline/releases): deferred —
  not investigated, for lack of time.

## Knowledge changes

- Qualifies the [convergence synthesis](../syntheses/what-does-harness-convergence-show.md#interpretation-and-limits):
  removals do not supply the missing outcome evidence; they rarely give
  a reason, and the clearest reasons are in reverts.
- Confirms a limit in the
  [harness evolution retrospective](../syntheses/what-the-harness-evolution-selected-for.md#interpretation-and-limits):
  public records show what changed, not accepted results.
- Adds one evidence sentence to
  [the convergence question](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work).
