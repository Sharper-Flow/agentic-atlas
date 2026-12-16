+++
id = "pocock-2026-skills-v1-3"
title = "v1.3: /implement-spec, /pr, /retro, and GLOSSARY.md"
source = "Pocock, M. v1.3: /implement-spec, /pr, /retro, and GLOSSARY.md. AI Hero, 2026-10-05. https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md"
kind = "practitioner guidance"
date = "2026-10-05"
topics = ["verification", "orchestration"]
related = []
+++

# v1.3: /implement-spec, /pr, /retro, and GLOSSARY.md

## Scope and currency

Matt Pocock describes his skills on AI Hero, his commercial training site. Last checked 2026-12-15 against the article, quoted below. The article describes v1.3.1 and names Opus 5.5 for a `/pr` loading observation. New skill or harness revisions may stale the advice. Source quality is limited by self-report and commercial interest; independent reproduction is unknown.

Topics: [Verification](../../TOPICS.md#verification), [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Pocock recommends a deterministic dispatcher over an agent loop

In [New: `/implement-spec`](https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md), Pocock recommends a scripted ticket loop for most users, saying “The agent loop is worse than a deterministic loop.” His agent loop starts frontier tickets in worktrees, merges onto an integration branch, then reviews the combined branch. This is practitioner judgment without a controlled cost or reliability comparison; worktree collisions still appear at merge time.

### Pull-request review should reflect reversibility and blast radius

In [New: `/pr`](https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md), Pocock proposes a visual summary, before-and-after evidence and a merge-danger assessment covering reversibility and blast radius. He recommends giving the agent the spec as well as the diff. This is a review aid, not evidence that an agent assesses risk correctly or that reviewers catch more faults.

### A human chooses retrospective changes while mechanical rules become checks

In [New: `/retro`](https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md), Pocock recommends deterministic checks for mechanical violations and written standards for judgment: “A check can fail. A sentence in a Markdown file cannot.” The skill proposes environment changes but waits for a human to choose; he warns automatic retros can amplify false positives and steer a repository somewhere unwanted. The warning is opinion, not an evaluated false-positive rate. Applicability depends on the quality and maintenance of each check.
