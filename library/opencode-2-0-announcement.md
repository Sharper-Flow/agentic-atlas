+++
id = "opencode-2-0-announcement"
title = "OpenCode 2.0: why the team redesigned its harness"
source = "https://anoma.ly/notes/opencode-2-0/"
kind = "vendor announcement"
date = "2026-10-12"
topics = ["the-landscape", "orchestration", "context", "state-concurrency-and-recovery"]
related = ["opencode-reloaded", "opencode-v1-migration-guide", "opencode-v2-5-1-source"]
+++

# OpenCode 2.0: why the team redesigned its harness

## Scope and currency

Anomaly published the [launch post](https://anoma.ly/notes/opencode-2-0/) on
2026-10-12, per its [notes index](https://anoma.ly/notes/). Checked 2026-12-15.
The post is direct evidence of the team's stated reasons, not independent
evidence that the changes paid off. It reports no comparative measurements or
reproductions. The linked V2 docs describe shipped interfaces, not outcomes;
recheck those details after a new release.

Topics: [The landscape](../TOPICS.md#the-landscape),
[Orchestration](../TOPICS.md#orchestration), [Context](../TOPICS.md#context),
[State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Make the shared service the default

In **The Service**, Anomaly says V1 already had a client/server design but
mostly power users used the server. V2 starts a shared process by default so
the terminal, web and desktop interfaces work with the same service. Scripts
can discover it automatically, which the team calls useful for scheduled
tasks. The
[CLI docs](https://opencode.ai/docs/cli/#background-service) confirm the
default and document a standalone alternative. The post gives no V1 adoption
figures.

### Rebuild the API around real workflows

In **The API**, Anomaly says the old API grew haphazardly as the team learned
how people use agents. The team revisited user workflows before designing its
replacement. One example: the agent can use the API to move its own session
to a Git worktree. The [session tools](https://opencode.ai/docs/tools/#sessions)
document that operation. The post does not inventory the use cases that
informed the redesign.

### Let models compose tools without loading every schema

In **Code Mode**, Anomaly argues that models can script a series of calls,
pass results between them, and finish in one model round trip rather than
request each call separately. V2 defaults MCP tools to Code Mode so large
catalogs need not put every schema in each prompt. The team says it chose a
small JavaScript interpreter to avoid the complexity of Node.js virtual
machines or embedding QuickJS. The interpreter package can expose both MCP
tools and OpenAPI endpoints as callable functions. The post gives no token,
latency or task-quality measurements.

The [v2.5.1 source reading](opencode-v2-5-1-source.md#code-mode-is-on-unless-permissions-deny-execute)
supports the default and qualifies its reach:
[registration determines tool placement](opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode).

### Let the primary agent keep working during delegation

In **Background Tasks**, Anomaly says newer models are capable orchestrators
and the harness should let them exercise that capability. V2 makes subagents
asynchronous and lets shell calls run in the background too, so the primary
agent can do other work before the results arrive. The announcement also
describes sending a slow foreground job into the background so the user can
keep prompting. The
[V2 tool reference](https://opencode.ai/docs/tools/#subagent) documents the
child-session behavior; the [V1 CLI reference](https://opencode.ai/v1/docs/cli/)
lists background subagents as experimental. Neither source establishes better
outcomes or lower supervision costs.

### Make the product depend on its own extension API

In **Plugins**, Anomaly says the V1 plugin system received too little
attention. It implemented nearly every V2 feature as an internal plugin so
the product itself would depend on keeping the API in working order. That is
the team's maintenance strategy, not evidence of API stability. The
[migration guide](https://opencode.ai/docs/build/plugins/migrate-v1/) confirms
that V1 plugin implementations do not run in V2.

### Reload tools while the agent is still working

In **Plugins**, Anomaly says it wanted an agent to write a plugin and use it
without leaving the session. The companion
[design post](opencode-reloaded.md#rebuild-registries-by-replaying-registered-changes)
extends the explanation with a replay mechanism. The
[plugin docs](https://opencode.ai/docs/plugins/#reload) limit automatic reload
to watched configuration paths; unwatched dependencies can need a restart.
Same-session use does not establish that every reload preserves prompt caches.

### Embed the same runtime behind different clients

In **The SDK**, Anomaly says it packaged the runtime used by the CLI so
others could build specialized deployments while keeping the standard server
protocol. The [SDK docs](https://opencode.ai/docs/build/sdk/) describe an
in-process host that needs no HTTP listener. The launch post calls the SDK
still in development and does not evaluate deployments.

### Let the agent help carry configuration forward

In **Upgrading**, Anomaly recommends giving OpenCode the migration guide so
it can handle configuration conversion. The
[migration guide record](opencode-v1-migration-guide.md#supported-v1-behavior-should-keep-working-and-a-failure-is-a-compatibility-bug)
qualifies the recommendation: converting supported configuration is optional,
but incompatible plugins and API clients require actual ports. The post does
not evaluate agent-run migrations.
