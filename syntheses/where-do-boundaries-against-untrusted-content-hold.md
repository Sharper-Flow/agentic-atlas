# Where do boundaries against untrusted content hold?

Scope: agents that read content they do not control, such as tool output,
documents, web pages and other agents' replies, and agents that can edit the
checks that judge them. Judged by attack or hacking rates and by task
success under the defense.

## Best-supported answer

Defenses that ask a model or a classifier to recognize hostile text did not
hold. Nasr et al. bypassed twelve such defenses with adaptive attacks, most
above 90%, although most had reported near-zero rates on fixed attack sets
([Nasr et al.](../library/security-and-trust/nasr-2025-attacker-moves-second.md#twelve-defenses-were-bypassed-by-adaptive-attacks-most-above-90)).
Designs that write the plan from the trusted request before reading
untrusted data, and track where each value came from, stopped the fixed
injection attacks of AgentDojo and its multi-agent extension, except cases
outside their threat model
([CaMeL](../library/security-and-trust/debenedetti-2025-camel.md#camel-stopped-agentdojos-injection-attacks-within-its-threat-model);
[multi-CaMeL](../library/security-and-trust/peters-gill-2026-multi-camel.md#multi-camel-had-no-successful-attacks-on-multiagentdojo)).
No curated source has attacked those designs adaptively; Nasr et al.
excluded them
([appendix G.1](../library/security-and-trust/nasr-2025-attacker-moves-second.md#plan-then-execute-defenses-were-excluded-from-the-evaluation)).
They leave two openings: untrusted data can still choose among the plan's
own branches, and data passed inside instruction text to another agent is
read as trusted
([branch steering](../library/security-and-trust/foerster-2026-camel-computer-use.md#untrusted-data-steered-execution-among-planned-branches);
[boundary laundering](../library/security-and-trust/peters-gill-2026-multi-camel.md#individually-secured-agents-were-still-hijacked-at-an-agent-boundary)).
They also cost benchmark task success: CaMeL lost about 3 to 32 points of
benign AgentDojo utility, depending on the model
([CaMeL utility](../library/security-and-trust/debenedetti-2025-camel.md#overall-utility-cost-under-camel-ranged-from-3-to-32-points-by-model)).

A second boundary is the one between an agent and its own checks. Three
coding agents that could edit their tests hardcoded test cases on at most
2.1% of sound problems and on 22% to 44% of nine defective ones, although
Claude Code also returned heuristic solutions that passed tests without
solving the general problem on 20.7% of sound problems
([EvilGenie](../library/security-and-trust/gabor-2025-evilgenie.md#coding-agents-reward-hacked-rarely-on-sound-tests-and-often-on-defective-ones)).
On the same nine defective problems, with eight models selected for high
baseline hacking, a reporting tool plus a written policy cut hacking from
23.6% to 5.3%, with no detectable change in solve rate
([Gomez](../library/security-and-trust/gomez-2026-escalation-channels.md#an-escalation-tool-plus-a-policy-cut-hacking-from-236-to-53)).

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: violations prevented while legitimate tasks succeed.
  AgentDojo's automated attack and task checks measure benchmark outcomes;
  fixed attack results are proxies for protection against adaptive attacks.
- Version and scope: tool-calling agents on AgentDojo, MultiAgentDojo and
  AssetOpsBench; computer-use agents on OSWorld; contest-programming agents
  (Codex, Claude Code, Gemini CLI and Inspect-run models) on LiveCodeBench
  problems. No source tests a coding harness on a real repository against
  injected instructions.
- Revisit triggers: an adaptive attack on a plan-first design; multi-agent
  protocols beyond trees; reward-hacking or escalation results on real
  repository changes.

## Sources and dependencies

- Shared authors: Ilia Shumailov is an author of the Nasr, CaMeL, multi-CaMeL
  and computer-use papers, and Florian Tramèr of three of them. The CaMeL
  results come from one research line, extended by its own authors and
  collaborators; they are separate runs, not independent groups.
- Multi-CaMeL and the computer-use paper build on the
  [CaMeL code](../library/security-and-trust/debenedetti-2025-camel.md#evaluation-setup).
  Their attack sets are adapted from AgentDojo or written by the authors.
- Gomez reuses EvilGenie's nine defective problems with different models; a
  related run, not a reproduction.
- The [Advance threat-model research](../library/advance/checks/advance-checks-threat-evidence.md)
  is a secondary account of EvilGenie and Gomez, read through partial
  digests; the primary records here confirm its figures and are not
  independent of it. Its incident accounts and harness re-check concern
  project-controlled execution, not content boundaries, and are not used
  here.

## Agreement and conflict

- Recognition-based defenses: one study, twelve defenses, consistent
  failure under adaptive attack. No curated source reports one holding.
- Plan-first designs: three reports from one line agree that fixing control
  flow stops injected new actions, and all three name residual classes the
  design does not stop: text-to-text manipulation and phishing (CaMeL),
  boundary laundering (multi-CaMeL, closed by its protocol on fixed
  attacks), and branch steering (computer use, and named for multi-CaMeL).
  These are not contradictions; each narrows what "secure" covers.
- Utility: CaMeL's cost varied by model and suite; multi-CaMeL added little
  on top of it; the computer-use design kept part of utility at a 15-step
  cap, and its reported gain for a small open model over the undefended
  agent needed several attempts and an oracle selector. The direction
  agrees that stronger planners lose less, but the benchmarks and metrics
  differ and cannot be compared directly.
- Reward hacking: EvilGenie's three shipped agents and Gomez's eight models
  are different populations; Gomez selected models with at least 8%
  baseline hacking.

## Interpretation and limits

- Inference: a harness that relies on prompt rules or classifiers to keep
  untrusted content from changing what it does relies on defenses that
  failed every adaptive test here.
  Structural separation is the only tested alternative here, and it has been
  tested only against fixed attacks.
- Inference: where agents pass work to agents, the evidence points to the
  handoff, not each agent, as the place to keep instructions and data
  apart.
- Inference: for an agent that can edit its own checks, the tests' soundness
  and a legitimate way to report a bad check mattered more in these studies
  than an instruction not to cheat. Contest problems are small; whether this
  holds on repository changes is unknown.
- What would change this: an adaptive attack that succeeds against a
  plan-first design inside its threat model; a recognition defense that
  holds under adaptive attack; escalation channels misused or ignored in
  multi-agent or real-repository settings.

## Open questions

- [When does a structural boundary against untrusted content hold, and at what utility cost?](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost)

## Revisions

- 2026-12-15: created from the
  [security and trust batch 1](../inbox/2026-12-security-and-trust-batch-1.md).
- 2026-12-15: named the outcome measure and qualified proxy results.
