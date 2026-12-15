+++
id = "microsoft-2026-freehand-release"
title = "Freehand v0.1.5 preview release"
source = "https://github.com/microsoft/FreeHand/releases/tag/v0.1.5"
kind = "software release"
date = "2026-12-10"
topics = ["the-landscape"]
related = ["zeng-2026-freehand-paper"]
+++

# Freehand v0.1.5 preview release

## Scope and currency

Microsoft's [preview release](https://github.com/microsoft/FreeHand/releases/tag/v0.1.5) points to [commit 50ffa8842478ff61982d1b2b543fe8486412566c](https://github.com/microsoft/FreeHand/commit/50ffa8842478ff61982d1b2b543fe8486412566c). Checked 2026-12-15. A later release or code change may invalidate these observations. The [paper](zeng-2026-freehand-paper.md) evaluates a harness design; the release note does not establish identical experimental code or independently reproduce benchmark results. Topic: [the landscape](../../TOPICS.md#the-landscape).

## Evidence

### The preview adds an overflow fallback and reports security repairs

The release notes describe a last-resort summary when context no longer fits even with automatic summaries off. They also report stripping terminal control sequences and making the Freehand home directory private to the account. These are maintainer descriptions, not an independent runtime or security assessment.

The release reports limited acceptance: scripted local model service checks, not real-provider sign-in; clean-machine installation and removal were not fully checked for Intel Mac and Linux. Desktop installers are unsigned previews. Artifact availability does not establish functionality in another environment or reproduce the paper's results.

### Release defaults and host boundaries differ from a bare paper description

Static inspection of the pinned [runtime](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/agent.py#L273-L318) shows one bash tool. The [timeout path](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/agent.py#L1492-L1513) defaults to 120 seconds and rejects converted values outside 1–86400 seconds; a hook can veto execution. The runtime [formats the meter](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/agent.py#L1592-L1598) and [appends it when enabled](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/agent.py#L1848-L1849).

Automatic compaction defaults off in [compaction configuration](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/compaction.py#L13), but the runtime can attempt compaction at a window edge ([threshold handling](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/agent.py#L1394-L1402), [overflow handling](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/runtime/agent.py#L1694-L1728)). [Interactive setup](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/session.py#L581-L592) adds prompt and project-trust handling, while the [Harbor integration](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/src/freehand/integrations/harbor.py#L76-L95) sets different runtime options and flat prices with overrides. This does not establish the paper's actual pricing or evaluated code.

**Qualifies** the paper's [model-managed context description](zeng-2026-freehand-paper.md#freehand-gives-the-model-a-shell-editable-transcript-and-meter): this preview has a last-resort compaction path; the release and experimental configurations need not coincide.

The [security documentation](https://github.com/microsoft/FreeHand/blob/50ffa8842478ff61982d1b2b543fe8486412566c/docs/security.md#L1-L21) says the release supplies no sandbox or approval boundary. That is distinct from the paper's design claim that a host retains permissions and sandboxing. Static reading establishes neither effective containment nor observed task behavior; no third-party code was run.
