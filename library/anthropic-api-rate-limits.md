+++
id = "anthropic-api-rate-limits"
title = "Anthropic API rate limits: cache-aware input token limits"
source = "https://platform.claude.com/docs/en/api/rate-limits"
kind = "vendor documentation"
date = ""
topics = ["cost-and-models"]
related = ["anthropic-usage-limit-best-practices"]
+++

# Anthropic API rate limits: cache-aware input token limits

## Scope and currency

- Source date: unknown; the page is undated. The former address
  `docs.anthropic.com/en/api/rate-limits` redirects here.
- Last checked: 2026-12-14.
- Version and environment: the Claude API's default organization rate limits.
  The page does not describe subscription-plan usage limits; see
  [Anthropic usage limit guidance](anthropic-usage-limit-best-practices.md).
- Stale triggers: any change to the "Cache-aware ITPM" section, or custom
  limits that count tokens differently.
- Topics: [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Default API input limits count cache writes but not cache reads

- Author's claim, source and locator: Anthropic states that "The API's default
  ITPM rate limits count only uncached input tokens." In the same section,
  `input_tokens` and `cache_creation_input_tokens` "Count toward ITPM";
  `cache_read_input_tokens` does "NOT count toward ITPM"
  ([rate limits, "Cache-aware ITPM"](https://platform.claude.com/docs/en/api/rate-limits)).
  ITPM means input tokens per minute.
- Evidence and conditions: vendor documentation of the Claude API's default
  limits. The page gives the total as
  `cache_read_input_tokens + cache_creation_input_tokens + input_tokens` and an
  example: an 80 percent cache hit rate under a 2,000,000 ITPM limit allows
  10,000,000 total input tokens per minute.
- Source quality and rationale: strong for the vendor's own API accounting;
  the vendor operates the limiter.
- Independent reproduction: unknown. Atlas did not test the limiter.
- Applicability: per-minute API rate limits only. The word "default" leaves
  room for custom limits; the page publishes no variant. On price, the page
  says only that cached tokens "are billed at the cache read rate, a fraction
  of the base input price". It says nothing about subscription-plan usage
  limits.
- Limitations and unknowns: the page states a rule, not measurements.
- Relations: none. The
  [plan usage-limit claim](anthropic-usage-limit-best-practices.md#claude-plan-usage-limits-count-cached-project-content-less-not-zero)
  qualifies how far this rule applies; this rule governs a different meter and
  neither narrows nor confirms that claim.
