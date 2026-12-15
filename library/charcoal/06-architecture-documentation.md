+++
id = "charcoal-architecture-documentation"
title = "Architecture documentation: explain where to change and what must remain true"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md"
kind = "research synthesis"
date = ""
topics = ["context", "information-organization", "verification"]
related = ["charcoal-repository-structure", "charcoal-plans-versus-durable-docs"]
+++

# Architecture documentation: explain where to change and what must remain true

## Scope and currency

Publication date unknown; pinned source checked 2026-12-14. The claims concern architecture reference and coding-agent context in the cited settings; updated studies, models, clients or documentation practices can make them stale. Topics: [context](../../TOPICS.md#context), [information organization](../../TOPICS.md#information-organization), [verification](../../TOPICS.md#verification).

The [source register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md) records Charcoal's verification tiers. Atlas has not independently checked the cited papers, artifacts, or reproduction.

## Evidence

### Connect architecture invariants to owners and checks

[What to write first](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#what-to-write-first) and [keep surfaces distinct](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#keep-surfaces-distinct) express Charcoal's unmeasured judgment: explain ownership, interfaces, invariants, representative flows and consequential rationale, then link each must-hold rule to an enforcing check and owner or to a review owner. Executable contracts do not consume prompt tokens, but the agent still needs to discover and run the check. An illustrative billing example is not evidence of a real system. The recommendation is partly grounded in practitioner guidance, not an experiment isolating the proposed document. Under [remove bloat and stop](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#remove-bloat-and-stop), Charcoal's stopping test is whether a fresh agent with a representative task can say where to edit, what must not change, who depends on it and what proves the change safe. Its editorial targets are root instructions under 200 lines, a system overview of about 800 words and up to 1,200 words per domain or cross-cutting topic; these are judgment, not measured limits.

This **extends** [the plan-to-durable-document distinction](14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics) by specifying what a durable architecture reference should explain.

### Some documented dependency rules were already broken

[Ghimire and Damian](https://arxiv.org/abs/2611.29916), as reported under [what the evidence says](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#what-the-evidence-says), examined 41,090 path claims and 184 dependency rules in 3,602 context files across 3,346 projects. About 5% of path claims could not be found; estimated real errors were 2.2%, which Charcoal calls similar to 3.5% for READMEs. Of rules, 33/184 (18%) were confirmed broken on the day written, usually by older code, and nearly all stayed broken. Of path claims becoming stale after code moved, 61% were fixed, mostly in the same commit. A comparison of 7,480 commits found 0.29% versus 0.16% rule breaks for agent-assisted versus other commits, based on 14 breaks and not statistically significant. This observational association does not establish agent causation. The paper characterizes context files as better maps than rulebooks. Charcoal checked the paper's abstract, introduction and record, not all methods; Atlas has not verified or replicated it.

### Context-file costs and speed are different outcomes

Charcoal reports [Gloaguen et al.](https://arxiv.org/html/2602.11988v3#S4.SS2) tested 438 existing-repository Python tasks, including 300 SWE-bench Lite tasks and 138 tasks from repositories with developer-written files, using four agent-model pairs. Generated context increased average inference cost 20–23% without a significant success gain; developer-written context had a 2.4% gain over no file that was not significant. Agents followed instructions but did not reach eventual patch files sooner. Charcoal's register says the relevant primary text was read. The reported evaluation concerns combined agent-model task success and inference cost, not an isolated architecture reference; acceptance details, attempts, retries, human effort and total cost are not stated in the chapter.

Charcoal separately reports [Lulla et al.](https://arxiv.org/html/2601.20404v2#S4.T1) found 28.6% faster median runtime and 16.6% fewer output tokens across 10 repositories and 124 pull requests with context files, but did not grade correctness. That result is reviewer-reported, not rechecked by Charcoal, and measures runtime and tokens rather than the same success outcome. [REALM](https://arxiv.org/abs/2607.27250), also reviewer-reported, found no correctness change across 288 runs, 17 tasks, three repositories and two agents. These findings do not cancel one another. All figures and limitations are from [Charcoal's evidence section](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#what-the-evidence-says); Atlas has not reproduced any result.

### Configuration smells do not prove a document caused failure

Charcoal reports [dos Santos et al.](https://arxiv.org/abs/2606.15828) found lint leakage in 62%, context bloat in 42%, and skill leakage in 35% of 100 popular repositories; smells co-occur. Charcoal checked those abstract figures. It also reports body figures it could not locate in the rendered text: conflicting instructions in 28%, init fossilization in 24% and blind references in 16%, with context bloat defined as at least 200 lines. These observational categories do not establish a causal effect on outcomes. In reviewer-reported surveys of file content, Chatlatanagulchai et al. found architecture in 68.1%, security in 14.8% and performance in 14.5% of 2,303 context files, and Mohsenimofidi et al. found no established structure across 466 projects, with mean lengths of roughly 106–310 lines by file type. See [what the evidence says](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#what-the-evidence-says); [Chatlatanagulchai et al.](https://arxiv.org/abs/2511.12884); [Mohsenimofidi et al.](https://arxiv.org/abs/2510.21413).

### Map recommendations and the overview null result conflict in application

Under [what the evidence says](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/06-architecture-documentation.md#what-the-evidence-says), Charcoal notes that C4, arc42 and matklad favor useful architecture maps, while Gloaguen et al. measured no benefit from always-loaded repository overviews in existing Python repositories. No cited experiment isolates an on-demand architecture reference. Charcoal cites Cervantes et al.'s finding that an architecture document improved design conformance only as a secondary report through Ghimire and Damian. The conflict therefore concerns how to apply the guidance, not opposing results for the same outcome; Atlas has not checked any of these sources. This **qualifies** [repository placement guidance](05-repository-structure.md#put-mandatory-constraints-in-mechanisms-and-a-map-at-the-root): map utility and the costs of loaded context cannot be assumed universal.
