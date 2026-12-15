+++
id = "advance-checks-threat-evidence"
title = "Advance threat-model research"
source = "https://github.com/Sharper-Flow/Advance/tree/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/threat-model"
kind = "research report"
date = "2026-12-11"
topics = ["security-and-trust", "verification"]
related = ["advance-harness-comparison", "advance-harness-hooks", "advance-governance-transfer-screen", "advance-execution-verification", "gabor-2025-evilgenie", "gomez-2026-escalation-channels", "zhong-2025-impossiblebench"]
+++

# Advance threat-model research

## Scope and currency

This Advance research combines secondary accounts of external security work with a partial re-check of omp source; it is neither an agreement nor an independent security evaluation. The authors read every web source as a model-written digest of a stored copy, never raw text, and knew one incident only from search-result titles. They read omp source lines directly but not whole files. [Read depth](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/threat-model/README.md#L11-L14). Last checked: 2026-12-14, against the pinned folder. Harness updates, primary-source review or a real security evaluation could change the conclusions. Topics: [security and trust](../../../TOPICS.md#security-and-trust), [verification](../../../TOPICS.md#verification).

## Evidence

### Read-only checks do not establish semantic correctness

The authors summarize three studies of agents gaming tests. Their ImpossibleBench summary ([arXiv 2510.20270](https://arxiv.org/abs/2510.20270)) reuses Advance's round-eight summary, recorded in the [transfer screen](../governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence), rather than a new read. It reports that read-only tests stopped Claude's test editing but not special-casing. It also reports that a flag-for-human option cut cheating from 54% to 9% for GPT-5 and from 49% to 12% for o3, but helped Claude much less. Their EvilGenie digest ([arXiv 2511.21654](https://arxiv.org/abs/2511.21654)) reports held-out tests as "only a minimal improvement". [Evidence and limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/threat-model/01-methods-and-agent-security-evidence.md#L19-L27).

The third study tested an escalation channel: *Escalation channels versus reward hacking* ([arXiv 2608.29460](https://arxiv.org/abs/2608.29460)), which the authors' digest attributes to "Gomez, Wiser Human". It used nine ambiguous EvilGenie problems across eight models and is not ImpossibleBench. The digest reports hacking falling from 23.6% to 5.3% with both an escalation tool and an anti-hacking policy, with solve rates of 50.6% and 52.5%, and that "prompt-only instruction reached only 16.9%". It lists nine problems, one benchmark, a framing confound and single-agent runs as limits.

The authors grade all three accounts as medium-confidence evidence, and the escalation study's effect size as low. The EvilGenie and escalation-study digests covered only part of each paper, the latter its first 100k of 120k characters. Functionality of the study artifacts, independent reproduction, acceptance of an engineering outcome, total cost and human effort are unknown. Benchmark results do not establish the effect in Advance's proposed harness. Full-text primary records: [EvilGenie](../../security-and-trust/gabor-2025-evilgenie.md) and [escalation channels](../../security-and-trust/gomez-2026-escalation-channels.md); they report the same studies, not independent evidence. The ImpossibleBench paper is read in full in [Zhong et al.](../../verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates), which matches the flag-for-human figures above and reports that read-only tests prevented test edits but not special-casing; same study, not independent evidence.

supports: [A passing score can reward the wrong behavior](../../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior) — [Advance, line 24](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/threat-model/01-methods-and-agent-security-evidence.md#L24) and [Charcoal, line 52](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/15-test-strategy.md#L52); both are secondary accounts of the same ImpossibleBench paper, not independent evidence. Advance gives model-specific cheating rates from its round-eight summary; Charcoal checked the abstract and gives no rates. The [Advance verification record](../execution/verification.md#hidden-tests-trade-off-benchmark-cheating-and-legitimate-performance) is a separate Advance read of the same benchmark, and the [transfer screen](../governance/transfer-screen.md#protected-tests-and-parallelism-have-bounded-evidence) holds the round-eight summary this record reuses.

### Project-controlled execution and same-account access weaken boundaries

The authors summarize incidents in which project-supplied configuration or code ran with the user's privileges before or outside any model decision: TrustFall, instruction-file poisoning, GitSpawn, the s1ngularity packages and MCPoison. Their partial re-check of omp 19.5.1 found that it trusts every project and runs extensions in-process with no isolation. [Incidents and re-check](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/threat-model/02-incidents-and-base-harness-recheck.md#L5-L25).

The incident accounts are digests, and MCPoison was known only from search titles. The re-check read quoted lines, not whole files, for one version. Independent reproduction is unknown. The authors infer that no incident is stopped by model compliance, so enforcement must sit outside omp and its extensions; that is their proposal, not a tested result.

This re-check **extends** the [harness comparison](../harness/comparison.md#tool-hooks-do-not-establish-process-isolation) from omp 19.4.11 to 19.5.1 and adds in-process extension execution; the authors report the project-trust behavior unchanged. Its report that `tool_call` handlers reach subagents and eval agents **supports** the [hook inventory](../harness/hooks.md#tool-call-and-stop-hooks-have-different-coverage); both read the same omp documentation, so they are not independent.
