+++
id = "anthropic-building-effective-agents"
title = "Building effective agents"
source = "https://www.anthropic.com/research/building-effective-agents"
kind = "vendor guidance"
date = "2024-12-19"
topics = ["orchestration", "cost-and-models"]
related = []
+++

# Building effective agents

## Scope and currency

Anthropic Engineering published this on 2024-12-19; checked 2026-12-14. The
page metadata reports a modification on 2026-10-09, and the page notes that
much of its tooling landscape has changed since publication; the checked text
is that revision. Model, harness and customer-task details are unknown. Further
source revision and new comparative evaluations could make these
recommendations stale. Topics:
[orchestration](../TOPICS.md#orchestration) and
[cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Anthropic distinguishes fixed workflows from model-directed agents

In [What are agents?](https://www.anthropic.com/research/building-effective-agents#what-are-agents),
Anthropic defines workflows as LLMs and tools orchestrated by predefined code
paths, and agents as systems in which the LLM dynamically directs process and
tool use. In [When to use agents](https://www.anthropic.com/research/building-effective-agents#when-and-when-not-to-use-agents),
Anthropic recommends starting with the simplest solution, including a single
call with retrieval where sufficient; it recommends workflows for predictability
on well-defined tasks and agents for flexibility, noting cost and latency
trade-offs. Anthropic's *agent* is narrower than the
[glossary term](../concepts/glossary.md#agent), which would also cover its
workflows.

This is vendor guidance based on experience, not a controlled comparison;
Anthropic sells the models these systems use. Its scope is LLM applications;
applicability to a particular task is unknown. Methods, task counts and independent reproduction are unknown; the page itself
is available, but runnable artifacts for these general claims are unspecified.

### Anthropic describes feedback and stopping conditions for open-ended agents

In [Agents](https://www.anthropic.com/research/building-effective-agents#agents),
Anthropic says agents can be used for open-ended problems where the number of
steps is hard to predict, a fixed path cannot be hardcoded and the model's
decisions can be trusted to some degree. It calls environmental "ground truth"
at each step crucial and describes stopping conditions, such as a maximum
number of iterations, as common. It warns of higher costs and compounding
errors, and recommends extensive sandbox testing with appropriate guardrails.
In [Coding agents](https://www.anthropic.com/research/building-effective-agents#b-coding-agents),
it describes automated tests as feedback and says human review remains crucial.

This is vendor guidance and an experience-based account, not evidence that a
particular guardrail or test suffices. Applicability depends on the task and
environment. Methods and independent reproduction for these general
recommendations are unknown; artifact availability and functionality are unknown.

### Anthropic recommends understandable tool interfaces

In [Prompt engineering your tools](https://www.anthropic.com/research/building-effective-agents#appendix-2-prompt-engineering-your-tools),
Anthropic recommends investing in tool descriptions, boundaries and testing.
It notes that diff chunk counts and escaping code inside JSON can be harder for
models to produce than alternative representations. It recommends changing
arguments so mistakes are harder to make. It reports that its SWE-bench agent
made mistakes with relative file paths and used the tool flawlessly once the
tool required absolute paths.

This is vendor guidance, not an independent comparison of formats.
Applicability depends on the model and interface. The page provides examples
but not a general controlled method; artifact availability, functionality and
independent reproduction are unknown.

### Anthropic cautions that framework abstraction can hide prompts and invite complexity

In [When and how to use frameworks](https://www.anthropic.com/research/building-effective-agents#when-and-how-to-use-frameworks),
Anthropic says frameworks simplify low-level tasks such as calling LLMs and
defining tools, but often add abstraction that obscures prompts and responses
and makes them harder to debug, and can tempt developers to add complexity. It
suggests starting with LLM APIs directly and, when using a framework,
understanding the underlying code, since incorrect assumptions about it are a
common source of customer error.

This is vendor guidance, not a controlled comparison of frameworks. Anthropic
sells the models these systems use and lists its own Claude Agent SDK among the
frameworks. Applicability depends on the framework and task; methods, artifact
status and independent reproduction are unknown.
