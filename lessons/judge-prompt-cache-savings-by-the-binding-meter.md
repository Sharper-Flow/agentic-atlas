# Judge prompt-cache savings by the meter that limits you

Topics: [Cost and models](../TOPICS.md#cost-and-models),
[Context](../TOPICS.md#context)

## Insight and context

A change that shrinks context can raise cost when the meter that limits you
charges for rewriting the prompt cache rather than for reading it. First
establish which token classes the [binding meter](../concepts/glossary.md#binding-meter) counts: uncached input, cache
writes, cache reads and output. Then judge a context optimization by the
classes it changes, not by the total tokens it removes.

This applies when long prompts are cached as prefixes and the binding
constraint is a rate limit or plan limit rather than context length.
Anthropic's [prompt caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
("What invalidates the cache") orders the cache as tools, system, then
messages. It states that "Changes at each level invalidate that level and all
subsequent levels."

## Observations and explanation

- Anthropic's API rate limits count cache writes and uncached input but not
  cache reads
  ([rate limits](../library/anthropic-api-rate-limits.md#default-api-input-limits-count-cache-writes-but-not-cache-reads)).
  Anthropic publishes no comparable formula for subscription plans; it says
  only that cached content
  ["counts less"](../library/anthropic-usage-limit-best-practices.md#claude-plan-usage-limits-count-cached-project-content-less-not-zero).
- On [one OpenCode host](../experiences/opencode-host-tuning-across-a-major-upgrade.md#example-pruning-tool-output-multiplied-cache-writes),
  pruning old tool output saved context but rewrote the cached prefix.
  Cache writes were about 96% of all tokens other than cache reads, and the
  host saw roughly 10 to 17 tokens written for each token pruned.
- Proposed mechanism: editing anything early in a cached prefix invalidates
  everything after it, so the next call pays to write the whole prefix again.
  The host traced this in the 1.x code path; the token counts are consistent
  with it.

The same reasoning limits other context savings. If cache reads cost little, a
smaller stable prefix saves mainly on the calls that write it: first calls,
invalidations and compactions. An 88% cut in tool-schema tokens is therefore not
an 88% cut in what the meter counts.

A budget needs the same definition. Concord's
[law-lookup evaluation](../experiences/concord-law-lookup-measurement.md#outcome-and-cost)
exceeded its approximate token cap only if cache reads counted, and the report
did not establish which meter the cap meant.

## Applying the lesson

- Before enabling a context-saving feature, ask whether it edits content
  already in the cached prefix. Tail-only trimming and changes fixed at
  session start do not invalidate the prefix in the same way.
- Measure per-call cache reads and writes, not total tokens. A collapse in
  cache reads together with a large write marks an invalidation.
- Do not treat API rate-limit rules as plan accounting. Where plan accounting
  is unpublished, treat any saving estimate as an upper or lower bound and say
  which.
- Exception: under per-token API pricing where cache reads still cost money, or
  when context length is the real limit, pruning can still pay off.

## Evidence and confidence

- Source quality: strong for the API rule; qualitative for plan limits. The
  host measurement covers about 30,000 calls, but its records are private and
  summarized here in rounded form.
- Independent reproduction: none.
- Applicability: direct for prefix-cached Anthropic traffic under a cache-aware
  limit; unknown for providers that cache differently.
- Limitations: the plan meter is unpublished, so the size of the plan saving
  from turning pruning off is unknown. One host and one harness version.

## Related research and revision

Extends
[the server payload versus loaded context distinction](../library/charcoal/charcoal-tool-surface.md#host-configuration-changes-what-loads):
the context that loads is not the same as the context a meter counts.
[Weinberger and Hozez](../library/weinberger-2026-token-reduction-not-cost-reduction.md#prompt-cache-writes-and-reads-were-about-80-of-the-billed-cost)
add independent billed evidence under per-token API pricing: cache writes
and reads were about 80% of the bill, and the most aggressive tool-output
compression
[raised billed cost by 6.8%](../library/weinberger-2026-token-reduction-not-cost-reduction.md#the-most-aggressive-compression-cut-tool-output-38-and-raised-billed-cost-68),
which the authors attribute to trajectory changes such as added turns. That
compression acted on new tool output, not on content already cached, and the
shipped hook it extends lowered pooled cost by 2.7%, not confirmed on the
holdout. That qualifies the exception above: under per-token pricing,
reducing tool output paid off little or not at all in that study. Revise
this lesson if Anthropic publishes plan token accounting, or if a harness
re-anchors cache breakpoints after trimming.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under parallel sessions moving cost onto shared resources.
