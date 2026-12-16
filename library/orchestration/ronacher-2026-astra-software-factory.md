+++
id = "ronacher-2026-astra-software-factory"
title = "Astra for Coding: Why Are We Doing This Again?"
source = "Ronacher, A. Astra for Coding: Why Are We Doing This Again? Armin Ronacher's Thoughts and Writings, 2026-09-07. https://lucumr.pocoo.org/2026/9/7/astra-why/"
kind = "practitioner experiment"
date = "2026-09-07"
topics = ["orchestration", "cost-and-models", "human-supervision"]
related = []
+++

# Astra for Coding: Why Are We Doing This Again?

## Scope and currency

[Armin Ronacher](https://lucumr.pocoo.org/2026/9/7/astra-why/) reports an unattended GPT-6 Astra experiment on CPython. He also works on the Pi coding harness, a competing harness interest; the post does not identify the factory's harness version. Last checked 2026-12-15. New model or harness revisions, task decomposition or supervision could change the result. Topics: [Orchestration](../../TOPICS.md#orchestration), [Cost and models](../../TOPICS.md#cost-and-models), and [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### One unattended factory run produced no result its author valued

In “My Slop Factory” and “35 Hours on a Single Prompt”, Ronacher reports one approximately 35-hour run to add virtual threads and lexical scoping to Python. The model chose its workflow and spawned subagents. He stopped it after a net addition of about 75,000 lines and judged the result of no value. He reports 79 commits and approximately 1,400 agent messages, not accepted work.

The evaluation target is the combined model and workflow on one engineering task; the author applied an informal human value judgment, not a stated reproducible acceptance suite. One run, zero accepted results; retries and total human review effort are unknown. There is no controlled baseline; independent reproduction is unknown. The outcome cannot isolate model training from task, harness or lack of supervision.

Ronacher attributes the code problems at least partly to the model: he reports the same problems in his regular programming with Astra, “so it’s not a result of just the factory.” He also faults the setup, calling one 35-hour prompt “stupid,” and says Astra keeps going on an over-large task where earlier models stopped. In a footnote he says his earlier experiments of this kind usually ran shorter and left imperfect but digestible software. These comparisons rest on earlier runs and regular use he does not report in detail, not a controlled test. The account does not separate model behavior from the unattended single-prompt setup.

Ronacher estimates roughly 1 billion tokens and $1,200 in raw API costs for the run, but also says the consumed subscription reset appeared to represent about 4 billion tokens. The source does not reconcile those figures; neither is a verified bill or a complete human-plus-compute cost. With zero accepted results, cost per accepted result is undefined.

### Dense tool-call code made live review harder in the reported run

In “Codegolf Tool Calls”, Ronacher reports dense Python scripts, including manual string edits of C, and says subagents sometimes bypassed the harness's edit tools. He found those operations difficult to follow as they happened and reports similar patterns in generated tests. This is his observation and review judgment, not a measured readability study. The source supplies examples but not an independent reproduction or a controlled comparison. His suggestion that training rewards explain the behavior is speculation, not an established cause.
