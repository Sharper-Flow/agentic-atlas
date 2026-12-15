# OpenCode upgrade drift and prompt-cache accounting

- Origin: supplied. Public sources consulted on 2026-12-14 while checking
  claims about one OpenCode host's tuning; the first-hand case is recorded as
  an [experience](../experiences/opencode-host-tuning-across-a-major-upgrade.md).
  Not a systematic search.

## Dispositions

- [Anthropic API rate limits](https://platform.claude.com/docs/en/api/rate-limits):
  curated as [anthropic-api-rate-limits](../library/anthropic-api-rate-limits.md).
  Introduces the cache-aware input limit: cache writes count; cache reads do not.
- [Anthropic help, usage limit best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices):
  curated as [anthropic-usage-limit-best-practices](../library/anthropic-usage-limit-best-practices.md).
  Qualifies the API rule for subscription plans: cached content counts less,
  by an unpublished amount.
- [Anthropic help, how usage and length limits work](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work):
  cited within the usage-limit record rather than curated separately; it adds
  no token accounting.
- [OpenCode at v2.5.1](https://github.com/anomalyco/opencode/tree/d98c6c183c72d0f9aa66108721b2a27c04936df2):
  curated as [opencode-v2-5-1-source](../library/opencode-v2-5-1-source.md).
  Supports the Charcoal report's statement that Code Mode is the OpenCode
  default, and introduces the per-tool placement rule and the removal of prune.
- OpenCode [#21215](https://github.com/anomalyco/opencode/issues/21215),
  [#22429](https://github.com/anomalyco/opencode/issues/22429),
  [#21579](https://github.com/anomalyco/opencode/pull/21579) and
  [#8963](https://github.com/anomalyco/opencode/pull/8963): deferred; cited
  in the experience for context only, not assessed as evidence.

## Knowledge changes

Two lessons:
[recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md)
and
[judge prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md).
No synthesis, question or glossary term needed a change. Remaining public gap:
Anthropic's token accounting for subscription plans.
