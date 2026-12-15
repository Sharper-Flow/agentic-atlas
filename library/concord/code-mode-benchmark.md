+++
id = "concord-code-mode-benchmark"
title = "Concord: OpenCode Code Mode discovery benchmark"
source = "https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/opencode-code-mode-benchmark.md"
kind = "benchmark report"
date = "2026-11-29"
topics = ["the-landscape", "context", "cost-and-models"]
related = ["opencode-v2-5-1-source", "charcoal-tool-surface"]
+++

# Concord: OpenCode Code Mode discovery benchmark

## Scope and currency

The report states no date; Concord committed it on 2026-11-29 ([commit](https://github.com/Sharper-Flow/concord/commit/d1fa8958edd823299458271fcc7b5dd50bf0335f)). Last checked 2026-12-15. The report recommends retaining direct registration ([source](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/opencode-code-mode-benchmark.md#L3-L9)); it does not establish an operator acceptance decision. A recommendation or acceptance would not prove effect. Recheck for other OpenCode versions, workloads, models and billing. Topics: [The landscape](../../TOPICS.md#the-landscape), [Context](../../TOPICS.md#context), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Scripted discovery saved initial bytes but increased total request bytes

[Concord](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/opencode-code-mode-benchmark.md#L11-L49) reports three fixed-order paired runs on OpenCode 2.4.1 using four real input schemas, synthetic MCP results and a scripted endpoint. Each route delivered the synthetic result in 3/3 runs. Direct versus Code Mode first tool-bearing request bodies were 40,406 versus 31,122 bytes; all request bodies were 83,350 versus 98,392 bytes, with three versus four requests ([results](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/research/opencode-code-mode-benchmark.md#L51-L72)). The endpoint scripted the answer, so success is not real-model selection reliability. The fixture and logs were not retained; independent recalculation and reproduction are unknown. The comparison measures a harness and MCP exposure, not production plugin transport, provider billing, tokens, cache or reliable latency.

This **extends** [Charcoal's server payload versus loaded context](../charcoal/charcoal-tool-surface.md#the-server-returned-11670-serialized-characters) with a different request-body measurement; neither is a bill. It also complements [OpenCode registration behavior](../opencode-v2-5-1-source.md#each-tools-registration-not-its-origin-decides-whether-it-enters-code-mode), which concerns v2.5.1 source, not this v2.4.1 replay. The [cache-meter lesson](../../lessons/judge-prompt-cache-savings-by-the-binding-meter.md#observations-and-explanation) explains why even a measured context reduction need not reduce the binding meter; this experiment did not measure cache.
