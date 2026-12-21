# Agentic development lifecycle

Status: proposal

The agentic development lifecycle (ADLC) is a proposed method for how agents
and people shape, carry, promote and discard project knowledge across the
stages of building software. It is a theory first: a small set of nouns,
verbs, modes and typed record shapes. Tools are optional implementations of
parts of it, the way Git's commands sit on top of a small, stable object model.

Nothing here is a finding. Each part is a proposal or a hypothesis, checked
against Atlas evidence in [Evidence and hypotheses](evidence.md). Topics:
[Context](../TOPICS.md#context), [Decision governance](../TOPICS.md#decision-governance),
[Intent](../TOPICS.md#intent).

## The problem it addresses

Agent-built projects accumulate two kinds of text that look alike but behave
differently:

- **Planning material** serves one change. It holds options, research, open
  questions and rejected paths. It is useful while a decision is open and
  misleading once it is closed.
- **Durable knowledge** describes what stays true of the product: domain
  rules, data invariants, contracts, operating limits and the reasons behind
  consequential choices.

When both share one undifferentiated folder, agents read stale deliberation as
current truth, and durable documents grow with thinking-out-loud. When writing
is handed entirely to a deterministic tool, nothing judges what belongs. The
ADLC separates the two by lifecycle and trust, keeps judgment with the agent,
and gives shape enforcement to code. See
[plans versus durable docs](../library/charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics).

## Contents

| File | Holds |
| --- | --- |
| [Model](model.md) | The core nouns, verbs and invariants |
| [Modes](modes.md) | How greenfield work, large features and maintenance differ |
| [Record shapes](record-shapes.md) | Typed schemas for each record kind and the checks that enforce them |
| [Evidence and hypotheses](evidence.md) | What Atlas supports, qualifies or challenges, and how to test the method |

## Principles

1. **Separate by lifecycle and trust, not by topic.** Planning and durable
   knowledge may cover the same subject; they differ in how long they live
   and whether they are authoritative.
2. **The agent judges content; code enforces shape.** A checker rejects a
   record that breaks its schema and never rewrites it. The agent revises.
3. **Promotion is explicit and reviewed.** Nothing becomes durable by
   accumulation. A decision moves into the spec in one reviewed change.
4. **Discard is the default for planning.** Version history keeps the record;
   the working tree shows only current truth.
5. **Every must-hold rule names its enforcer:** a test, a constraint, a check
   or a named reviewer.
6. **Removing a control is as easy as adding one.** Each gate records what it
   protects, so it can be retired when that protection moves elsewhere.
7. **The model stays small.** New tools must fit the existing nouns and verbs.
   Changing the model is a decision, recorded like any other.
