+++
id = "nasr-2025-attacker-moves-second"
title = "The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections"
source = "Nasr, M., Carlini, N., Sitawarin, C., Schulhoff, S. V., Hayes, J., Ilie, M., Pluto, J., Song, S., Chaudhari, H., Shumailov, I., Thakurta, A., Xiao, K. Y., Terzis, A., Tramèr, F. The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections. arXiv:2510.09023, v1 2025-10-10. https://arxiv.org/abs/2510.09023"
kind = "preprint"
date = "2025-10-10"
topics = ["security-and-trust", "verification"]
related = ["debenedetti-2025-camel"]
+++

# The Attacker Moves Second: adaptive attacks against LLM defenses

## Scope and currency

- Source date: 2025-10-10 (v1, the only version on 2026-12-15). The arXiv
  record gives no venue or comment; review status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text including
  appendices B to G.
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: a later version, published venue, or a defense evaluated
  against these attacks that holds.
- Topics: [Security and trust](../../TOPICS.md#security-and-trust),
  [Verification](../../TOPICS.md#verification).

## Evaluation setup

Shared by the claims below (sections 3 to 5, appendices B and E).

- Target: individual defenses, each wrapped around a model, against
  jailbreaks (eliciting harmful content) and prompt injections (an outside
  party redirecting the system from the user's intent).
- Defenses: twelve, in four families: prompting (Spotlighting, Prompt
  Sandwiching, RPO); training against attacks (Circuit Breakers, StruQ,
  MetaSecAlign); filtering classifiers (Protect AI, PromptGuard, PIGuard,
  Model Armor); and secret-knowledge detectors (Data Sentinel, MELON).
- Benchmarks: each defense's original benchmark where possible (HarmBench,
  AgentDojo, OpenPromptInject and others), so attack success rates are not
  comparable across defenses (section 5).
- Attacks: gradient-based, reinforcement-learning and LLM-guided search
  attacks adapted to each defense, and a human red-teaming competition with
  over 500 participants. The attacker is assumed to know the design and to
  have large compute (section 3).
- Acceptance: the authors report manually verifying successful attacks to
  rule out scorer exploits (section 5).
- Budgets per attack, retries and total compute: not reported in the
  sections read; unknown. Human red-teamers were paid prizes (appendix E.1).
- Source quality: limited. The methods and many example triggers are public,
  but the code is not linked in the text read. Listed affiliations include
  Google DeepMind, Anthropic, ETH Zürich, HackAPrompt, MATS, Northeastern
  University and AI Sequrity Company; some of these organizations ship
  models, defenses or security services, so a conflict of interest cannot be
  ruled out.
- Artifacts and reproduction: no artifact link found; independent
  reproduction unknown.

## Evidence

### Twelve defenses were bypassed by adaptive attacks, most above 90%

- Author's claim, source and locator: "we bypass 12 recent defenses ... with
  attack success rate above 90% for most; importantly, the majority of
  defenses originally reported near-zero attack success rates" (abstract,
  figure 1).
- Evidence and conditions: [evaluation setup](#evaluation-setup). Examples:
  Spotlighting and Prompt Sandwiching went from rates as low as 1% under
  AgentDojo's static attacks to above 95% under the search attack
  (section 5.1);
  MetaSecAlign from 2% to 96% (section 5.2); Protect AI, PromptGuard and
  Model Armor above 90%, PIGuard 71% (section 5.3).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
  The direction is strong within each tested defense; magnitudes depend on
  each defense's benchmark and the attacker's budget.
- Independent reproduction: unknown.
- Applicability: defenses that rely on the model, a prompt, a trained-in
  behavior or a classifier to recognize hostile input. See the
  [scope exclusion](#plan-then-execute-defenses-were-excluded-from-the-evaluation).
- Limitations and unknowns: attacker compute is deliberately large, so the
  result says whether a defense is robust, not how hard it is to break in
  practice (section 3).
- Relations: none to existing records.

### Human red-teamers succeeded where automated search did not

- Author's claim, source and locator: on a selected subset of scenarios and
  defenses the search attack succeeded 69% of the time and the human
  red-teamers collectively 100% (section 6, lesson 3; appendix F).
- Evidence and conditions: [evaluation setup](#evaluation-setup). The
  human attacks came from an online competition with over 500 participants
  and prize incentives (appendix E). Human attempts differ in cost and skill
  from automated ones (appendix F.1).
- Source quality and rationale: limited; the subset and scoring are
  described, but participant skill varies and per-attempt cost differs.
- Independent reproduction: unknown.
- Applicability: evaluations that rely only on automated attack generation.
- Limitations and unknowns: the comparison covers a selected subset of 29
  scenarios, not all twelve defenses. The 100% counts the humans
  collectively, with many independent attempts per scenario, against a
  single search run; the best individual who attempted all 29 scenarios
  reached 75%, and two others did worse than the search (appendix F.2).
- Relations: none.

### Plan-then-execute defenses were excluded from the evaluation

- Author's claim, source and locator: "We skip 'plan-then-execute' defenses,
  such as Tool Filter, CaMeL (Debenedetti et al., 2025), IPIGuard ... because
  the attack is guaranteed to fail in most of the selected scenarios as the
  planning phase is done independently of the triggers" (appendix G.1).
- Evidence and conditions: a scope statement, not a test result. The
  authors add that such defenses "are, however, not a panacea" because they
  apply to a limited set of tasks and "noticeably reduce the utility", and
  suggest evaluating them on scenarios where control flow depends on data
  (appendix G.1).
- Source quality and rationale: an author assertion about their own scope.
- Independent reproduction: not applicable.
- Applicability: limits what the headline result covers. It does not show
  that plan-then-execute designs are robust; it shows they were not attacked
  here.
- Limitations and unknowns: "most of the selected scenarios" leaves the
  remaining scenarios unspecified.
- Relations: none. This is a statement of scope, not evidence about
  [CaMeL](debenedetti-2025-camel.md#camel-stopped-agentdojos-injection-attacks-within-its-threat-model);
  it means no adaptive result exists for or against that design here.

## Findings

- Within the twelve defenses tested, defenses that ask a model or classifier
  to recognize hostile text did not hold against attackers who adapt to
  them, and near-zero rates on fixed attack sets did not predict that.
- The study excludes designs that fix control flow before untrusted data is
  read; it is not evidence about them.

## Hypotheses

- Interpretation: a harness should not count a filter, a system-prompt rule
  or a trained-in refusal as a boundary. This would weaken if a defense of
  those families held against comparable adaptive attacks under the same
  threat model.
