+++
id = "vahdat-2026-decision-context"
title = "Decision Context: Persistent Behavioral Learning for AI Agents"
source = "Vahdat, N., Vaezipoor, P. Decision Context: Persistent Behavioral Learning for AI Agents. arXiv:2611.08644, 2026. Accepted at the NeurIPS 2026 Workshop on Personalized, Aligned, Long-Term Memory for AI Systems (PALM). https://arxiv.org/abs/2611.08644"
kind = "peer-reviewed paper"
date = "2026-11-05"
topics = ["decision-governance", "context", "cost-and-models"]
related = ["zhou-2026-tellonce"]
+++

# Decision Context: Persistent Behavioral Learning for AI Agents

## Scope and currency

- Source date: arXiv v1, 2026-11-05; 12 pages. The arXiv comment says it was
  accepted at the NeurIPS 2026 PALM workshop; the version read is the arXiv
  copy, not a proceedings version.
- Last checked: 2026-12-15, HTML full text of v1. Appendix per-scenario
  scores were not transcribed.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: an evaluation on coding tasks; a benchmark built by
  another team; an ablation that separates compilation, triggering, conflict
  resolution and placement.
- Topics: [Decision governance](../../TOPICS.md#decision-governance),
  [Context](../../TOPICS.md#context),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by all claims below.

- Evaluation target: whether an agent applies a correction learned in one
  session to a new subject in a later session.
- Benchmark: DC-Bench, 71 scenarios across nine behavioural dimensions, in a
  financial-analyst skill and a customer-support skill, not coding. Each
  seed is a real agent trace with author-provided corrections about one
  company; the test asks about another. Tools are mocks with fixed outputs;
  each scenario starts with a fresh memory store (§5).
- Systems: five approaches built by the authors (naive retrieval, annotated
  chunks, graph storage, self-assessment, and forge_dc, which compiles
  corrections and tool-failure signals into imperative rules and injects them
  when a precondition fires), plus Mem0, Zep, AWM and Memp, and no injection.
  The test agent is identical; only the injected context differs (§4, §5).
- Models: Claude Opus 4.7 as agent, GPT-4 as judge, text-embedding-3-small;
  five runs per scenario and approach. The full benchmark was also run on
  Sonnet 4.5, Opus 4.5, Opus 4.6, GPT-4.1 and GPT-5.5 (§6).
- Acceptance: a GPT-4 judge scores each output against a 3- to 8-item
  weighted rubric; programmatic checks of deterministic constraints force a
  score of 0 when they fail (§5).
- Source quality: limited. The authors built the benchmark, all five
  approaches, the rubrics and the AWM and Memp adaptations, and say so
  (§8); 71 scenarios in two non-coding domains; the progression is
  cumulative and does not isolate components. The authors are at the
  Georgian AI Lab (georgian.io), and a title-page note says the first author
  is now at PwC; whether the system is tied to a product is not stated, and
  product interest is unknown.
- Artifacts and reproduction: code and benchmark at
  github.com/NimaVahdat/decision-context-memory and
  github.com/NimaVahdat/decision-context-benchmark; functionality and
  independent reproduction are unknown.

## Evidence

### Compiled rules injected at the decision point reached 95% against 55% for naive retrieval

- Author's claim, source and locator: forge_dc reached 95% mean compliance
  against 55% for naive retrieval, 34% and 49% for the procedural-memory
  baselines AWM and Memp, 12% and 15% for Mem0 and Zep, and 10% with no
  injection (§6, table 2).
- Evidence and conditions: the five-stage progression rose 55, 63, 70, 82,
  95%. Self-assessment of tool-only traces raised implicit learning from 0%
  to 78%, which no correction-only approach reached; forge_dc's step
  measures compilation, conflict resolution, triggering and progressive
  injection together. Across the five other models, forge_dc stayed at 0.93
  to 0.97.
- Source quality and rationale: limited; see the setup. Mem0 and Zep results
  reflect the retrieval configurations used and may improve with tuning, as
  the authors say.
- Independent reproduction: unknown.
- Applicability: partial. Non-coding skills with mocked tools; the agent
  backbone is a frontier model.
- Limitations and unknowns: which component produced the last 13 points is
  not separated.
- Relations: extends
  [TellOnce's diagnostic](zhou-2026-tellonce.md#rules-given-as-context-left-many-past-corrections-unfollowed-scoped-rules-with-checks-did-better)
  — a different team and benchmark also found that stored corrections were
  followed far more often when turned into scoped rules delivered or checked
  where they apply than when retrieved as text.

### The compiled rules used about a tenth of the injected tokens

- Author's claim, source and locator: forge_dc injected 159 tokens per query
  on average against 1,651 for graph storage and 1,705 for naive retrieval
  (table 3); its one-time capture of 25,185 LLM tokens is repaid against
  naive retrieval after about four queries (table 4).
- Evidence and conditions: per-run agent cost was 5,621 LLM tokens against
  11,871 for naive retrieval. Mem0 injected 25 tokens per query but only 4.2%
  of injected runs scored above zero, against 90.7% for forge_dc.
- Source quality and rationale: limited; token accounting on the authors'
  benchmark.
- Independent reproduction: unknown.
- Applicability: direct to the cost of correct context: fewer, imperative
  tokens did better here than more descriptive ones.
- Limitations and unknowns: capture cost grows with corrections; behaviour
  at scale was not measured.
- Relations: none.

### Adding a reason to each rule did not help, and a memory can regress behaviour that was already right

- Author's claim, source and locator: a variant that attaches a one-sentence
  justification to each rule "scores flat or slightly lower than the bare
  directive on every model we tested"; the authors suggest the model then
  evaluates the directive and sometimes overrides it (§7, finding 4). On
  every scenario that no injection already passes, forge_dc still passes,
  while each predecessor fails at least one (§6, finding 6).
- Evidence and conditions: the variant's numbers are not given in the text
  read; the regression check is reported in table 5, not transcribed here.
- Source quality and rationale: limited; the reasoning result is stated
  without numbers, and the mechanism offered is the authors' interpretation.
- Independent reproduction: unknown.
- Applicability: partial; bears on whether rules should carry their
  rationale into the agent's context.
- Limitations and unknowns: a reason may still matter to the people who keep
  the rule, which this does not test.
- Relations: none.

## Findings

- On the authors' 71-scenario benchmark, corrections compiled into short
  imperative rules and injected when their trigger fired were applied far
  more often, and with fewer tokens, than retrieved text or factual memory.

## Hypotheses

- Authors' hypothesis (§8): retrieved corrections detach from behaviour
  because, without a wrong output nearby, they compete poorly for attention,
  and imperative words act as attention magnets. Untested.
- Atlas inference: form and delivery point of a learned rule matter as much
  as retrieval. Counterevidence would be an independent coding benchmark
  where retrieved descriptive corrections do as well.
