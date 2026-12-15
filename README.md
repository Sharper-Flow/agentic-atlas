![Agentic Atlas](assets/agentic-atlas-banner.svg)

# Research on agentic software engineering

## What this is

Research on how AI agents can do professional software engineering well, and on the harnesses and workflows that direct, inform, coordinate and check them. It spans the theory of agentic development, how agentic work is organized in practice, and how the systems that run agents should be designed. It treats engineering as continuous discovery of both the problem and the solution, and tries to avoid converting uncertainty into false certainty.

Choosing a design for agents, skills, CLI or MCP tools? Start with
[capability design](patterns/capability-design.md). For troubleshooting, see
[pitfalls and proposed checks](patterns/agent-pitfalls.md).

## Purposes

- Learn before building. Find what research, practice and existing tools already show, so nothing is reinvented without reason.
- Grade the evidence. Separate what is well supported from what is only claimed, and say how strong each source is. Much of this field is new and not yet independently reproduced.
- Keep evidence and decisions apart. Principles guide inquiry; hypotheses are testable expectations; findings are scoped interpretations of evidence; proposals suggest action; decisions require evidence and domain owner approval.
- Reason through designs before committing to them. Use [worked scenarios](docs/evidence.md#reasoned-design-cases) to find weak points and remove machinery that does not earn its place. Test uncertainties that could change the decision.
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

## What the collection holds

Counts from the [15 December 2026 snapshot](https://github.com/Sharper-Flow/agentic-atlas/tree/d4a6f6df4665fb81593dea6656501c0c612b9e0b).
They describe the collection's size, not the strength of its evidence.

| What | Count | Index |
| --- | --- | --- |
| Research topics | 12 | One reading guide each; [subject map](TOPICS.md) |
| Source records | 127 | Curated notes in the [library](library/) |
| Claims with their own heading | 355 | **Evidence** sections in the [library](library/) |
| Syntheses comparing sources | 7 | [Synthesis index](syntheses/syntheses.md) |
| Research questions | 6 | [Question register](questions/questions.md) |
| Glossary terms | 9 | [Glossary](concepts/glossary.md) |
| Working hypotheses | 4 | [Listed below](#working-hypotheses) |
| First-hand experience records | 39 | 48 documented examples; [experience index](experiences/experiences.md) |
| Lessons from experience cases | 12 | [Lesson index](lessons/lessons.md) |
| Anti-patterns | 1 | [Anti-pattern index](anti-patterns/anti-patterns.md) |
| Pattern proposals | 3 | [Pattern index](patterns/patterns.md) |
| Intake notes | 9 | [Inbox](inbox/) |

Source records are not independent studies. For example, Atlas catalogued 23
documents from [Charcoal](library/charcoal/README.md) and
[separately recorded original sources](inbox/charcoal.md#original-source-follow-up)
behind some of their claims. When a Charcoal report summarizes a study that Atlas
also records from the original, the two records describe the same study, not
independent confirmations.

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

A finished framework, a product recommendation or settled answers. Atlas
collects evidence for product decisions. Keep product notes, plans, architecture
specifications, decisions and progress reports in the product's own repository
and cite Atlas from there.

## Browse and contribute

[Why we replaced our harnesses](syntheses/why-we-replaced-our-harnesses.md)
traces what went wrong in Goost, Advance and Concord, what we tried to fix
in place and what we redesigned.

- **What did the source say?** The [library](library/) holds one curated
  note per public source, whether it’s a paper, a specification or someone
  else’s review. Start new sources in the [inbox](inbox/intake.md), then use
  the [source record template](library/record-template.md).
- **What does the evidence add up to?** Atlas [syntheses](syntheses/syntheses.md)
  compare sources. [Open questions](questions/questions.md) identify missing
  evidence. The [glossary](concepts/glossary.md) defines shared terms.
- **What happened in our own work?** Use the [retrospective method](docs/retrospectives.md)
  to record [experiences](experiences/experiences.md). Browse the resulting
  [lessons](lessons/lessons.md) and [anti-patterns](anti-patterns/anti-patterns.md).
  [Patterns](patterns/patterns.md) propose approaches to try.

See [Organizing records](docs/organization.md), the [evidence rubric](docs/evidence.md)
and the [retrieval guide](docs/retrieval.md). Cite and assess evidence. For
decisions in prior work, name the owner who approved them. Do not put secrets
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
