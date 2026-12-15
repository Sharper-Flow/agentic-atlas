# Research on agentic software engineering

## What this is

Research on how AI agents can do professional software engineering well, and on the harnesses and workflows that direct, inform, coordinate and check them. It spans the theory of agentic development, how agentic work is organized in practice, and how the systems that run agents should be designed. It treats engineering as continuous discovery of both the problem and the solution, and tries to avoid converting uncertainty into false certainty.

## Purposes

- Learn before building. Find what research, practice and existing tools already show, so nothing is reinvented without reason.
- Grade the evidence. Separate what is well supported from what is only claimed, and say how strong each source is. Much of this field is new and not yet independently reproduced.
- Keep evidence and decisions apart. Findings, hypotheses, proposals and agreed decisions stay distinct. A finding becomes a decision only when it is approved.
- Test ideas before committing to them. Walk whole scenarios through a design to find weak joins and remove machinery that does not earn its place.
- Make agentic work trustworthy, affordable and repeatable. Judge cost and quality by the accepted result, not by the attempt.
- Serve people and agents alike. Written for human judgment, and organized by meaning so an agent can find the right thing quickly.

## Topics

- Context: what an agent should know, when, and how much, and what makes context correct rather than merely small.
- Intent: drawing out what a person wants early, finding the gaps, and keeping goals and constraints intact as work changes hands.
- Decision governance: who decides what, how rules carry strength and are enforced, and how knowledge is promoted, revised or rolled back.
- Orchestration: how work is split, delegated, coordinated and adapted, including coordination written as code rather than fixed sequences.
- Verification: how results are checked independently of the agent that produced them, and when to escalate.
- Information organization: naming, grouping and hierarchy that make code and records easy for agents to navigate.
- State, concurrency and recovery: memory that outlasts a run, parallel agents and merging, and resuming after failure.
- Cost and models: budgets, stopping, model choice, and how the model and the system around it interact.
- Security and trust: boundaries that hold whether or not a model complies, and outside content treated as data rather than instructions.
- Adoption: working on a fresh project versus an existing codebase with its own conventions.
- The landscape: existing harnesses, methods and tools, studied as sources of ideas and evidence.

## North stars

- The agent works on the problem; the harness manages what the agent needs to know.
- Deliver the work "with an absolute minimum context load needed." This means what a model must see at once, not the total tokens used.
- Agents experiment within constraints and escalate material changes.
- Organize structure and output "semantically so they are optimally organized for fast agentic retrieval." "Naming schemas, grouping, and hierarchy is EVERYTHING."
- "Whether I decide or the agent decides something depends on who has ownership of that domain."
- Independent verification, not agent self-attestation.
- "Simple and fast is best."
- "Challenge your assumptions and preferences."

## Recurring themes in the evidence

These are observations from the research, not stated principles.

- The system owns control and permissions, and the model proposes.
- Structured records hold up better than free-text summaries.
- Delegation, extra agents and extra context have to earn their cost.
- Rules that matter are enforced by the environment, not by prompts.

## What you will not find

A finished framework, a product recommendation or settled answers. The research is evidence for decisions, not the decisions themselves.

## Browse and contribute

The recurring themes above were supplied with the project charter; this
collection does not yet substantiate them. Check them against incoming evidence.
The authoritative index is Git-tracked, linked Markdown; reading needs no
Python. Browse the [subject map](TOPICS.md):

[Context](TOPICS.md#context) · [Intent](TOPICS.md#intent) ·
[Decision governance](TOPICS.md#decision-governance) ·
[Orchestration](TOPICS.md#orchestration) · [Verification](TOPICS.md#verification) ·
[Information organization](TOPICS.md#information-organization) ·
[State, concurrency and recovery](TOPICS.md#state-concurrency-and-recovery) ·
[Cost and models](TOPICS.md#cost-and-models) ·
[Security and trust](TOPICS.md#security-and-trust) ·
[Adoption](TOPICS.md#adoption) · [The landscape](TOPICS.md#the-landscape).

Incoming public links and notes belong in `inbox/`; curated records belong in
`library/`. These directories may be empty until material arrives. Follow
[Organizing records](docs/organization.md) to add research. Do not put secrets
or private material in this public repository, or publish third-party full
texts without the necessary rights.

## Navigate with Graphify

[Graphify](https://github.com/Graphify-Labs/graphify) is the first tool to try
for navigating the collection's links. It is optional; Markdown remains the
source of truth. Version 0.9.130 can build a local graph from repository
documents:

```sh
uv tool install 'graphifyy==0.9.130'
graphify --version
GRAPHIFY_BACKEND=none graphify update . --no-cluster
```

Run the update from the repository root. It writes `graphify-out/graph.json`;
the graph contains document heading nodes and Markdown reference edges, not
inferred semantic links. Use Graphify's `explain` or `path` commands to explore
the graph, and return to the source notes to assess evidence. Rebuild generated
graphs after the notes change.

Do not enable automatic external or paid extraction. Before sending content to
any service, identify and pin the backend and obtain operator approval.
Embeddings may be useful as rebuildable aids through existing tooling when
appropriate; this collection does not depend on them or assume Graphify
provides them.

## Optional helpers

The standard-library helpers need Python 3.11 or later. From the repository root:

```sh
python3 -m atlas init
python3 -m atlas check
python3 -m atlas list
python3 -m unittest discover -s tests
```

`init` creates `inbox/` and `library/` without replacing files. `check`
validates the library. `list` emits metadata as JSON, newest dated records
first, then undated records, with IDs breaking ties. Use `--topic` for a
case-insensitive exact topic and `--limit` for a positive result count.
Agents should also follow [AGENTS.md](AGENTS.md).

## License

[MIT](LICENSE). Check third-party source rights separately.
