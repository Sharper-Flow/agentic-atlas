+++
id = "opencode-reloaded"
title = "OpenCode Reloaded: why the team replays plugin changes"
source = "https://anoma.ly/notes/opencode-reloaded/"
kind = "engineering blog post"
date = "2026-09-21"
topics = ["the-landscape", "state-concurrency-and-recovery", "cost-and-models"]
related = ["opencode-2-0-announcement"]
+++

# OpenCode Reloaded: why the team replays plugin changes

## Scope and currency

Anomaly published [OpenCode Reloaded](https://anoma.ly/notes/opencode-reloaded/)
on 2026-09-21, per its [notes index](https://anoma.ly/notes/). Checked
2026-12-15. The post describes an OpenCode 2 design before the release. The
examples illustrate a mechanism; they are not reported production incidents or
independent reproductions. The examples use `ctx.catalog`, which the
[current API](https://opencode.ai/docs/build/plugins/migrate-v1/#migrate-the-catalog-domain)
replaced with separate `ctx.provider` and `ctx.model` domains. Both retain
`transform` and `reload`; plugins that call `ctx.catalog.transform` no longer load.

Topics: [The landscape](../TOPICS.md#the-landscape),
[State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
[Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### In-place changes can erase or compound other plugins' work

In **The Problem**, Anomaly starts with plugins mutating the same model
catalog. Removed providers linger, and a refresh can erase a restriction
that another plugin applied. Reapplying the restriction on a refresh event
requires readers to wait until the restriction is back. That workaround
also fails for edits that compound: halving limits again to cover new models
quarters the old limits. The team traces all three failures to modifying
shared state in place: the result depends on how many times each plugin has
run and in what order.
The post does not establish that released V1 users encountered these failures.

### Rebuild registries by replaying registered changes

In **The Solution** and **Reloading**, Anomaly has each plugin register a
transform: a function that describes its change to a registry, such as the
model catalog. The host rebuilds from fresh state, applies each registered
transform once in order, then publishes the result. The team chose replay
so the same starting state, data and ordered transforms produce the same
result on every rebuild. A catalog refresh can
therefore remove stale entries and reapply active restrictions without
halving the same limit twice. The [plugin migration guide](https://opencode.ai/docs/build/plugins/migrate-v1/#migrate-custom-tools)
confirms that transforms replay and should be synchronous, cheap and free
of one-time side effects. The guide also notes that later transforms can
change earlier results. Replay does not resolve the intended precedence for
the developer.

### Reload a plugin by replacing its registrations

In **State** and **Adding, editing and removing plugins**, Anomaly describes
the same rebuild model for tools, skills, agents and other registries. The
host drops a removed plugin's transforms and rebuilds. An edit also registers
the replacement before rebuilding the affected state. This extends the
[launch post's reason for hot reload](opencode-2-0-announcement.md#reload-tools-while-the-agent-is-still-working):
an agent can add a tool and then use it without starting a new session.
The post illustrates the lifecycle but does not measure rebuild cost or
describe the behavior of an in-flight call.

### The author names hot reload without cache busting as the goal

In the introduction, Anomaly describes same-turn tool creation without
restarting or invalidating the cache. The post does not show cache measurements
or specify the provider conditions under which caches survive a reload. The
[Atlas cache-accounting lesson](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md)
explains why even measured cache reuse would not by itself establish savings.
