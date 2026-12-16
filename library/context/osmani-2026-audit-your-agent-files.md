+++
id = "osmani-2026-audit-your-agent-files"
title = "Audit your Agent files"
source = "Osmani, A. Audit your Agent files. Addy Osmani, 2026-08-27. https://addyosmani.com/blog/audit-your-agent-files/"
kind = "practitioner commentary"
date = "2026-08-27"
topics = ["context"]
related = ["gloaguen-2026-evaluating-agents-md"]
+++

# Audit your Agent files

## Scope and currency

- Source date: 2026-08-27. Last checked: 2026-12-15.
- [Osmani's biography](https://addyosmani.com/bio) says he left Google for Anthropic in 2026 to work on Claude Code, but does not date the transition. His employer on this article's date is unconfirmed. He maintains an agent-skills package and promotes a book.
- Advice concerns agent instructions, skills and Claude Code; model and harness changes can make it stale.
- Topics: [Context](../../TOPICS.md#context).

## Evidence

### Instruction value can expire as systems change

In [Why agent configuration rots](https://addyosmani.com/blog/audit-your-agent-files/#why-agent-configuration-rots), Osmani describes adding rules after mistakes, allowing files to grow and duplicating information already available elsewhere. He reports seeing this in his own files. This is practitioner observation and a proposed mechanism, not a controlled test of the causal chain. Independent reproduction is unknown; a long file is not itself proof of harm.

### Audit removals against representative tasks

In [Audit on a cadence, then test removal](https://addyosmani.com/blog/audit-your-agent-files/#audit-on-a-cadence-then-test-removal), Osmani proposes archiving configuration, inspecting it and testing tasks without removed skills. He calls a single run a smoke test rather than proof. This is advice; no controlled removal experiment is reported. Independent reproduction and long-term outcomes are unknown.

### Repository guidance should supply otherwise unavailable information

In [Do context files help coding agents?](https://addyosmani.com/blog/audit-your-agent-files/#do-context-files-help-coding-agents), Osmani advises recording project-specific checks and constraints rather than generic coding advice. This is an interpretation of multiple studies, not a new experiment. His recommendation extends [Gloaguen et al.'s main comparison](../gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison): the studies and task sets differ, so his account is not independent replication. His own skills interests are relevant; effects depend on what other documentation supplies.
