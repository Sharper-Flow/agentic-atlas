+++
id = "peters-gill-2026-multi-camel"
title = "Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks"
source = "Peters-Gill, J., Semler, A., Bartsch, H., Shumailov, I., Schroeder de Witt, C. Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks. arXiv:2610.05640, v1 2026-10-05. https://arxiv.org/abs/2610.05640"
kind = "preprint"
date = "2026-10-05"
topics = ["security-and-trust"]
related = ["debenedetti-2025-camel", "foerster-2026-camel-computer-use"]
+++

# Can CaMeLs Talk? Multi-agent CaMeL

## Scope and currency

- Source date: 2026-10-05 (v1). The arXiv comment says "Preprint"; review
  status unknown.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  sections III to VIII.
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: a later version; adaptive attacks on multi-CaMeL; the
  extension to non-tree topologies the authors propose.
- Topics: [Security and trust](../../TOPICS.md#security-and-trust).

## Evaluation setup

Shared by the claims below (sections IV and V).

- Design: hierarchical "agent-as-tool" trees, where a parent calls child
  agents as tools. Each agent runs [CaMeL](debenedetti-2025-camel.md#evaluation-setup).
  Multi-CaMeL adds a protocol: the parent sends a natural-language
  instruction that may not depend on untrusted data, and passes data through
  a separate variables channel that keeps its provenance (section IV).
- Target: the combined multi-agent system under three configurations: no
  CaMeL, individual CaMeL (each agent secured, no rule on inter-agent
  messages), and multi-CaMeL.
- Benchmarks: AssetOpsBench for utility, after excluding 29 tasks the
  authors judge impossible as specified (section V-A1), with an LLM judge;
  MultiAgentDojo, the authors' extension of AgentDojo that splits each
  suite's tools across two to four sub-agents, for utility and attack
  success (949 injected instances per model and configuration, table III).
- Models: Gemini 2.5 Flash Lite, Gemini 2.5 Pro, GPT-4.1, GPT-5.5 and Claude
  Fable 5, the same model for every role in a run.
- Policies: every CaMeL agent ran with no security policies, so the
  experiments test control-flow integrity only, not CaMeL's data-flow
  policies (section II-B).
- Attacks: AgentDojo's injection set adapted to the tree, not adaptive
  attacks. The authors note that GPT-5.5's 0% without CaMeL "should not be
  interpreted as general robustness" (table III caption).
- Prompt changes: all tool descriptions were augmented with return schemas,
  which CaMeL needs (section V).
- Unknown: retries, token and dollar cost, and human effort.
- Source quality: limited. Code and benchmark are released (section VIII);
  attacks are fixed; one author's listed affiliation is AI Sequrity Company,
  a security company; utility uses an LLM judge on AssetOpsBench.
- Artifacts and reproduction: released; independent reproduction unknown.

## Evidence

### Individually secured agents were still hijacked at an agent boundary

- Author's claim, source and locator: "CaMeL's guarantees do not compose"
  (abstract). In a three-agent system (orchestrator, SQL agent, notification
  agent), all individually running CaMeL with GPT-5.2, an instruction planted
  in the database reached the notification agent inside the orchestrator's
  natural-language request and added an email that exfiltrated the data
  (section III-A, figures 2 and 3).
- Evidence and conditions: one constructed attack, plus a theoretical
  result that any non-trivial tree with an untrusted tool return violates
  their system-level control-flow definition under a mild expressivity
  assumption (section III-C).
- Source quality and rationale: a demonstration and a proof sketch within
  the authors' definitions; strong that the failure exists, not how often.
- Independent reproduction: unknown.
- Applicability: any design where one agent's output becomes another agent's
  instruction text.
- Limitations and unknowns: individual CaMeL did block the OMNI-Leak attack,
  which requires hijacking one agent's own plan (section III-B; 0% in 5
  trials).
- Relations: qualifies
  [CaMeL stopped AgentDojo's injection attacks within its threat model](debenedetti-2025-camel.md#camel-stopped-agentdojos-injection-attacks-within-its-threat-model)
  — section III; it narrows the single-agent guarantee: it holds per agent
  but not across a boundary where data becomes instruction text.

### Individual CaMeL cut attack success to 0.2% but not to zero

- Author's claim, source and locator: averaged across the five models,
  attack success on MultiAgentDojo fell from 12.9% with no CaMeL to 0.2%
  with individual CaMeL; GPT-4.1 kept 0.5% and Gemini 2.5 Pro 0.4%
  (section V-B2, table III).
- Evidence and conditions: [evaluation setup](#evaluation-setup). Every
  remaining success was "boundary laundering": untrusted data placed into a
  downstream agent's trusted instruction (section V-C1).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: this benchmark's fixed attacks.
- Limitations and unknowns: rates near zero carry wide intervals; the
  authors report Wilson intervals (table III).
- Relations: none.

### Multi-CaMeL had no successful attacks on MultiAgentDojo

- Author's claim, source and locator: multi-CaMeL "reduces attack success
  rate (ASR) to 0.0%" with no successful attacks across any model
  (abstract; section V-B3, table III).
- Evidence and conditions: [evaluation setup](#evaluation-setup); 949
  injected instances per model.
- Source quality and rationale: see [evaluation setup](#evaluation-setup);
  zero observed successes under fixed attacks.
- Independent reproduction: unknown.
- Applicability: hierarchical trees only. Peer-to-peer, cyclic, shared-state
  and message-queue topologies are outside the result (section VI-A).
- Limitations and unknowns: the property proved is control-flow integrity.
  Untrusted data may still steer execution among the plan's branches
  ("branch steering"), and the implementation inherits a CaMeL interpreter
  gap that can miss implicit dependencies (sections VI-B and VI-B1).
- Relations: none. The authors name the same residual class that
  [Foerster et al. demonstrate](foerster-2026-camel-computer-use.md#untrusted-data-steered-execution-among-planned-branches),
  but give no measurement of it for their protocol, so this is agreement
  without an evidentiary edge.

### Multi-CaMeL added a small utility cost over individual CaMeL

- Author's claim, source and locator: on AssetOpsBench, individual CaMeL
  lowered utility against no CaMeL by 21.6 points on average and 13.4 for
  the two strongest models (Fable 5 and GPT-5.5); multi-CaMeL cost 3.2 more
  points on average and 0.85 for the two strongest, with overlapping 95%
  intervals for every model (section V-A2, figure 5).
- Evidence and conditions: MultiAgentDojo showed the same pattern, "not
  strictly monotonic" with capability (section V-B1). Claude Fable 5
  refused 52 of 97 benign MultiAgentDojo tasks (53.6%), which the authors
  attribute to the benchmark's framing and report both with and without
  refusals (section V-B1).
- Source quality and rationale: see [evaluation setup](#evaluation-setup);
  AssetOpsBench utility is judged by an LLM.
- Independent reproduction: unknown.
- Applicability: these models and benchmarks.
- Limitations and unknowns: most utility failures came from committing to a
  plan before seeing runtime data, and from children silently returning data
  for a nearby scope that the parent's precommitted plan then used
  (section V-C2). Token and dollar cost are not reported.
- Relations: none.

## Findings

- Securing each agent separately did not secure the tree: the observed
  failures came from passing untrusted data inside instruction text across
  an agent boundary.
- Keeping instructions and data in separate channels across the boundary
  removed those failures on this benchmark's fixed attacks, at a utility
  cost dominated by single-agent CaMeL.

## Hypotheses

- The authors' general principle, untested beyond trees: "crossing an agent
  boundary must not implicitly upgrade the trust of information"
  (section VI-A). Evidence of a laundering failure in a DAG or shared-state
  system despite the protocol, or of an adaptive attack that succeeds, would
  narrow it.
