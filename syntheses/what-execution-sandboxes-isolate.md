# What do execution sandboxes isolate?

## Best-supported answer

Coverage depends on the execution path and the permissions outside it. A
sandbox around command execution does not by itself contain the agent harness,
host-side tools or writable resources exposed to the sandbox. The linked
accounts describe designs and stated guarantees, not independent security
audits; escape rates and utility costs remain unknown.

## Scope and currency

- Atlas notes checked: 2026-12-17; their original-source check dates are
  recorded in the notes. This synthesis does not recheck originals.
- Outcomes: containment against a defined threat and useful task completion.
  The sources do not establish both through independent adversarial tests.
- Scope: Claude Code web and local Bash deployments, external sandbox
  prototypes and Pi Codemode; versions and configurations matter.
- Revisit after sandbox, proxy, harness or permission changes, or independent
  adversarial and utility evaluations.
- Topics: [Security and trust](../TOPICS.md#security-and-trust),
  [Orchestration](../TOPICS.md#orchestration).

## Sources and dependencies

Anthropic's [2025 report](../library/security-and-trust/anthropic-2025-claude-code-sandboxing.md#sandboxing-reduced-permission-prompts-by-84-in-internal-use)
and its [local Bash documentation](../library/security-and-trust/claude-code-sandboxing-docs.md#bash-sandboxing-is-documented-as-not-a-security-boundary)
come from the same vendor but cover different deployments.
[Willison's prototype report](../library/security-and-trust/willison-2026-external-sandboxes.md#three-prototype-servers-put-command-execution-outside-the-agent-process)
comes from a project participant; Prime Radiant, which released the
prototypes, also has an interest. [Ronacher's explanation](../library/security-and-trust/ronacher-2026-codemode.md#sandboxing-tool-execution-does-not-sandbox-the-harness)
comes from someone who helps build Pi Codemode. None is an independent security audit.

## Agreement and conflict

Anthropic reported 84% fewer permission prompts in internal use, without a
method or measured security outcome. Fewer prompts are not proof of containment.
For Claude Code on the web, Anthropic describes a
[credential-checking proxy outside the sandbox](../library/security-and-trust/anthropic-2025-claude-code-sandboxing.md#credentials-stay-outside-the-sandbox-behind-a-checking-proxy).
Its live local Bash documentation instead says that sandbox is not a security
boundary and notes host-side programs including hooks and local MCP servers.
These statements have different deployment scopes; the later documentation
qualifies a broad reading of the earlier claim.

Willison describes external command execution; in the Claude Code integration,
Bash runs in the sandbox while native read and edit tools remain on the host,
and writable mounts remain exposed. The optional
[network proxy](../library/security-and-trust/willison-2026-external-sandboxes.md#a-proxy-can-limit-destinations-and-replace-placeholder-credentials)
limits routed traffic, but allowed destinations and host-side tools still
matter. Ronacher likewise distinguishes the tool execution environment from
the harness, and describes
[Codemode's separate restricted harness-side runtime](../library/security-and-trust/ronacher-2026-codemode.md#pi-composes-harness-tools-in-a-separate-restricted-runtime).
These descriptions agree that a command sandbox is not the whole system; they
do not compare security effectiveness.

## Interpretation and limits

Trace each execution path, host capability, mount and network route before
claiming coverage. A proxy's existence does not establish leak resistance, and
an architectural boundary does not establish its escape rate. The sources do
not quantify task utility lost to restrictions or the cost of safe completion.

## Open questions

The [structural-boundary question](../questions/questions.md#when-does-a-structural-boundary-against-untrusted-content-hold-and-at-what-utility-cost)
calls for adaptive evaluation within an explicit threat model, task success and
cost per accepted change. Independent tests across host tools, mounts and
network paths could change the assessment of a particular deployment.

## Revisions

- 2026-12-17: created from the Security and trust sandbox notes.
