+++
id = "horthy-2026-context-engineering"
title = "Context engineering with Dex Horthy"
source = "Horthy, D., interviewed by Gergely Orosz. Context engineering with Dex Horthy. The Pragmatic Engineer, 2026-07-15. https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy"
kind = "practitioner interview"
date = "2026-07-15"
topics = ["intent", "context", "human-supervision", "cost-and-models"]
related = []
+++

# Context engineering with Dex Horthy

## Scope and currency

- Last checked: 2026-12-15, against the publisher's episode summary and
  automatic captions. Quotations use automatic captions.
- Gergely Orosz interviews Dex Horthy, CEO and cofounder of HumanLayer, an
  agent vendor with a commercial interest in the subject.
- Scope: Horthy's reported software-development practices; models and task
  populations are not fully specified. New model or harness revisions may
  change the trade-offs.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Human supervision](../../TOPICS.md#human-supervision),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Horthy uses intentional compaction between development phases

The [episode summary](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy),
key observation 6, reports that Horthy compresses a noisy session into a
Markdown document and starts a fresh session with that document. His example
separates research, design and planning and places human review at design.
At [1:07:12](https://www.youtube.com/watch?v=Usufn8IQJgw&t=4032s), Horthy
describes the research step: “read a bunch of code and turn it into a doc.”
This is an unmeasured practitioner account, not evidence that resets
improve outcomes or preserve all constraints. Independent reproduction,
task success rates and the contents retained or lost are unknown.
Applicability is limited to similar agent-assisted development workflows.

### An unattended software factory left its operators unable to diagnose production promptly

The [episode summary](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy),
key observation 2, reports that Horthy's team stopped an experiment after
four months of shipping unread agent-written code. Production failed, the
model could not find the cause, and people spent days identifying a
primary key routed through the codebase that needed a different object type,
and three weeks relearning the codebase. At [45:57](https://www.youtube.com/watch?v=Usufn8IQJgw&t=2757s),
Horthy says, “We could not get Opus 4.1 to actually find the root cause.”
This is one retrospective account, with no independent reproduction or controlled
baseline. It illustrates recovery and understanding costs rather than a
measured failure rate across teams.

### Horthy advises starting with the strongest model before optimizing cost

The [episode summary](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy),
key observation 7, attributes to Horthy advice to start with the strongest
model and optimize token costs when scale makes them consequential. This is
advice based on his assumption that engineering time is the bottleneck, not
a cost-per-accepted-result study. Independent reproduction and crossover
points are unknown; applicability depends on labor costs, task mix and budget.
