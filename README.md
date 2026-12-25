![Agentic Atlas](assets/agentic-atlas-banner.svg)

# Research on agentic software engineering

Agentic Atlas studies how software teams can work effectively with AI agents.
It brings together research on agentic development and accounts of how teams
use agents in practice. A central question is how to design the systems that
run agents, known as *harnesses*, to provide context, coordinate tasks, and
check results.

As engineers build software, their understanding of both the problem and the
solution evolves. Atlas distinguishes what the evidence supports from what
remains uncertain.

If you're designing an agent, a skill, a command-line interface, or an MCP
tool, start with [capability design](patterns/capability-design.md). If you're
troubleshooting, see [common pitfalls and proposed checks](patterns/agent-pitfalls.md).

## Goals

- **Learn before building.** Check what research, practical experience, and
  existing tools can teach you before starting from scratch.
- **Assess the [evidence](concepts/glossary.md#evidence).** Explain how strongly each source
  supports its claims. Many results in this field still lack independent confirmation.
- **Distinguish evidence from decisions.** Principles guide inquiry. Hypotheses
  make testable predictions. Findings interpret evidence within a specific
  scope. Proposals suggest actions. Decisions require evidence and approval
  from the domain owner.
- **Test designs before committing to them.** Use [worked scenarios](docs/evidence.md#reasoned-design-cases)
  to spot weaknesses and unnecessary complexity. Test the assumptions that
  could change your decision.
- **Make agentic work trustworthy, affordable, and repeatable.** Judge cost
  and quality by the accepted result, not by a single attempt.
- **Write for people and agents.** Explain the evidence so people can judge
  it for themselves. Organize it by subject so agents can find it quickly.

## Topics

Choose a question below or browse the [subject map](TOPICS.md) for related topics.

<!-- BEGIN GENERATED topic-breadth -->
![Source records per topic: Verification 117; Cost and models 87; Context 83; Orchestration 78; The landscape 46; Intent 40; Security and trust 39; Human supervision 38; State, concurrency, and recovery 37; Code review 30; Information organization 30; Decision governance 23; Adoption 15; Interface design 6. A record can carry several topics, so counts do not sum to 312. Each square is one source record. Counts show size, not evidence strength.](assets/topic-breadth.svg)
<!-- END GENERATED topic-breadth -->

- [Context](topics/context.md): What information does an agent need at each step? How do you tell whether its context is accurate and complete, not just brief?
- [Intent](topics/intent.md): How do you clarify what someone wants, spot gaps early, and preserve goals and constraints across handoffs?
- [Decision governance](topics/decision-governance.md): Who owns each decision? How do teams turn findings into guidance, decide how binding it is, and enforce or revise it?
- [Orchestration](topics/orchestration.md): How do you divide, delegate, and coordinate work? When should code adapt the plan rather than follow a fixed sequence?
- [Human supervision](topics/human-supervision.md): How much work can one person oversee? How do interruptions, trust, and decision fatigue affect what they notice?
- [Interface design](topics/interface-design.md): How can agents develop a fitting visual direction and check what they render?
- [Verification](topics/verification.md): How can you check a result independently of the agent that produced it? When should you escalate a problem?
- [Code review](topics/code-review.md): Who should review a change, when, and with what information?
- [Information organization](topics/information-organization.md): How do names, groupings, and hierarchies help agents navigate code and records?
- [State, concurrency, and recovery](topics/state-concurrency-and-recovery.md): How do you preserve state between runs, merge work from parallel agents, and recover from failures?
- [Cost and models](topics/cost-and-models.md): How do the model and its harness interact? How do you choose a model, set a budget, and decide when to stop?
- [Security and trust](topics/security-and-trust.md): Which safeguards hold even if a model ignores instructions? How do you keep agents from treating outside content as commands?
- [Adoption](topics/adoption.md): How does introducing agents into an established codebase differ from starting a new project with them?
- [The landscape](topics/the-landscape.md): What can we learn from existing harnesses, methods, and tools?

## Collection at a glance

<!-- BEGIN GENERATED collection-stats -->
![Collection map. 14 research topics organize 312 source records. 40 intake notes feed source records, which contain 868 claims. 29 syntheses compare claims and raise 28 research questions: 24 open, 4 investigating. 55 experience records lead to 16 lessons and 6 anti-patterns. 11 pattern proposals draw on claims and lessons. Each square is one item. Counts show size, not evidence strength.](assets/collection-map.svg)

Counts are generated by `scripts/collection_stats.py` from the files in this revision and describe size, not [evidence strength](docs/evidence.md).

| Category | Count | Index |
| --- | --- | --- |
| Research topics | 14 | The [subject map](TOPICS.md) links to a reading guide for each topic. |
| Source records | 312 | Curated notes in the [library](library/) |
| Claims with individual headings | 868 | **Evidence** sections in the [library](library/) |
| Syntheses comparing sources | 29 | [Synthesis index](syntheses/syntheses.md) |
| Research questions | 28 | 24 open, 4 investigating; [question register](questions/questions.md) |
| Glossary terms | 113 | [Glossary](concepts/glossary.md) |
| Working hypotheses | 4 | [Listed below](#working-hypotheses) |
| First-hand experience records | 55 | 80 documented examples; [experience index](experiences/experiences.md) |
| Lessons from experience | 16 | [Lesson index](lessons/lessons.md) |
| Anti-patterns | 6 | [Anti-pattern index](anti-patterns/anti-patterns.md) |
| Pattern proposals | 11 | [Pattern index](patterns/patterns.md) |
| Intake notes | 40 | [Inbox](inbox/) |
<!-- END GENERATED collection-stats -->

Source counts can exceed study counts. A paper and a review that summarizes
it count as two sources, not two independent studies.

## Guiding principles

- The agent works on the problem; the harness manages what the agent needs to know.
- Deliver the work "with an absolute minimum context load needed." Context load refers to how much the model needs to see at once, not how many tokens it uses in total.
- Agents experiment within constraints and escalate material changes.
- Organize structure and output "semantically so they are optimally organized for fast agentic retrieval." "Naming schemas, grouping, and hierarchy is EVERYTHING."
- "Whether I decide or the agent decides something depends on who has ownership of that domain."
- Verify results independently rather than relying on the agent's own assessment.
- "Simple and fast is best."
- "Challenge your assumptions and preferences."

Look for evidence that could change your conclusions, not just evidence that supports them.

## Working hypotheses

These are predictions to test, not findings.

| Hypothesis | What would count against it? |
| --- | --- |
| Agents act more safely and accountably when the model proposes actions and the system controls permissions and execution. | A model that controls its own permissions performs just as well on the same safety and accountability tests. |
| Structured records preserve and retrieve relevant evidence more accurately than free-text summaries. | Free-text summaries preserve and retrieve the evidence at least as accurately at a comparable cost. |
| Whether delegating work, adding agents, or providing more context lowers the cost per accepted result depends on the task. | These changes consistently lower costs across task types at the same level of quality. |
| Rules enforced by the environment hold more reliably than rules stated only in prompts. | A reproducible adversarial test shows that prompt-only rules hold just as reliably under comparable conditions. |

The [research on human supervision](syntheses/human-supervision.md) qualifies
the delegation hypothesis. Higher throughput and lower
reported workload alone don't show that people spend less time per
independently accepted change at the same level of quality.

## Research and product decisions

Atlas provides evidence to help you make product decisions. It doesn't
offer a finished framework, recommend a product, or claim to have settled
the questions it studies.

Keep product notes, plans, architecture specifications, decisions, and
progress reports in the product's own repository. Cite the relevant Atlas
research there.

## Browse and contribute

[Why we replaced our harnesses](syntheses/why-we-replaced-our-harnesses.md)
traces what went wrong in Goost, Advance, and Concord. It explains what we
tried to fix in place and what we redesigned. [What the harness evolution selected for](syntheses/what-the-harness-evolution-selected-for.md)
reads the same history for recurring pressures and compares them with research.

- **What did the source say?** The [library](library/) holds one curated
  note per public source, whether it's a paper, a specification, or a review.
  Add new sources to the [inbox](inbox/intake.md), then use
  the [source record template](library/record-template.md).
- **What does the evidence show?** The [syntheses](syntheses/syntheses.md)
  compare sources. [Open questions](questions/questions.md) identify missing
  evidence. The [glossary](concepts/glossary.md) defines shared terms.
- **What happened in our own work?** Use the [retrospective method](docs/retrospectives.md)
  to record [experiences](experiences/experiences.md). Browse the resulting
  [lessons](lessons/lessons.md) and [anti-patterns](anti-patterns/anti-patterns.md).
  [Patterns](patterns/patterns.md) propose approaches to try.
- **How should project knowledge move through a build?** The
  [agentic development lifecycle](patterns/agentic-development-lifecycle.md)
  proposes a small model for separating planning from durable spec, with
  hypotheses for testing it. It is a proposal, not a settled framework.
- **What can I run?** Calculate [cost per accepted repair](patterns/cost-per-accepted-result.md#reuse-the-calculation)
  or replay [a blind review](examples/verification/README.md) and
  [a tool veto](examples/enforcement/README.md) on synthetic tasks.
  To test how well readers find evidence, try the
  [fresh-reader exercise](docs/retrieval.md#fresh-reader-exercise).

Before contributing, read [Organizing records](docs/organization.md), the
[evidence rubric](docs/evidence.md), and the [retrieval guide](docs/retrieval.md).
Cite and assess the evidence. When describing a past decision, name the
owner who approved it.

This repository is public. Never include secrets or private material.
Publish the full text of a third-party work only if you have the necessary rights.

## Navigate with Graphify

To explore connections between documents, try
[Graphify](https://github.com/Graphify-Labs/graphify) first. It's optional;
the Markdown files remain the source of truth. To build and explore a local
graph with version 0.9.130, run these commands from the repository root:

```sh
uv tool install 'graphifyy==0.9.130'
graphify --version
GRAPHIFY_BACKEND=none graphify update . --no-cluster
graphify explain 'README.md'
graphify path 'README.md' 'organization.md'
```

The `update` command writes the graph to `graphify-out/graph.json`, which
Git ignores. The graph uses headings as nodes and Markdown links as edges.
It doesn't infer connections from the meaning of the text.

Use `explain` to inspect a node's links and `path` to trace a route between
two nodes. Return to the source notes to assess the evidence. Rerun `update`
whenever the notes change.

Do not enable automatic external or paid extraction. Before sending content to
any service, identify the backend, pin it, and obtain operator approval.
If your existing tools support embeddings, treat them as a search index
you can rebuild. Atlas doesn't require embeddings or assume that Graphify
provides them.

## Validate contributions

Use the [writing guide](docs/writing.md) when writing or reviewing records.
Manually review the metadata and underlying claims, check for duplicate IDs
and citations, and verify links and references to related records. See
the automated checks and manual checklist in
[Organizing records](docs/organization.md#check-the-collection). Agents should
also follow [AGENTS.md](AGENTS.md).

## License

[MIT](LICENSE). Check third-party source rights separately.
