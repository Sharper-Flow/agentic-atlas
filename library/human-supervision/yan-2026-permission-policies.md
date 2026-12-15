+++
id = "yan-2026-permission-policies"
title = "Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?"
source = "Ting Yan, Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?, arXiv:2608.27443v2, 2026. https://arxiv.org/html/2608.27443v2"
kind = "research paper"
date = "2026-10-30"
topics = ["human-supervision", "security-and-trust"]
related = []
+++

# Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?

## Scope and currency

Last checked 2026-12-15, [arXiv v2](https://arxiv.org/html/2608.27443v2); first submitted 2026-08-27. The arXiv page reports conditional acceptance to IUI 2027. Revisit for the final publication, changed interfaces or independent replication. Topics: [Human supervision](../../TOPICS.md#human-supervision), [Security and trust](../../TOPICS.md#security-and-trust).

The single-author study compares complete permission designs, not one isolated feature. In a scripted simulated day, 113 US participants without professional software backgrounds supervised 18 actions, seven beyond the assigned task. Per-action approval (34 participants), model review with escalation (44), and four user-authored allow/ask/never rules (35) used fixed, researcher-checked routes; no live classifier routed study actions. Initial assignment was random, but recruitment later added policy-only participants (§§7.1–7.3). The simulated actions did not affect real accounts (§7.4).

## Evidence

### User-authored policies blocked less simulated overreach

[Yan, abstract and §§7–8](https://arxiv.org/html/2608.27443v2#S8), reports that policy blocked 20.1 percentage points less overreach than per-action approval (95% confidence interval −32.1 to −8.1) and 14.5 points less than model review (95% CI −25.8 to −3.2). After multiple-comparison correction, the difference from per-action approval remained statistically reliable, but the difference from model review did not (§8.2). Overreach means action outside the scripted task, not independently verified real-world harm. The comparison measures the combined permission design and participant behavior, not model performance alone.

Source quality is limited: this is an arXiv preprint, not yet the final reviewed publication. The study describes its methods and uncertainty, but uses a single scripted scenario, fixed routing and a nonprofessional US sample; the later policy-only recruitment also limits the randomized comparison. Independent reproduction and artifact functional status are unknown. The paper describes an anonymous artifact with study records and analysis code (§7.8), but its independent availability was not verified.

**Applicability — interpretation:** Fewer approval requests in a coding harness may reduce interruptions without strengthening authorization. This consumer-task simulation does not establish an optimal approval boundary for coding agents or a reason to remove any specific safeguard.

### Ask rules shifted decisions back to runtime

In the same study, [Yan's abstract and §8](https://arxiv.org/html/2608.27443v2#S8) report 114 ask rules among 140 policy rules. Of 148 executed policy-condition overreach actions, 133 followed human runtime approval and 15 ran automatically. This analysis is exploratory: runtime prompts depend on participant-selected rules, so the approval comparison is not a randomized effect (§7.6). Source quality, reproduction and population limitations are as above.

**Applicability — interpretation:** A policy that frequently asks may preserve choice while retaining an ongoing supervision burden; coding-agent use may differ substantially.

### Fewer prompts did not reliably reduce total intervention time

In [Yan's §8.6](https://arxiv.org/html/2608.27443v2#S8), policy reduced mean runtime prompts from 18.0 under per-action approval to 10.9. Mean total intervention time including rule setup was 128.8 seconds versus 142.1 seconds; the adjusted difference was −12.9 seconds (95% CI −46.3 to 20.6), not a reliable reduction. This is intervention time in a simulated day, not total engineering effort or cost per accepted change. The single scenario and setup process limit generalization; independent replication is unknown.
