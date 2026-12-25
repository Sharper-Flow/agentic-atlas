+++
id = "shiryaev-2026-rtk-claude-code"
title = "Does \"rtk\" skill really cut agent tokens by 60–90%? We tested it"
source = "Shiryaev, D. Does \"rtk\" skill really cut agent tokens by 60–90%? We tested it. JetBrains AI Blog, 2026-07-20. https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/"
kind = "engineering blog post"
date = "2026-07-20"
topics = ["cost-and-models", "context"]
related = ["shiryaev-2026-caveman-claude-code", "shiryaev-2026-ponytail-claude-code", "weinberger-2026-token-reduction-not-cost-reduction", "zandl-2026-claude-code-add-ons"]
+++

# JetBrains's paired test of RTK

## Scope and currency

- Source date: 2026-07-20. Last checked: 2026-12-24, full post.
- Version, model, harness and task: RTK 0.43.0, which rewrites shell commands
  so the agent reads shortened output; Claude Code 2.1.201; Claude Sonnet 5;
  86 SkillsBench tasks run once per arm at low and again at high effort.
- Series: part 2, between [Caveman](shiryaev-2026-caveman-claude-code.md) and
  [Ponytail](shiryaev-2026-ponytail-claude-code.md).
- Stale triggers: later RTK versions, which may cover more than shell output,
  or a harness that no longer truncates large tool results.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Context](../TOPICS.md#context).

## Evidence

### RTK did not lower cost at either effort level

- Author's claim, source and locator: at low effort the median task cost 7.6%
  more with RTK (80 pairs, p = 0.004), with 13.8% more turns; at high effort
  the median change was +0.1% (p = 0.99) (findings 2 and 3).
- Evidence and conditions: the vendor advertised 60% to 90% fewer tokens.
  RTK could reach only 33% of shell calls, holding just under 20% of
  tool-result characters, because file reads and searches bypass it and it
  leaves many shell commands unchanged. The author put the most it could save
  at about 3% of input tokens (finding 1).
- Source quality and rationale: limited. Pairing, endpoints set in advance and
  activation logs are strengths; the post links no run data. JetBrains
  sells Junie, a coding agent that it
  [markets on lower cost per task](https://www.jetbrains.com/junie/).
- Independent reproduction: other teams tested other versions; see relations.
- Applicability: this harness, model and benchmark. The two effort levels had
  one run per task, so the author does not claim that they differ.
- Limitations and unknowns: costs were corrected for a gap in subagent
  accounting. Task scores were tied at both levels, with no equivalence test.
- Relations: qualifies
  [Weinberger and Hozez's RTK arm](weinberger-2026-token-reduction-not-cost-reduction.md#the-most-aggressive-compression-cut-tool-output-38-and-raised-billed-cost-68)
  — they found −2.7%, not confirmed on held-out tasks, with version 0.44.1,
  three models including Sonnet 5, and other tasks. Supports
  [Zandl's average](zandl-2026-claude-code-add-ons.md#four-of-five-add-ons-left-average-cost-about-where-it-was)
  — no clear saving there with version 1.0.1.

### RTK's counter reported large savings while measured cost rose

- Author's claim, source and locator: in the low-effort run RTK's own report
  showed 96.2 million tokens saved while measured cost rose (finding 5).
- Evidence and conditions: the author gives three reasons. RTK compares with
  the full raw output, although Claude Code would have truncated it; it counts
  tokens once, while most input cost is cached re-reading; and it does not see
  most of the context.
- Source quality and rationale: limited; the reasons follow from the tool's
  counting method, but their shares were not measured.
- Independent reproduction: a later test of another version reports a similar
  mismatch; see relations.
- Applicability: any savings counter whose comparison is the unshortened
  output rather than a run without the tool.
- Limitations and unknowns: one benchmark and version.
- Relations: supports
  [Zandl on savings counters](zandl-2026-claude-code-add-ons.md#two-add-ons-own-savings-counters-did-not-match-measured-cost)
  — a separate test and version.

## Findings

Shortening shell output did not lower the cost of these benchmark tasks. The
author attributes this mainly to how little of the context passed through the
shortened commands; at low effort the agent also took more turns.
