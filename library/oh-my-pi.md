+++
id = "oh-my-pi"
title = "Oh My Pi: memory and subagent construction"
source = "https://github.com/can1357/oh-my-pi/tree/64445e5f4f0457d94d2914cedc18b214aed7e8a9"
kind = "product documentation and source"
date = ""
topics = ["the-landscape", "context", "state-concurrency-and-recovery", "human-supervision"]
related = ["advance-harness-baseline"]
+++

# Oh My Pi: memory and subagent construction

## Scope and currency

Pinned to commit `64445e5f4f0457d94d2914cedc18b214aed7e8a9`; source date unknown. Last checked 2026-12-15. Recheck when memory backends, agent discovery or prompt construction change. Topics: [The landscape](../TOPICS.md#the-landscape), [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Human supervision](../TOPICS.md#human-supervision).

The repository documentation and prompt templates describe product design, not an evaluation. Artifacts are available; functionality and independent reproduction are unknown.

## Evidence

### Local memory is model-curated and injected per project

The [memory guide](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/memory.md#L3-L28) says memory defaults to off. With the local backend, a background model extracts decisions, constraints and resolved failures from eligible persisted sessions; another consolidates them into a long-term document, a startup summary and skill playbooks ([pipeline](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/memory.md#L68-L86)). Optional `learn` saves agent-captured lessons separately, with redaction and limits. At a later session start the summary and lessons are injected for the current project; the agent can read full artifacts through `memory://` ([recall and lessons](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/memory.md#L22-L44)).

The cited local pipeline describes no human approval step before writing or injection; absence of a described step is not proof no other control exists. Other backends have different scope and recall. The guide instructs agents to treat memory as heuristic rather than current repository authority. The product documentation establishes neither correctness of generated memories nor independent reproduction.

This claim qualifies the [restricted omp tool-set measurement](../experiences/advance-harness-baseline.md#example-restricting-the-omp-tool-set) and its [source record](advance/harness/baseline.md#restricting-tools-reduced-constructed-first-request-characters): those first-request counts excluded project context and memory, while the guide says that, once the local backend has a summary or lesson, session start injects it into the system prompt as a Memory Guidance block. The measurement used omp 19.4.11; the release matching this commit is unknown, and the added size was not measured.

### Subagent templates combine role, supplied context and assignment

The [subagent system template](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/packages/coding-agent/src/prompts/system/subagent-system-prompt.md#L1-L15) renders the agent role, optional context and optional plan; when assignment and plan conflict, it instructs the child to prefer the assignment. The [user template](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/packages/coding-agent/src/prompts/system/subagent-user-prompt.md#L1-L3) inserts the assignment. The [discovery guide](https://github.com/can1357/oh-my-pi/blob/64445e5f4f0457d94d2914cedc18b214aed7e8a9/docs/task-agent-discovery.md#L25-L51) describes project and user definitions and optional parent skills injected before the first child prompt.

These templates are source evidence of intended prompt text, not proof of model compliance. Full instruction precedence and whether all parent conversation context is passed were not established from the examined sources. Runtime and independent reproduction are unknown.
