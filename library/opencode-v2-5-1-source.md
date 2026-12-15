+++
id = "opencode-v2-5-1-source"
title = "OpenCode v2.5.1 source: Code Mode placement, compaction and file edits"
source = "https://github.com/anomalyco/opencode/tree/d98c6c183c72d0f9aa66108721b2a27c04936df2"
kind = "source code"
date = ""
topics = ["the-landscape", "context", "cost-and-models", "security-and-trust"]
related = ["charcoal-tool-surface"]
+++

# OpenCode v2.5.1 source: Code Mode placement, compaction and file edits

## Scope and currency

- Source date: unknown. Tag `v2.5.1` is commit
  `d98c6c183c72d0f9aa66108721b2a27c04936df2`.
- Last checked: 2026-12-14. A research helper reported that the default
  branch at `28928060cb8f1de2d6a44ac28106755575f8c060` gives the same answers for
  these claims. Atlas read the v2.5.1 lines quoted below. The permission
  evaluation section was checked on 2026-12-15 at the same tag; the default-branch
  comparison does not cover it.
- Version and environment: OpenCode core and schema packages. Desktop and Rust
  clients were not searched.
- Stale triggers: any later OpenCode release, especially changes to
  `packages/core/src/tool.ts`, the compaction schema, the file-write path,
  `packages/core/src/permission/policy.ts`, `packages/core/src/util/wildcard.ts`
  or `packages/core/src/shell/permissions.ts`.
- Topics: [The landscape](../TOPICS.md#the-landscape),
  [Context](../TOPICS.md#context), [Cost and models](../TOPICS.md#cost-and-models),
  [Security and trust](../TOPICS.md#security-and-trust).

## Evidence

### Code Mode is on unless permissions deny `execute`

- Source and locator: `codeModeAvailable` returns
  `!PermissionPolicy.isActionDenied(policy, "execute")`
  ([tool.ts lines 912–913](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool.ts#L912-L913)),
  and the request's tool snapshot uses that value
  ([line 623](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool.ts#L623)).
- Evidence and conditions: source reading. The V1 docs list an environment
  variable, `OPENCODE_EXPERIMENTAL_CODE_MODE`
  ([v1 cli.mdx line 811](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/services/site/src/docs/v1/content/cli.mdx#L811)).
  A research helper's repository code search found that name only there.
  A v2.5.1 binary inspected on one host contained no such string; see the
  [experience](../experiences/opencode-host-tuning-across-a-major-upgrade.md#example-a-code-mode-flag-the-new-version-ignored).
- Source quality and rationale: strong; this is the implementation.
- Independent reproduction: not applicable to a source reading. The binary
  check is one observation on one host.
- Applicability: v2.5.1. The separate `full_codemode` flag controls further
  Code Mode features and is not covered here.
- Limitations and unknowns: the search for the old variable name relied on
  code search, which can miss generated or vendored text.
- Relations: supports
  [host configuration changes what loads](charcoal/charcoal-tool-surface.md#host-configuration-changes-what-loads)
  — the Charcoal report calls Code Mode the OpenCode default, and this source
  shows the default for v2.5.1.

### Each tool's registration, not its origin, decides whether it enters Code Mode

- Source and locator: a tool goes into the Code Mode catalog when Code Mode is
  available, `defaultCodeMode(tool)` holds and the request does not keep the
  tool direct
  ([tool.ts lines 634–642](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool.ts#L634-L642)).
  `defaultCodeMode` is `tool.options?.codemode !== false`
  ([runtime.ts line 384](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool/runtime.ts#L384)).
- Evidence and conditions: native session and worktree tools register with
  `codemode: true` or an options object such as `{ pinned: true }`, for
  example `worktree_create`
  ([opencode.ts line 193](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool/plugin/opencode.ts#L193)).
  The subagent tool registers with `codemode: false`
  ([subagent.ts line 76](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool/plugin/subagent.ts#L76)).
  Plugin and MCP tools follow the same rule.
- Source quality and rationale: strong; this is the implementation.
- Independent reproduction: unknown.
- Applicability: v2.5.1. The claim that only MCP tools collapse into Code Mode
  does not hold for this version: a plugin tool without `codemode: false`
  enters the catalog, and a tool that sets it stays a full top-level schema.
- Limitations and unknowns: Atlas did not trace every producer of the
  per-request keep-direct set.
- Relations: none beyond the record above.

### Compaction has no prune setting

- Source and locator: the v2 compaction schema accepts `auto`, `background`,
  `keep` and `buffer`
  ([compaction.ts lines 16–27](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/schema/src/config/compaction.ts#L16-L27)).
  The config normalizer handles a `prune` key with `unsupportedIfPresent`
  ([normalize.ts line 400](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/config/normalize.ts#L400)),
  which records the diagnostic "omitted unsupported legacy setting"
  ([lines 859–862](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/config/normalize.ts#L859-L862)).
- Evidence and conditions: the V1 docs described `prune` as "Remove old tool
  outputs to save tokens (default: `false`)"
  ([v1 config.mdx line 741](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/services/site/src/docs/v1/content/config.mdx#L741)).
  In v2.5.1 the replacement text "[Old tool result content cleared]" appears in
  the V1 data migration
  ([v1-migration.bun.ts line 1074](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/database/v1-migration.bun.ts#L1074)).
  A research helper's repository search found no runtime use.
- Source quality and rationale: strong for the schema and normalizer;
  moderate for the absence of runtime rewriting, which rests on a text search.
- Independent reproduction: unknown.
- Applicability: a V1 configuration that set `prune` loses the key on V2 with
  only a diagnostic, and the behavior it controlled no longer exists.
- Limitations and unknowns: retention and cleanup paths were not fully
  audited for deletion of tool results.
- Relations: none.

### File edits report the diff after formatting, and the LSP runtime is absent

- Source and locator: the edit tool commits the file, reads the formatted
  result, and reuses its pre-write preview only when formatting changed
  nothing; otherwise it computes the diff from the formatted text
  ([edit.ts lines 376–382](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool/plugin/edit.ts#L376-L382)).
  Edit and write both carry the comment "TODO: Add LSP notification and
  diagnostics after LSP runtime exists"
  ([edit.ts line 274](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool/plugin/edit.ts#L274),
  [write.ts line 31](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/tool/plugin/write.ts#L31)).
- Evidence and conditions: built-in formatters register only when the
  `formatter` setting is configured
  ([config/plugin/formatter.ts lines 29–40](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/config/plugin/formatter.ts#L29-L40)).
  Formatting still runs inside the tool call before it returns.
- Source quality and rationale: strong; this is the implementation.
- Independent reproduction: unknown.
- Applicability: v2.5.1. A concern that the reported diff differs from the
  file on disk was valid for earlier code and does not apply here. An `lsp`
  setting has no runtime to act on in this version.
- Limitations and unknowns: formatter error handling was not reviewed.
- Relations: none.

### Permission evaluation uses the last matching rule within an override layer

At the pinned v2.5.1 commit, the [permission policy](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/permission/policy.ts#L64-L95) describes override layers as ordered defaults, agent, then session. It appends override rules, and [evaluation](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/permission/policy.ts#L104-L147) uses the last rule matching both action and resource. No match defaults to `ask`. A fallback layer can settle `ask`, but cannot override a primary `allow` or `deny`; for multiple resources, any deny wins over ask and allow.

The [wildcard matcher](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/util/wildcard.ts#L3-L14) matches the whole normalized string: `*` matches any sequence, `?` one character, and a trailing space-star also matches the bare prefix. For shell requests, the [scanner supplies parsed command resources](https://github.com/anomalyco/opencode/blob/d98c6c183c72d0f9aa66108721b2a27c04936df2/packages/core/src/shell/permissions.ts#L28-L62), not necessarily the entire original command as one string. If scanning fails and the policy can yield a shell deny, the request fails as unverifiable; without a deny, the original command becomes a resource for approval.

Source quality is strong for these functions and their explicit call path. Independent runtime reproduction is unknown. The exact construction of resource strings and the full configuration merge from global settings to agent profiles were not traced, so do not infer that a deny pattern matches every shell spelling or that a profile always overrides every global configuration rule. This mechanism extends [Charcoal's enforcement discussion](charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly): enforcement depends on the configured rule and matched resource, and does not establish comparative prompt effectiveness. It also qualifies the general [agent and tool pitfalls proposal](../patterns/agent-pitfalls.md#problem-and-context): check the concrete host permission boundary rather than treating a deny pattern as a universal guarantee.
