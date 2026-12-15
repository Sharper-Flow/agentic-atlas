![Agentic Atlas](assets/agentic-atlas-banner.svg)

# Research on agentic software engineering

## What this is

Research on how AI agents can do professional software engineering well, and on the harnesses and workflows that direct, inform, coordinate and check them. It spans the theory of agentic development, how agentic work is organized in practice, and how the systems that run agents should be designed. It treats engineering as continuous discovery of both the problem and the solution, and tries to avoid converting uncertainty into false certainty.

Building or troubleshooting agents, skills, CLI or MCP tools?
Start with [pitfalls and proposed checks](patterns/agent-pitfalls.md).

## Purposes

- Learn before building. Find what research, practice and existing tools already show, so nothing is reinvented without reason.
- Grade the evidence. Separate what is well supported from what is only claimed, and say how strong each source is. Much of this field is new and not yet independently reproduced.
- Keep evidence and decisions apart. Principles guide inquiry; hypotheses are testable expectations; findings are scoped interpretations of evidence; proposals suggest action; decisions require evidence and domain owner approval.
- Test ideas before committing to them. Walk whole scenarios through a design to find weak joins and remove machinery that does not earn its place.
- Make agentic work trustworthy, affordable and repeatable. Judge cost and quality by the accepted result, not by the attempt.
- Serve people and agents alike. Written for human judgment, and organized by meaning so an agent can find the right thing quickly.

## Topics

Browse the [subject map](TOPICS.md) for related topics and fast paths.

- [Context](topics/context.md): what an agent should know, when, and how much, and what makes context correct rather than merely small.
- [Intent](topics/intent.md): drawing out what a person wants early, finding the gaps, and keeping goals and constraints intact as work changes hands.
- [Decision governance](topics/decision-governance.md): who decides what, how rules carry strength and are enforced, and how knowledge is promoted, revised or rolled back.
- [Orchestration](topics/orchestration.md): how work is split, delegated, coordinated and adapted, including coordination written as code rather than fixed sequences.
- [Human supervision](topics/human-supervision.md): supervisory capacity, attention, interruptions, trust calibration, decision fatigue and situational awareness.
- [Verification](topics/verification.md): how results are checked independently of the agent that produced them, and when to escalate.
- [Information organization](topics/information-organization.md): naming, grouping and hierarchy that make code and records easy for agents to navigate.
- [State, concurrency and recovery](topics/state-concurrency-and-recovery.md): memory that outlasts a run, parallel agents and merging, and resuming after failure.
- [Cost and models](topics/cost-and-models.md): budgets, stopping, model choice, and how the model and the system around it interact.
- [Security and trust](topics/security-and-trust.md): boundaries that hold whether or not a model complies, and outside content treated as data rather than instructions.
- [Adoption](topics/adoption.md): working on a fresh project versus an existing codebase with its own conventions.
- [The landscape](topics/the-landscape.md): existing harnesses, methods and tools, studied as sources of ideas and evidence.

## North stars

- The agent works on the problem; the harness manages what the agent needs to know.
- Deliver the work "with an absolute minimum context load needed." This means what a model must see at once, not the total tokens used.
- Agents experiment within constraints and escalate material changes.
- Organize structure and output "semantically so they are optimally organized for fast agentic retrieval." "Naming schemas, grouping, and hierarchy is EVERYTHING."
- "Whether I decide or the agent decides something depends on who has ownership of that domain."
- Independent verification, not agent self-attestation.
- "Simple and fast is best."
- "Challenge your assumptions and preferences."

Research should actively seek evidence that would change our conclusions, not merely evidence that reinforces them.

## Working hypotheses

These are predictions to test, not findings. Each names the evidence that would
count against it:

- Agents act more safely and accountably when the system owns control and
  permissions and the model only proposes. A model-controlled permission
  system that is as safe and accountable under the same tests would count
  against this prediction.
- Structured records preserve and retrieve relevant evidence more accurately
  than free-text summaries. Summaries that do so at least as accurately at
  comparable cost would count against this prediction.
- Whether delegation, more agents or extra context reduce cost per accepted
  result depends on the task. Consistent savings across task types at equal
  quality would count against this prediction. The [human supervision comparison](syntheses/human-supervision.md)
  qualifies this hypothesis: measured throughput and perceived workload do not
  establish human time per independently accepted change at equal quality.
- Rules enforced by the environment hold more reliably than rules stated only
  in prompts. A reproducible adversarial evaluation in which prompt-only rules
  hold as reliably under comparable conditions would count against this
  prediction.

## What you will not find

A finished framework, a product recommendation or settled answers. The research is evidence for decisions, not the decisions themselves.

## Browse and contribute

[Why we replaced our harnesses](syntheses/why-we-replaced-our-harnesses.md)
traces what went wrong in Goost, Advance and Concord, what we tried to fix
in place and what we redesigned.

The index is linked Markdown. Each topic above links to a reading guide; the
[subject map](TOPICS.md) retains the canonical subject headings and slugs.

The `library/` holds curated notes per upstream source. Atlas
[syntheses](syntheses/syntheses.md) compare evidence across sources;
[experiences](experiences/experiences.md) describe first-hand cases,
[lessons](lessons/lessons.md) derive insights, and
[patterns](patterns/patterns.md) offer proposals. The
[inbox](inbox/intake.md) holds incoming material, not curated records.

Start with [intake](inbox/intake.md) for public links, then use the
[source record template](library/record-template.md) for curated research.
[Organizing records](docs/organization.md) connects the
[evidence rubric](docs/evidence.md), [synthesis index](syntheses/syntheses.md),
[open questions](questions/questions.md) and [glossary](concepts/glossary.md).
Use the [patterns index](patterns/patterns.md) for transferable proposals and
the [retrieval guide](docs/retrieval.md) to check how well a batch can be found.
For first-hand experience from our own prior work, use the
[retrospective ingestion method](docs/retrospectives.md) and browse
[experiences](experiences/experiences.md), [lessons](lessons/lessons.md) and
[anti-patterns](anti-patterns/anti-patterns.md).
These starter files are guides, not research findings. Cite and assess evidence,
and name the owner who approves any decision. Do not put secrets or private
material in this public repository, or publish third-party full texts without
the necessary rights.

## Navigate with Graphify

[Graphify](https://github.com/Graphify-Labs/graphify) is the first tool to try
for navigating the collection's links. It is optional; Markdown remains the
source of truth. Version 0.9.130 can build a local graph from repository
documents:

```sh
uv tool install 'graphifyy==0.9.130'
graphify --version
GRAPHIFY_BACKEND=none graphify update . --no-cluster
graphify explain 'README.md'
graphify path 'README.md' 'organization.md'
```

Run these from the repository root. The update writes the Git-ignored
`graphify-out/graph.json`; the graph contains document heading nodes and
Markdown reference edges, not inferred semantic links. `explain` describes one
node's links and `path` traces a route between two nodes. Return to the source
notes to assess evidence. Rerun the update whenever notes change so the graph
matches them.

Do not enable automatic external or paid extraction. Before sending content to
any service, identify and pin the backend and obtain operator approval.
Embeddings may be useful as rebuildable aids through existing tooling when
appropriate; this collection does not depend on them or assume Graphify
provides them.

## Validate contributions

Use the [writing guide](docs/writing.md) when writing or reviewing records.
Manually check record metadata, duplicate IDs and citations, related targets,
links and the underlying claims as described in
[Organizing records](docs/organization.md#check-the-collection). Agents should
also follow [AGENTS.md](AGENTS.md).

## License

[MIT](LICENSE). Check third-party source rights separately.
