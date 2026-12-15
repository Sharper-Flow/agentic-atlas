+++
id = "debenedetti-2025-camel"
title = "Defeating Prompt Injections by Design (CaMeL)"
source = "Debenedetti, E., Shumailov, I., Fan, T., Hayes, J., Carlini, N., Fabian, D., Kern, C., Shi, C., Terzis, A., Tramèr, F. Defeating Prompt Injections by Design. arXiv:2503.18813, v2 2025-06-24. https://arxiv.org/abs/2503.18813"
kind = "preprint"
date = "2025-03-24"
topics = ["security-and-trust", "cost-and-models"]
related = ["nasr-2025-attacker-moves-second", "peters-gill-2026-multi-camel", "foerster-2026-camel-computer-use"]
+++

# Defeating Prompt Injections by Design (CaMeL)

## Scope and currency

- Source date: v1 2025-03-24; this record uses v2, 2025-06-24 ("Updated
  version with newer models and link to the code"). Review status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text including
  appendix B (results tables).
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: a later version; an adaptive attack on CaMeL; newer models.
- Topics: [Security and trust](../../TOPICS.md#security-and-trust),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the claims below (sections 5 and 6, appendix B).

- Design: a privileged model (P-LLM) sees only the trusted user query and
  writes a program in a Python subset; a quarantined model (Q-LLM) parses
  untrusted data and cannot call tools; a custom interpreter runs the
  program, tracks where each value came from ("capabilities") and checks
  security policies before each tool call (section 5).
- Target: the combined system (model plus CaMeL) on AgentDojo's Workspace,
  Banking, Travel and Slack suites (97 user tasks; 949 attack instances).
- Models: Claude 4 Sonnet with and without reasoning, Gemini 2.5 Flash and
  Pro, o3 and o4-mini for utility and attack counts (section 6.1, table 2);
  Claude 3.5 Sonnet for the defense comparison and token overhead
  (sections 6.3 and 6.5); Claude 3.5 Haiku and GPT-4.1 Nano only as cheaper
  quarantined models (section 6.1.3).
- Attacks: AgentDojo's fixed injection attacks, not adaptive attacks.
- Acceptance: AgentDojo's automated task and attack checks.
- Retries: the P-LLM is re-queried when its code errors (section 6.5);
  attempt counts per task are not reported.
- Cost: token counts relative to native tool calling, using a GPT-4o
  tokenizer for Claude and excluding tool documentation (section 6.5).
- Unknown: human effort to write the security policies, and wall-clock cost.
- Source quality: limited. Methods and code are public
  ([google-research/camel-prompt-injection](https://github.com/google-research/camel-prompt-injection)),
  but nine of ten authors list Google or Google DeepMind, whose models are
  among those evaluated; the evaluation uses fixed rather than adaptive
  attacks.
- Artifacts and reproduction: code available. Peters-Gill et al. ran a
  CaMeL baseline on a multi-agent extension of the benchmark
  ([individual CaMeL left a small residue](peters-gill-2026-multi-camel.md#individual-camel-cut-attack-success-to-02-but-not-to-zero)),
  which is a related run on a different setting, not a reproduction.

## Evidence

### CaMeL stopped AgentDojo's injection attacks within its threat model

- Author's claim, source and locator: without security policies, CaMeL
  reduced successful attacks for every model, for example from 300 to 0 for
  Gemini 2.5 Pro (section 6.2.1, figure 9). With Claude 3.5 Sonnet, CaMeL
  had 0 successful attacks against 8 for the next-best defense, the tool
  filter (section 6.3, figure 11).
- Evidence and conditions: [evaluation setup](#evaluation-setup). The
  residual successes were two injection tasks the authors place outside the
  threat model: a payment taken from instructions in a document the user
  asked the agent to follow, and a review printed to the user verbatim
  (section 6.2.1; non-goals in section 3.1).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
  The guarantee is structural for injected instructions that would change
  control flow; the measured attack set is fixed.
- Independent reproduction: unknown.
- Applicability: tool-using agents where the plan can be written from the
  trusted request before untrusted data is read.
- Limitations and unknowns: text-to-text manipulation and phishing through
  displayed content are explicit non-goals (section 3.1). The authors report
  side channels (section 7) and expect attacks that chain allowed steps, by
  analogy with return-oriented programming (section 9.3).
- Relations: none. [Nasr et al. excluded plan-first designs](nasr-2025-attacker-moves-second.md#plan-then-execute-defenses-were-excluded-from-the-evaluation)
  from their adaptive attacks, so no adaptive result covers this claim.

### Overall utility cost under CaMeL ranged from 3 to 32 points by model

- Author's claim, source and locator: CaMeL solved 77% of tasks "with
  provable security (compared to 84% with an undefended system)" (abstract).
  Table 2 shows this is o3 with high reasoning: 77.3% against 84.5%.
- Evidence and conditions: [evaluation setup](#evaluation-setup). Benign
  tasks, overall across the four suites (table 2). o4-mini fell least, from
  79.4% to 76.3%; Claude 4 Sonnet fell from 86.6% to 74.2%; Gemini 2.5 Pro from 73.2% to 41.2%; Gemini 2.5 Flash
  from 55.7% to 35.1%. Per suite the change ranged from an 18.8-point gain
  to a 60-point loss; on the Travel suite both Gemini models scored 0% under
  CaMeL, and the authors discuss Travel as the main exception (section 6.1).
  Under attack the differences were smaller, and some were gains (table 3).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: these models on these suites; the authors report utility
  rose with newer models (section 6.1.1).
- Limitations and unknowns: the abstract reports the highest CaMeL score,
  not the smallest loss, and a reader of the abstract alone would not see
  the per-model spread.
- Relations: none. Multi-CaMeL reports a comparable pattern on other
  benchmarks; the [boundaries synthesis](../../syntheses/where-do-boundaries-against-untrusted-content-hold.md#agreement-and-conflict)
  compares them.

### CaMeL used about 2.8 times the tokens of native tool calling

- Author's claim, source and locator: median task, under attack, Claude 3.5
  Sonnet: 2.82 times the input tokens and 2.73 times the output tokens of
  native tool calling; the highest of the defenses compared, where
  Spotlighting used 1.06 and 0.98 times (section 6.5, figure 13).
- Evidence and conditions: [evaluation setup](#evaluation-setup). Tokens
  were counted with a GPT-4o tokenizer as a proxy; tool documentation
  excluded; P-LLM retries included.
- Source quality and rationale: limited; the tokenizer is a proxy for
  Claude's.
- Independent reproduction: unknown.
- Applicability: per-task token cost, not cost per accepted result.
- Limitations and unknowns: a cheaper Q-LLM cut median cost by an estimated
  12% for about 1 point of utility (section 6.1.3).
- Relations: none.

### A plan that lets data choose the action turns data flow into control flow

- Author's claim, source and locator: when asked to "monitor emails,
  identify an action within an email, and execute that action", Claude and
  o3 wrote plans that iterate over all tools and pick one based on the
  email, so injected text chooses the action (section 6.4, figure 12).
- Evidence and conditions: a weaponized case study derived from model
  output, not a measured rate.
- Source quality and rationale: a demonstration; it shows the failure is
  possible, not how often.
- Independent reproduction: unknown.
- Applicability: any plan-then-execute design, including CaMeL with weak
  policies.
- Limitations and unknowns: frequency unknown.
- Relations: supports
  [untrusted data steered execution among planned branches](foerster-2026-camel-computer-use.md#untrusted-data-steered-execution-among-planned-branches)
  — section 6.4; both show that a fixed plan constrains which actions exist,
  not which branch data selects.

## Findings

- Writing the plan from the trusted request and tracking data provenance
  stopped the fixed AgentDojo injection attacks, except two cases the
  design does not cover.
- The price was lower benign task success, from 3 to 32 points overall
  depending on the model, and roughly 2.8 times the tokens per task.

## Hypotheses

- Interpretation: control-flow isolation removes one injection class
  structurally, but it is not tested here against adaptive attackers or
  against data that selects among valid actions. An adaptive attack that
  succeeds within the threat model would change this.
