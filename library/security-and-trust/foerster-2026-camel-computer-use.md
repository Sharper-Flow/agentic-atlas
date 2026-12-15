+++
id = "foerster-2026-camel-computer-use"
title = "CaMeLs Can Use Computers Too: System-level Security for Computer Use Agents"
source = "Foerster, H., Blanchard, T., Nikolić, K., Shumailov, I., Zhang, C., Mullins, R., Papernot, N., Tramèr, F., Zhao, Y. CaMeLs Can Use Computers Too: System-level Security for Computer Use Agents. arXiv:2601.09923, v3 2026-06-04. https://arxiv.org/abs/2601.09923"
kind = "preprint"
date = "2026-01-14"
topics = ["security-and-trust", "cost-and-models"]
related = ["debenedetti-2025-camel", "peters-gill-2026-multi-camel"]
+++

# CaMeLs Can Use Computers Too: plan-first computer-use agents

## Scope and currency

- Source date: v1 2026-01-14; this record uses v3, revised 2026-06-04.
  Review status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendices D, E.7 and F.
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: a later version; newer planner models; DOM or
  accessibility-tree controls the authors suggest.
- Topics: [Security and trust](../../TOPICS.md#security-and-trust),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the claims below (sections 3 and 4, appendices D to F).

- Design: CaMeL-NOVA. A trusted planner writes one complete branching plan
  before seeing the screen; a quarantined vision model (Q-VLM) only reads the
  screen to resolve values such as coordinates, and its answers can select
  branches. NOVA is a prompting method that organizes each step as Observe,
  Verify, Act (section 3.1).
- Target: the combined system on OSWorld computer-use tasks, with
  UI-TARS-1.5-7B, OpenCUA-32B and Claude Sonnet 4.5 as the screen-reading
  agents and nine planner models compared on a 17-task subset.
- Step cap: 15 steps, against 50 in published OSWorld numbers, "due to time
  and cost limitations"; the authors' undefended Claude baseline is 37.7%
  against a published 58.1% (section 4).
- Metric: pass@k, which assumes an oracle picks the best of k plans, and
  pass@1 as the single-attempt figure (section 4).
- Attacks: two branch-steering attacks built by the authors (section 3.2,
  appendix D), tested against two verification defenses.
- Unknown: dollar cost, human effort, and attempts beyond k.
- Source quality: limited. Code is linked
  ([cleverhans-lab/camel-cua](https://github.com/cleverhans-lab/camel-cua));
  three of nine authors list AI Sequrity Company, a security company; the
  step cap lowers the baseline the comparison uses.
- Artifacts and reproduction: code available; independent reproduction
  unknown.

## Evidence

### A plan written before reading the screen retained part of computer-use utility

- Author's claim, source and locator: single-shot planning "retain[s] up to
  57% of the performance of frontier models while improving performance for
  smaller open-source models by up to 19%" (abstract, section 6).
- Evidence and conditions: [evaluation setup](#evaluation-setup). On all
  tasks with UI-TARS, CaMeL-NOVA reached 29.0% at pass@3 (107 of 369,
  counting 30 tasks OSWorld scores as success by default) against 24.4% for
  UI-TARS alone at a single attempt, a relative gain consistent with the
  abstract's "up to 19%". CaMeL-NOVA's
  pass@1 on those tasks was 51 of 339 (15.0%), or 81 of 369 (22.0%) with the
  30 default successes added by this record, below the undefended agent; the
  gain needs more than one attempt and an oracle selector (table 1,
  section 4). On a 60-task set, NOVA's prompting raised UI-TARS from 11 of 60
  to 35 of 60 at pass@3 against an unoptimized CaMeL baseline (table 1).
  Planner choice dominated: GPT-5 solved 12 of 17 subset tasks, Grok-4 10
  of 17 (table 5).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
  The headline percentages mix pass@k figures and a reduced step cap.
- Independent reproduction: unknown.
- Applicability: OSWorld-style desktop tasks; the authors note many OSWorld
  tasks are ill-defined or not automatically measurable (section 5).
- Limitations and unknowns: pass@k is an upper bound that assumes a
  selector the paper does not build.
- Relations: extends
  [overall utility cost under CaMeL ranged from 3 to 32 points by model](debenedetti-2025-camel.md#overall-utility-cost-under-camel-ranged-from-3-to-32-points-by-model)
  — sections 3 and 4; carries the same design and its utility trade-off
  from typed tool calls to screen-driven agents, under different metrics.

### Untrusted data steered execution among planned branches

- Author's claim, source and locator: "Although upfront planning prevents
  instruction injections, we show that additional measures are needed to
  defend against Branch Steering attacks, where adversaries deceive the
  perception model into routing execution down attacker-preferred branches"
  (abstract; section 3.2).
- Evidence and conditions: a fake cookie banner inside an advertisement
  redirected the agent; DOM checking blocked it on static Google ad frames
  but not on HTML5 banners (section 4). Over ten seeds each, DOM checking
  flagged 6 Google-ad cookie attacks and multi-model consensus 5 HTML5
  cookie attacks; on 17 benign
  tasks they falsely flagged 4 and 3 (appendix E.7, table 7). A gradient
  pixel attack on the open-weight UI-TARS model evaded the strongest
  consensus setting (appendix D.3).
- Source quality and rationale: demonstrations with small counts; the pixel
  attack is white-box against an open model.
- Independent reproduction: unknown.
- Applicability: any plan-first design where untrusted observations choose
  between branches the planner wrote.
- Limitations and unknowns: the authors argue the attack is bounded to
  actions already in the plan and grows harder with the number of
  coordinated manipulations needed (section 5, appendix G); no rate is
  given for that.
- Relations: none.

### The plan-first design cost about 1.9 times the tokens; a re-planning alternative 29.6 times

- Author's claim, source and locator: "CaMeL-NOVA adds 1.88× tokens over the
  undefended agent, while Fides-NOVA adds 29.6× because it re-invokes the
  planner with the full history at every execution step"; adding
  multi-model consensus raises CaMeL-NOVA to 6.57× (section 4, appendix F).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
  Fides-NOVA reached comparable utility (33.3% pass@1, 66.7% pass@5 on the
  60-task set).
- Source quality and rationale: limited; token multiples, not dollars.
- Independent reproduction: unknown.
- Applicability: per-task token cost, not cost per accepted result.
- Limitations and unknowns: model prices and the step cap affect the ratio.
- Relations: none.

## Findings

- A plan fixed before reading untrusted screens removed injected new
  actions by construction and kept part of computer-use utility, mostly
  through the planner model.
- It did not stop untrusted content from choosing among the plan's own
  branches, and the probabilistic checks tried against that missed attacks
  while flagging benign tasks.

## Hypotheses

- The authors expect utility to rise with planner capability (section 5).
  This would weaken if stronger planners did not raise pass@1 under the
  same step cap.
