# OpenCode host tuning across a major upgrade

Topics: [Cost and models](../TOPICS.md#cost-and-models),
[State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
[The landscape](../TOPICS.md#the-landscape)

## Context

From mid-2026 one developer ran many [OpenCode](../concepts/glossary.md#opencode) sessions in parallel on one
Linux host with about 16 CPUs. Typical counts were 5 to 10 or more sessions,
and in December 2026 about 15. Most Anthropic model traffic counted against a
usage-limited subscription plan, not per-token API billing. The goals were to
stay within the plan's limits, keep the host responsive and avoid lost or hung
sessions.

The host recorded each tuning choice in a private decision record, mostly
while running OpenCode 1.x. By December 2026 the host ran OpenCode 2.5.1, and
its configuration had been converted mechanically from the 1.x configuration.
On 2026-12-14 an agent rechecked one summary of the setup claim by claim
against the decision records, the live host and the public sources linked
below. Measurements here are rounded; the underlying records are private.

## Choices and rationale

| Choice | Original rationale |
|---|---|
| Keep OpenCode's `compaction.prune` off | Pruning rewrote old tool output inside the cached prompt prefix and forced a full cache rewrite (see the example below). |
| Enable Code Mode with an environment flag | A 1.17 trial reduced MCP tool schemas in the prompt by about 88%. |
| Give each project its own data directory through a launcher wrapper | Concurrent sessions sharing one SQLite database hung for minutes. Related upstream reports describe concurrent-session crashes on a busy database ([opencode#21215](https://github.com/anomalyco/opencode/issues/21215)) and memory growth from mapping the database file ([#22429](https://github.com/anomalyco/opencode/issues/22429)). |
| Run each MCP server once under a shared supervisor | Avoid one server process per session per server; one place injects credentials. |
| Turn off OpenCode language servers and formatters | Each session started its own language servers. The 1.x formatter ran inside edits, swallowed errors, and reported a diff that did not match the file on disk. |
| Admit test runs through a host-wide queue | Unthrottled pre-push suites drove the load average to about 45, with more than 30 test workers. |

Each choice made sense for the version and the measurements at the time. This
note does not record which alternatives were considered. Upstream pull
requests for per-session database sharding
([#21579](https://github.com/anomalyco/opencode/pull/21579)) and for
overriding the data directory
([#8963](https://github.com/anomalyco/opencode/pull/8963)) closed unmerged.

## Example: pruning tool output multiplied cache writes

### Situation

On OpenCode 1.18, the host had enabled `compaction.prune` to save context.
The plan's limits ran out much earlier in the week than expected.

### Action

The host recorded per-call token classes for about 30,000 Anthropic calls over
about three weeks, then traced the prune code path in the installed binary.

### Observed consequence

Cache writes made up about 96% of all tokens other than cache reads. About 12%
of calls carried about 94% of all cache-write tokens. Each large write
coincided with a collapse in cache reads. In the busiest session, about 96% of
those invalidations followed a prune. Each prune removed at least 20,000 tokens
of context, and the next call rewrote a 200,000–350,000-token prefix: roughly
10 to 17 tokens written per token removed. The host turned prune off.

The decision treated cache reads as free against the plan. That premise came
from the [API rate-limit rule](../library/anthropic-api-rate-limits.md#default-api-input-limits-count-cache-writes-but-not-cache-reads),
not from published plan accounting. Anthropic's plan guidance says cached
content
["counts less"](../library/anthropic-usage-limit-best-practices.md#claude-plan-usage-limits-count-cached-project-content-less-not-zero),
not that it counts nothing. The write-volume measurement stands; how much the
plan meter saved is unknown.

## Example: a Code Mode flag the new version ignored

### Situation

The host's launcher wrapper exported `OPENCODE_EXPERIMENTAL_CODE_MODE=true`.
Its decision records said that only MCP tools move into Code Mode, while plugin
and built-in tools keep full schemas in the prompt.

### Action

The agent searched the installed OpenCode 2.5.1 binary for the variable name
and compared the session's Code Mode catalog with the
[v2.5.1 source](../library/opencode-v2-5-1-source.md).

### Observed consequence

The binary did not contain the variable name. Code Mode ran anyway, because
v2.5.1 enables it unless permissions deny `execute`
([source](../library/opencode-v2-5-1-source.md#code-mode-is-on-unless-permissions-deny-execute)).
The flag, and the wrapper's switch for turning Code Mode off, no longer did
anything. The session's catalog contained a plugin tool and OpenCode's own
session tools, while other plugin tools stayed at top level. Placement now
depends on each tool's registration
([source](../library/opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode)).
The 88% figure came from OpenCode 1.17 with a proxy tokenizer and about 50
tools; nobody had measured the 2.x catalog.

## Example: settings whose subject was removed

### Situation

The converted 2.x configuration still disabled language servers and
formatters. The prune setting had been dropped from the live file, but the
configuration backup and decision record still required it.

### Action

The agent checked each setting against the v2.5.1 source.

### Observed consequence

Version 2.5.1 has no prune setting; its normalizer drops the key with only a
diagnostic
([source](../library/opencode-v2-5-1-source.md#compaction-has-no-prune-setting)).
It has no language-server runtime, and its formatter computes the reported
diff after formatting
([source](../library/opencode-v2-5-1-source.md#file-edits-report-the-diff-after-formatting-and-the-lsp-runtime-is-absent)).
The settings remained harmless. Their recorded rationale no longer described the
running system: two of the formatter concerns, and the whole prune mechanism,
were 1.x behavior.

The same check found two smaller discrepancies. The decision records gave a
higher CPU count than the host had. A summary had called the plugin count
"about a dozen"; the configuration loaded nearly 20.

## Outcome and cost

The project-database split, the shared MCP supervisor and the test queue still
matched their recorded rationale. The live check showed one supervisor process
per server serving about 15 sessions. The prune, Code Mode, language-server and
formatter rationales had gone stale after the upgrade. Nothing visible failed,
so the staleness surfaced only through a claim-by-claim check.

Nobody applied acceptance criteria to the setup as a whole. Human effort,
total cost and quality effects are unknown. The prune measurement shows token
volume, not plan consumption.

## Uncertainty and follow-up

- How the subscription plan counts cache reads and writes is unpublished.
- Cache-write share and Code Mode catalog size on 2.x have not been measured.
- Whether the context cap chosen alongside prune still pays off on 2.x is
  unknown.
- Revisit after the next OpenCode release, or if Anthropic publishes plan
  token accounting.

## Derived lessons

- [Recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md):
  the Code Mode and settings examples support it.
- [Judge prompt-cache savings by the meter that limits you](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md):
  the pruning example supports it and also qualifies it, because the plan
  meter itself is unknown.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
lists the pruning that multiplied cache writes as a reversed change under
parallel sessions moving cost onto shared resources.
