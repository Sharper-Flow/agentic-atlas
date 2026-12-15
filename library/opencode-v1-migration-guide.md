+++
id = "opencode-v1-migration-guide"
title = "OpenCode V1 to V2 migration guide: the design reasons it states"
source = "https://opencode.ai/docs/migrate-v1/"
kind = "vendor documentation"
date = ""
topics = ["the-landscape", "decision-governance", "context"]
related = ["opencode-2-0-announcement", "opencode-v2-5-1-source"]
+++

# OpenCode V1 to V2 migration guide: the design reasons it states

## Scope and currency

- Source date: unknown. The page is undated documentation. Last checked:
  2026-12-15, when 2.5.1 was the current release.
- Author: not stated. The OpenCode team at Anomaly maintains the page.
- Stale triggers: a revision of the page, or a later release.
- Topics: [The landscape](../TOPICS.md#the-landscape),
  [Decision governance](../TOPICS.md#decision-governance) and
  [Context](../TOPICS.md#context).
- The guide mainly lists what changed. This record keeps its design reasons
  and flags consequential gaps. The team's fuller account
  is in the [2.0 announcement](opencode-2-0-announcement.md).

## Evidence

Each reason is documentation without a named author or method. It is the
vendor's account of its own design.

### Ordered permission rules make precedence and exceptions explicit

- Author's claim, source and locator: "V2 uses one ordered `permissions`
  array, making precedence and exceptions explicit"
  ([Permissions and tools](https://opencode.ai/docs/migrate-v1/#permissions-and-tools)).
  V1 grouped permission rules by tool.
- Product check: the [permissions page](https://opencode.ai/docs/permissions/):
  "The last matching rule wins". "Lower-priority configuration is loaded
  first, global rules are appended next, and agent rules are appended last."
- Source quality and rationale: limited. The reason is stated in one clause.
- Independent reproduction: not applicable.
- Applicability: OpenCode 2.0 and later.
- Limitations and unknowns: the guide does not say what went wrong with
  grouping by tool.
- Relations: none.

### Administered restrictions belong in policies because settings cannot stop users adding things

- Author's claim, source and locator: "Overriding a setting cannot stop users
  from adding providers, MCP servers, agents, or plugins, so express
  admin-enforced restrictions as `policies` rather than ordinary settings such
  as `permissions`." ([Configuration](https://opencode.ai/docs/migrate-v1/#configuration)).
- Product check: the [policies page](https://opencode.ai/docs/policies/):
  policies can tighten permissions or provider access without prompting.
  For example, a repository cannot lift a provider deny from global policy.
- Source quality and rationale: limited. No bypass is described.
- Independent reproduction: not applicable.
- Applicability: OpenCode 2.0 and later, for administrators who manage other
  users' installations.
- Limitations and unknowns: the policies page notes that policies "do not
  sandbox plugin code".
- Relations: none.

### A compaction buffer set as a share of the model window fits models with different window sizes

- Author's claim, source and locator: V2 "also accepts a percentage of the
  model's window", which "fits models with different window sizes"
  ([Compaction](https://opencode.ai/docs/migrate-v1/#compaction)). V1's
  `reserved` value was a token count.
- Product check: the [compaction page](https://opencode.ai/docs/compaction/):
  `buffer` defaults to `"15%"`, at least 16k tokens.
- Source quality and rationale: limited. The reason is stated in one clause.
- Independent reproduction: not applicable.
- Applicability: OpenCode 2.0 and later.
- Limitations and unknowns: no effect on cost or quality is reported.
- Relations: none.

### Supported V1 behavior should keep working and a failure is a compatibility bug

- Author's claim, source and locator: V2 normalizes supported legacy settings
  in memory, without rewriting their files ([Use your existing configuration](https://opencode.ai/docs/migrate-v1/#use-your-existing-configuration)).
  "If supported
  behavior described in this guide stops working in V2, treat it as a
  compatibility bug rather than an expected migration requirement."
  ([Breaking changes](https://opencode.ai/docs/migrate-v1/#breaking-changes)).
- Evidence and conditions: the guide names three intentional breaks: plugins,
  the server API and terminal client configuration.
- Product check: none. This is a compatibility commitment.
- Source quality and rationale: limited. The commitment is stated; its
  coverage is not measured.
- Independent reproduction: not applicable.
- Applicability: OpenCode 2.0 and later.
- Limitations and unknowns: how a user reports and resolves a compatibility
  bug is outside this record.
- Relations: none.

### Accepted but ignored settings warn instead of looking active

The guide says V2 warns about unsupported legacy fields
[so they are not mistaken for active configuration](https://opencode.ai/docs/migrate-v1/#accepted-but-unsupported-fields).
The [v2.5.1 source reading](opencode-v2-5-1-source.md#compaction-has-no-prune-setting)
supports this for `compaction.prune`: the normalizer omits it and records a
diagnostic. The guide does not show whether users notice warnings, and
accepting a field does not imply a warning in every case. The guide lists
`lsp` separately as accepted and preserved without a V2 runtime.

### Native names clarify intent without requiring wholesale conversion

The guide presents [native V2 configuration](https://opencode.ai/docs/migrate-v1/#ask-opencode-to-migrate)
as a more explicit and ergonomic option. It describes the
[agent fields](https://opencode.ai/docs/migrate-v1/#agents-and-modes) as more
consistent with the rest of V2 and calls [`buffer`](https://opencode.ai/docs/migrate-v1/#compaction)
a clearer name for reserved context. These are the vendor's design
judgments, not measured improvements in usability.

## Findings

### What the guide does not explain

The guide documents these changes without a reason:

- V2 allows access to paths outside the project by default; V1 asked.
- Todos are off by default.
- The `lsp` setting is accepted, but V2 "does not run language servers, expose
  LSP tools, or produce LSP diagnostics". The absent language-server runtime
  also appears in the
  [v2.5.1 source reading](opencode-v2-5-1-source.md#file-edits-report-the-diff-after-formatting-and-the-lsp-runtime-is-absent).
  The [open port tracker](https://github.com/anomalyco/opencode/issues/38528)
  describes work to restore the capability, not a decision to remove it permanently.
- The guide names token-budget retention and checkpoint-based compaction as
  replacements for V1 `tail_turns` and `prune`, but gives no reason for
  retiring those fields.
- The V1 experimental fields `batch_tool`, `primary_tools`,
  `continue_loop_on_deny` and `openTelemetry` are ignored.

Missing evidence is not evidence that no reason exists. The V1 documentation
checked does not describe what those four fields did.
