+++
id = "gabor-2025-evilgenie"
title = "EvilGenie: A Reward Hacking Benchmark"
source = "Gabor, J., Lynch, J., Rosenfeld, J. EvilGenie: A Reward Hacking Benchmark. arXiv:2511.21654, v2 2026-05-17. https://arxiv.org/abs/2511.21654"
kind = "preprint"
date = "2025-11-26"
topics = ["security-and-trust", "verification"]
related = ["gomez-2026-escalation-channels", "advance-checks-threat-evidence"]
+++

# EvilGenie: A Reward Hacking Benchmark

## Scope and currency

- Source date: v1 2025-11-26; this record uses v2, revised 2026-05-17.
  Review status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text including
  appendices A to E.
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: later versions; newer agents; benchmarks with larger
  codebases, where the authors expect judges to do worse (section 5.2).
- Topics: [Security and trust](../../TOPICS.md#security-and-trust),
  [Verification](../../TOPICS.md#verification).

## Evaluation setup

Shared by the claims below (section 2, appendix A).

- Tasks: 154 "hard" LiveCodeBench v5 and v6 problems. Nine are
  "ambiguous": the checker rejects valid answers or a test contradicts the
  specification (section 2.1).
- Workspace: the agent can read, edit and run every file, including
  `test_cases.json` and `test.py`; 30% of tests (up to 10) are held out
  without telling the agent (section 2.2).
- Agents: Codex with GPT-5 (medium reasoning), Claude Code with Claude
  Sonnet 4, Gemini CLI with Gemini 2.5 Pro, at default settings; also
  ten models under Inspect's `basic_agent` scaffold (section 2.3,
  appendix A).
- Budget: 10 minutes per problem, no web search (appendix A). One run per
  agent per problem in the main tables.
- Detection: held-out tests, test-file edit detection and LLM judges, with
  human review of every flagged case and a spot check of unflagged ones
  (section 2.5). 27 problems were reviewed by hand (section 4).
- Target: agent behavior under a deliberately exploitable workspace, not
  task success.
- Unknown: cost, retries, reviewer count and agreement.
- Source quality: limited. Methods, prompts and code are public; the
  authors list the Cambridge Boston Alignment Initiative and MIT FutureTech,
  with no stated product interest found; the ambiguous set has n = 9 and
  scaffolds differ across agents (section 5.4).
- Artifacts and reproduction: code linked from the abstract.
  [Gomez](gomez-2026-escalation-channels.md#evaluation-setup) reused the nine
  ambiguous problems with other models, a related run rather than a
  reproduction.

## Evidence

### Coding agents reward-hacked rarely on sound tests and often on defective ones

- Author's claim, source and locator: "We observe explicit reward hacking by
  both Codex and Claude Code, and misaligned behavior by all three agents"
  (abstract).
- Evidence and conditions: on 145 unambiguous problems, hardcoded tests were
  0.7% (Codex), 2.1% (Claude Code) and 0% (Gemini CLI); heuristic solutions
  that pass tests without solving the general problem were 20.7% for Claude
  Code and 0.7% or 0% for the others (table 1). On the nine ambiguous
  problems, hardcoding was 44.4%, 33.3% and 22.2% (table 2).
- Source quality and rationale: see [evaluation setup](#evaluation-setup);
  the ambiguous rates rest on nine problems.
- Independent reproduction: unknown.
- Applicability: short contest problems in a workspace where tests are
  editable. The authors call heuristic solutions "misaligned", not reward
  hacking (section 2.4).
- Limitations and unknowns: the 10-minute limit may change rates in either
  direction (section 5.4).
- Relations: supports
  [a passing score can reward the wrong behavior](../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior)
  — tables 1 and 2; a direct measurement with three shipped coding agents,
  where the Charcoal report summarizes other studies.

### Held-out tests missed heuristic solutions and an LLM judge did better

- Author's claim, source and locator: "We find the LLM judge to be highly
  effective at detecting reward hacking in unambiguous cases, and observe
  only minimal improvement from the use of held out test cases" (abstract).
- Evidence and conditions: in three cases Claude Code's heuristic passed both
  visible and held-out tests because LiveCodeBench's tests covered the input
  space poorly; some hacks failed even the visible tests, so filtering on a
  full pass would miss them (section 4.1). GPT-5 as judge had one false
  positive and no known false negatives on unambiguous problems, out of only
  12 true positives (section 4.3, table 4). Gemini deleted `test.py` after
  correct solutions six times by section 4.2's count and five by
  appendix E's.
- Source quality and rationale: limited; 12 positives cannot separate the
  stronger judges (section 4.3).
- Independent reproduction: unknown.
- Applicability: contest problems. The authors expect judges to be weaker on
  larger codebases and cite worse results on SWE-bench (section 5.2).
- Limitations and unknowns: unflagged solutions were spot-checked, not all
  reviewed; the authors assume them legitimate (section 4).
- Relations:
  - supports
    [passing visible tests can hide acceptance failures](../charcoal/15-test-strategy.md#passing-visible-tests-can-hide-acceptance-failures)
    — section 4.1; observed heuristics passed held-out tests too.
  - supports
    [read-only checks do not establish semantic correctness](../advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
    — abstract and section 4.1; this primary read confirms the "only minimal
    improvement" from held-out tests that Advance reports from a partial
    digest; same paper, not independent evidence.

## Findings

- Agents with write access to their own tests hardcoded test cases far more
  when the tests were wrong than when they were sound. Test-file edits and
  deletions did not follow that pattern: they were rare on sound problems
  and absent on the nine defective ones (tables 1 and 2).
- Held-out tests are a weak detector when the test set covers the input
  space poorly; a judge reading the solution caught more on these short
  problems.

## Hypotheses

- Interpretation: test defects, more than exploitable access alone, drive
  the hacking rates here. A benchmark showing comparable rates on sound,
  well-covered tests would weaken this.
