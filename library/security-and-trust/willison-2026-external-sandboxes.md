+++
id = "willison-2026-external-sandboxes"
title = "External sandboxes for coding agents"
source = "Willison, S. External sandboxes for coding agents. Simon Willison's Weblog, 2026-11-17. https://simonwillison.net/2026/nov/17/external-sandboxes-for-coding-agents/"
kind = "practitioner report"
date = "2026-11-17"
topics = ["security-and-trust"]
related = []
+++

# External sandboxes for coding agents

## Scope and currency

Willison's [link post](https://simonwillison.net/2026/nov/17/external-sandboxes-for-coding-agents/) describes work with Prime Radiant, which released the prototypes. Its linked [technical article](https://blog.primeradiant.com/external-sandboxes-for-coding-agents/) is dated November 16. Last checked 2026-12-15. Willison is a project participant; Prime Radiant has an interest in the prototypes. Recheck after agent, sandbox, or proxy revisions. Topic: [Security and trust](../../TOPICS.md#security-and-trust).

## Evidence

### Three prototype servers put command execution outside the agent process

In the link post and technical article, Willison describes three servers using v86, Apple Containers, and Quicksand with QEMU. They expose a common localhost API; the agent runs outside the sandbox. This is a design and implementation report, not an independently measured security result. The technical article describes conformance and simulated-model tests, but reports no security testing or audit sufficient for sensitive workloads. Independent reproduction is unknown. Applicability depends on the specific agent integration and version.

The technical article's “The three prototypes” section says Claude Code routes Bash through the sandbox but its native read and edit tools remain on the host. Its “Let us know what you think” section warns that writable mounts can still be damaged. The sandbox therefore does not contain every agent capability.

### A proxy can limit destinations and replace placeholder credentials

In “Controlling network access” and “Credential replacement for HTTP APIs” the technical article describes an optional HTTP/HTTPS proxy that allows selected hosts and methods and substitutes host-held credentials for placeholders. The author warns an allowed host can echo a credential, and recommends narrow methods and paths. This is an implementation description, not proof of leak resistance under attack; independent reproduction and adversarial test results are unknown. It applies to traffic routed through the described proxy, not to unrestricted host-side agent tools.
