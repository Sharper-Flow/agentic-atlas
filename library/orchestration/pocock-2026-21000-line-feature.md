+++
id = "pocock-2026-21000-line-feature"
title = "Watch me ship a 21,000-line feature with mattpocock/skills"
source = "Pocock, M. Watch me ship a 21,000-line feature with mattpocock/skills. AI Hero, 2026-11-18. https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n"
kind = "practitioner case study"
date = "2026-11-18"
topics = ["orchestration", "verification", "intent"]
related = []
+++

# Watch me ship a 21,000-line feature

## Scope and currency

Matt Pocock reports one feature in his Course Video Manager on AI Hero, his commercial training site. The [video](https://www.youtube.com/watch?v=jVBlkOF8sHk) and article describe the same run, not independent results. Last checked 2026-12-15 against the article, quoted below, and automatic video captions. In the video at 04:19–04:29, he names Claude Code, Opus 5.5 and medium effort; full time and monetary cost are not specified. Recheck after model, harness or skill changes. Independent reproduction is unknown.

Topics: [Orchestration](../../TOPICS.md#orchestration), [Verification](../../TOPICS.md#verification), [Intent](../../TOPICS.md#intent).

## Evidence

### Grilling and prototypes narrowed the thumbnail feature before delegation

In the article's grilling, glossary and prototypes sections, Pocock describes explaining the reason for the change, using a roughly 560-line project glossary as a data model, discussing candidate names and choosing one of three prototype variants. In [“Prototypes”](https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n), he says human involvement “reduces the decision space for the agent.” This is a self-reported account of one mature repository, not a comparison against unstructured prompting. The approach depends on human judgment and existing domain knowledge.

### A specification and nine sub-issues led to a large integration result

In the spec and AFK sections, Pocock reports a specification with about 47 user stories and nine sub-issues, followed by unattended implementation and a roughly 21,000-line pull request. Automated standards review found one hard violation and some scope creep. The article says code was merged and demonstrates the feature working, with further QA planned; it does not give acceptance criteria, total elapsed or human time, total cost, or all attempts. The case cannot establish productivity or quality relative to a baseline.

### Review comments became candidates for ratcheted checks

In the human-review and retro sections, Pocock reports splitting the change into stacked pull requests, making 12 review comments and running a retrospective over more than 30 session transcripts. In [“Human review”](https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n), he says, “I'm reviewing the system” that produced the code. He reports that fixes included ratcheted lint checks, documentation changes and skill issues. The claimed common cause is his interpretation, not an independently tested diagnosis; a comment or lint rule does not establish that future errors are prevented.

### The long-context warning is a practitioner judgment

In the smart-zone section, Pocock reports reopening a prototype agent at about 260,000 tokens and says he would prefer a fresh subagent. He believes long contexts worsen work and increase cost. The article reports no controlled fresh-versus-long-context comparison or dollar cost, so the experience cannot identify a performance threshold.
