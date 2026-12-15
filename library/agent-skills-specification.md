+++
id = "agent-skills-specification"
title = "Agent Skills specification"
source = "https://agentskills.io/specification"
kind = "specification"
date = ""
topics = ["information-organization"]
related = []
+++

# Agent Skills specification

## Scope and currency

Source date and specification revision unknown; checked 2026-12-14. Revisions
or client implementation changes may affect applicability. Topic:
[information organization](../TOPICS.md#information-organization).

## Evidence

### Skill metadata precedes body instructions

The Agent Skills specification's [description field](https://agentskills.io/specification#description-field)
says the required description should describe what the skill does and when to
use it, with identifying keywords. Its [progressive disclosure](https://agentskills.io/specification#progressive-disclosure)
model loads metadata at startup and the body on activation.

The specification is authoritative for its format and recommended loading
model, not proof of any client's selection behavior or enforcement. Applicability
is partial for clients implementing the specification. Independent reproduction
and functional client status are unknown; no comparative results or claim
relations are established.

### Skill allowed-tools support is experimental

The Agent Skills specification's [allowed-tools field](https://agentskills.io/specification#allowed-tools-field)
is optional and experimental; support may vary among implementations.

The specification is authoritative for the field, not proof that a client
enforces permissions. Client applicability, functional status and independent
reproduction are unknown; no comparative result or claim relation is established.
