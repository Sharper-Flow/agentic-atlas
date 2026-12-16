+++
id = "anthropic-2026-claude-code-changelog-removals"
title = "Claude Code changelog: removals, deprecations and reverts"
source = "Anthropic. Claude Code CHANGELOG.md, anthropics/claude-code at commit 6db6a63d593b8ec418e01b68639f16b63ca2f21c. https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md"
kind = "vendor changelog"
date = "2026-12-15"
topics = ["the-landscape"]
related = ["cherny-2026-building-claude-code"]
+++

# Claude Code changelog: removals, deprecations and reverts

## Scope and currency

- Source date: commit `6db6a63d593b8ec418e01b68639f16b63ca2f21c`, committed
  2026-12-15. The changelog covers versions 0.2.21 to 2.1.348 in 460 version
  sections and gives no release dates.
- Last checked: 2026-12-16 UTC. The whole file (13,655 lines) was read for
  entries whose text starts with "Removed", "Deprecated" or "Reverted"; there
  are 53, 11 and 11 of them. Removals worded another way, such as "Changed …
  no longer", were not counted, so this is a partial inventory of removals.
- Stale triggers: later changelog entries that restore or remove the features
  below.
- Topics: [The landscape](../../TOPICS.md#the-landscape).

## Evidence

All claims are the vendor's own one-line release entries. They say what
changed and sometimes why, such as a harm a revert names; none gives usage
data, defect counts or measured cost behind a decision. The outcome measure
for each removal is therefore unknown.

### A retry added in 2.1.326 was removed in 2.1.329 and restored in 2.1.330

- Author's claim, source and locator: 2.1.326 "Fixed an error when
  `max_tokens` exceeded the model's limit: Claude Code now retries the request
  with the maximum the Anthropic API reports"
  ([line 2650](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L2650)).
  2.1.329 "Removed 2.1.326's automatic retry at the limit named in a
  `max_tokens` error; behind a gateway whose model takes fewer output tokens,
  set `CLAUDE_CODE_MAX_OUTPUT_TOKENS` to that limit"
  ([line 2256](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L2256)).
  2.1.330 "Reverted 2.1.329's removal of the automatic retry when `max_tokens`
  exceeds a model's or gateway's limit"
  ([line 2085](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L2085)).
- Evidence and conditions: three consecutive entries within four versions. The
  removal names a workaround, not a reason; the revert gives neither.
- Source quality and rationale: limited; terse vendor entries with no dates or
  linked discussion.
- Independent reproduction: not applicable.
- Applicability: shows that one removal was reversed one release later; it
  does not show why either change was made.
- Limitations and unknowns: the cause of the removal and of the revert.
- Relations: none.

### Four of eleven reverts state the harm the reverted change caused

- Author's claim, source and locator: 2.1.339 reverted a fix "because it could
  make Claude start again after you pressed Stop"
  ([line 633](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L633));
  2.1.260 reverted applying `Read()` deny rules to Bash arguments because "it
  denied `npm run build` under a `Read(./**/build/**)` rule in every mode and
  made `cd … && grep` prompt even in auto mode"
  ([line 7411](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L7411));
  2.1.111 reverted a cap on fallback retries because "it traded long waits for
  more outright failures during API overload"
  ([line 10595](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L10595));
  2.0.61 reverted multiple terminal clients in VS Code "due to responsiveness
  issues"
  ([line 12611](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L12611)).
- Evidence and conditions: the other seven "Reverted" entries describe the
  restored behaviour or say nothing about cause; for example 2.1.233 says "a
  narrower version will return in a later release"
  ([line 8145](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8145)).
  The classification is the curator's reading of each line.
- Source quality and rationale: limited; the stated harms are the vendor's
  descriptions, without counts.
- Independent reproduction: not applicable.
- Applicability: a reverted change is the clearest public record of a cost the
  maintainers accepted as decisive.
- Limitations and unknowns: changes reverted without an entry are invisible.
- Relations: none.

### Three permission-check tightenings were reverted within one to five versions

- Author's claim, source and locator: besides the `Read()` deny-rule revert
  above, 2.1.273 "Reverted a 2.1.268 change that checked Read and Edit deny
  rules on Bash lines the permission checker can't analyze (`eval`, `env -C`);
  commands like `time -p make build` prompt again instead of being denied"
  ([line 6833](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L6833)),
  and 2.1.233 "Reverted the 2.1.232 Bash permission changes for Cygwin-style
  symlinks on Windows and for input redirections (`< file`)"
  ([line 8145](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8145)).
- Evidence and conditions: each tightening lasted one to five versions. Only
  the 2.1.260 entry names the commands it wrongly blocked; 2.1.273 names the
  resulting behaviour.
- Source quality and rationale: limited; vendor entries without incident
  counts.
- Independent reproduction: not applicable.
- Applicability: permission rules over shell commands in one harness.
- Limitations and unknowns: whether the narrower version promised in 2.1.233
  shipped was not checked; permission tightenings that stayed are not counted.
- Relations: none.

### Removals were often startup notices, tips and stale text

- Author's claim, source and locator: 15 of the 53 "Removed" entries remove a
  startup notice, tip, hint, banner, toast or repeated message, for example
  "Removed startup notification noise for unauthenticated org-registered
  claude.ai connectors"
  ([line 11555](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L11555))
  and "Removed the startup tip suggesting you create custom subagents"
  ([line 8197](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8197)).
  Others remove text described as "outdated", "stale", "misleading" or
  "redundant"
  ([line 8257](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8257),
  [line 9922](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L9922),
  [line 12067](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L12067),
  [line 8117](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8117)).
- Evidence and conditions: the count of 15 is a keyword match on startup,
  notice, tip, hint, banner, toast, noise and repeated messages, checked by
  reading each match.
- Source quality and rationale: limited; a curator's classification of
  one-line entries.
- Independent reproduction: the count can be repeated from the pinned file.
- Applicability: interface text in one product.
- Limitations and unknowns: whether users noticed or cared is not reported.
- Relations: none.

### Removed features and limits rarely state why; some name a successor

- Author's claim, source and locator: entries that name a successor include
  removing the `/agents` wizard ("ask Claude to create or manage subagents, or
  edit `.claude/agents/` directly",
  [line 9013](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L9013)),
  the TaskOutput tool, deprecated in 2.1.83 and removed in 2.1.277 in favour of
  `Read`
  ([line 11195](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L11195),
  [line 6576](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L6576)),
  and the `#` memory shortcut ("tell Claude to edit your CLAUDE.md instead",
  [line 12542](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L12542)).
  Few entries give a cause: deprecating `/output-style` because "Output style
  is now fixed at session start for better prompt caching"
  ([line 11469](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L11469)),
  removing commands from auto-allow for "DNS cache privacy"
  ([line 10971](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L10971)),
  and "Removed ultraplan feature" with no explanation
  ([line 8366](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8366)).
  Two removed limits were on subagents: a 200-subagent cap and a one-hour
  limit on subagents' background commands
  ([line 8312](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L8312),
  [line 7430](https://github.com/anthropics/claude-code/blob/6db6a63d593b8ec418e01b68639f16b63ca2f21c/CHANGELOG.md#L7430)).
- Evidence and conditions: examples, not a complete classification.
- Source quality and rationale: limited; vendor entries.
- Independent reproduction: not applicable.
- Applicability: one product's user-facing changes.
- Limitations and unknowns: the reasons for removals without a stated cause;
  internal changes absent from the changelog.
- Relations: **extends**
  [Cherny's account of deleting prompt text](cherny-2026-building-claude-code.md#claude-codes-team-reports-deleting-80-of-the-system-prompt-for-opus-5)
  (chapter 03:21 against the entries above): the interview describes removing
  prompt instructions by retesting; the changelog shows removal of features,
  limits and interface text, with reasons rarely recorded.

## Findings

Read as a record of removals, the changelog shows what went and sometimes what
replaced it, rarely why. The clearest reasons appear in reverts, where an
entry names the harm the reverted change caused.
