+++
id = "slack-ball-2026-orbs-and-jellyware"
title = "Orbs and Jellyware"
source = "Slack, Q., and Ball, T. Orbs and Jellyware. Raising an Agent, season 2 episode 2, Amp, 2026-08-11. https://ampcode.com/podcast/season-02/episode-02"
kind = "vendor podcast"
date = "2026-08-11"
topics = ["verification", "orchestration"]
related = []
+++

# Orbs and Jellyware

## Scope and currency

- Last checked: 2026-12-15, against the publisher's transcript.
- Quinn Slack and Thorsten Ball discuss their work at Amp, the vendor of the
  agent and isolated environments described.
- Scope: Amp's own application and workflows; model and environment versions
  are not specified. New models or harness revisions may change the practices.
- Topics: [Verification](../../TOPICS.md#verification),
  [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Amp reports using warning logs before enforcing attachment authentication

In the [publisher transcript](https://ampcode.com/podcast/season-02/episode-02),
Slack describes moving attachments from unguessable URLs to authentication:
an agent added warnings for would-be rejections and examined production logs
over six hours, then Slack incrementally directed enforcement. The thread
was shared so colleagues could intervene, and the agent could roll back.
This is a self-report of one migration, not proof of safety or reduced labor.
Independent reproduction, missed failures and incident rates are unknown.
The approach applies to migrations where informative warnings can precede
enforcement; production access and rollback still carry risks.

### Amp describes demos and configuration matrices as verification artifacts

In the [publisher transcript](https://ampcode.com/podcast/season-02/episode-02),
Slack describes asking agents to record demos and exercise combinations of
CLI versions, platforms and account types in isolated environments. Ball
describes long end-to-end tests. These are practitioner descriptions from a
vendor, not measurements of coverage or proof of correctness. The tested
matrix, costs and independent reproduction are unknown. Applicability depends
on representative environments and the quality of the resulting checks.
