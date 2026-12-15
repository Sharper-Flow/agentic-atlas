# Public repository landscape: Atlas intake

Search date: 2026-12-15. This is a constrained, popularity-biased discovery sample,
not a ranking or a census. Stars and forks below are discovery snapshots, not
evidence of adoption, retention, effectiveness or collection quality. Dates
refer to the last default-branch commit unless otherwise stated. Maintenance,
collection fit, popularity and evidential strength are separate judgments.
The search did not find a large, established exact Atlas equivalent in this
sample; that says nothing conclusive about the whole web.

Use [Awesome Loop Engineering](#bounded-index-sample) to find original work,
deusyu/harness-engineering to compare reading routes, and
[run artifacts](#harnesses-traces-and-measurement) to study what a harness
actually recorded. None warrants a bulk import.

## Priorities: peer knowledge collections

Atlas can use these collections to locate original sources and compare navigation,
then assess provenance, rights and individual claims before curation. Counts are
stars/forks as observed in this search.

| Source and snapshot | Disposition and next action |
| --- | --- |
| [Awesome Loop Engineering](https://github.com/ChaoYue0307/awesome-loop-engineering), 64/9; [v0.11.0](https://github.com/ChaoYue0307/awesome-loop-engineering/releases/tag/v0.11.0) 2026-10-24, default commit Dec 13 | Deferred as a source record; used as a discovery index. Its pinned [resource table](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/data/resources.csv) has 1,022 data rows, all with `source_line`, and 1,022 distinct canonical URLs. The table assigns A/B/C to 863/140/19 rows; these are the author's judgments, not Atlas evidence grades. Deduplicate original URLs and DOIs; do not import the table. |
| [PurCL/ASE](https://github.com/PurCL/ASE/tree/4c7dfc7b04c6e5c37dee91e148aa3f64d132dbdb), 645/44, Jul 17 | Deferred: authors report 1,663 proceedings papers. Cross-check searches against [venues](https://github.com/PurCL/ASE/blob/4c7dfc7b04c6e5c37dee91e148aa3f64d132dbdb/data/venues.json) and [labels](https://github.com/PurCL/ASE/blob/4c7dfc7b04c6e5c37dee91e148aa3f64d132dbdb/data/labeldata/labeldata.json). No root license was found; use links only. |
| [deusyu/harness-engineering](https://github.com/deusyu/harness-engineering/tree/a17cbfc0d3455bec00a9cb42c9b3bd0a29086564), 6,358/552, Dec 13 | Deferred: closest structural peer in this sample, with concepts, thinking, practice, references and feedback. Compare navigation. An English README is available; substantive assessment of the Chinese body remains open. |
| [Dive into Claude Code](https://github.com/VILA-Lab/Dive-into-Claude-Code/tree/3f309448822848004352489f404cfe02160b3bd4), 2,284/341, Dec 7 | Deferred: [architecture analysis](https://github.com/VILA-Lab/Dive-into-Claude-Code/blob/3f309448822848004352489f404cfe02160b3bd4/docs/architecture.md) covers version 2.1.88 and links an [arXiv paper](https://arxiv.org/abs/2604.14228). Check provenance and rights before assessing mechanisms; no code copied. |
| [lopopolo/harness-engineering](https://github.com/lopopolo/harness-engineering/tree/226c8d35fb6ea3ed55467753dba6dea2b5fd5778), 2,785/280, Jul 18 | Deferred historical design archive: source register, proof documents and review playbook merit comparison. Two July 18 commits; quiet for roughly five months, so not a current-maintenance exemplar. |
| [ai-boost/awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering/tree/d502c4e5cd7768938de4e7d51089210c2a360893), 5,372/1,014, Dec 14 | Deferred: harvest original-source leads and examine the verification-gates template, not the list as proof. |
| [walkinglabs/learn-harness-engineering](https://github.com/walkinglabs/learn-harness-engineering/tree/fe2c4ebd2010aa877b504e141437729296c934e8), 27,190/3,141, Nov 24 | Deferred: teaching material, not evidence that its practices work. |
| [Picrew/awesome-agent-harness](https://github.com/Picrew/awesome-agent-harness), 2,032/293, last push Nov 4 | Deferred: implementation-first discovery lead. |

Other peer dispositions: defer [VoltAgent/awesome-ai-agent-papers](https://github.com/VoltAgent/awesome-ai-agent-papers) (1,946/221, Dec 13; overlaps PurCL), [tmgthb/Autonomous-Agents](https://github.com/tmgthb/Autonomous-Agents) (1,397/103, Jun 24 despite a daily badge), [EmpathYang/Proactive-AI-for-Superintelligent-Agents](https://github.com/EmpathYang/Proactive-AI-for-Superintelligent-Agents) (34/1, Oct 30; adjacent papers), [wquguru/harness-books](https://github.com/wquguru/harness-books) (3,296/396, Apr 19), and [DeepSoftwareAnalytics/Awesome-Issue-Resolution](https://github.com/DeepSoftwareAnalytics/Awesome-Issue-Resolution) (89/4, Nov 24; narrower topic). Reject [walkinglabs/awesome-harness-engineering](https://github.com/walkinglabs/awesome-harness-engineering) as overlapping and [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) as a plugin catalog, despite its 60,052 stars.

### Bounded index sample

Atlas parsed the pinned Awesome Loop Engineering CSV with Python
`csv.DictReader`, retaining `source_status=ok` and `evidence_class` in
`research-preprint`, `research-paper`, `practitioner-analysis`, or
`source-implementation`. Case-insensitive title patterns
`compaction|context compression|context selection|retrieval quality`,
`\bverification|independent check|test generation|verifier`, and
`checkpoint|resume|trajectory|recovery` matched 9, 23, and 10 rows respectively.
Titles matching exploit, attack, pentest, red team or malware were excluded;
the first 10 per group by tier then title were inspected. Counts are filter
matches, not screened literature.

| Original source | Disposition |
| --- | --- |
| [Governance Decay](https://arxiv.org/abs/2606.22528) | Duplicate: DOI/arXiv check found the [existing Atlas record](../library/chen-2026-governance-decay.md). |
| [Addressable Recall Compaction](https://arxiv.org/abs/2607.25066), catalog [line 1355](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1355) | Deferred: abstract checked; inspect methods, full text, artifact scope and applicability before curation. |
| [MemTxn](https://arxiv.org/abs/2607.27834), catalog [line 1363](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1363) | Deferred: abstract checked; inspect methods, full text, artifact scope and applicability before curation. |
| [Agentic Code Review in the Terminal](https://arxiv.org/abs/2607.16740), catalog [line 1096](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1096) | Curated in [Atlas](../library/code-review/charoenwet-2026-terminal-agent-review.md): in a 362-task benchmark, two terminal reviewers matched historical human comments more often than five static reviewers; two other terminal reviewers did not uniformly outperform. Phase token costs differ, but the study does not establish human acceptance or total cost per accepted result. Methods and artifacts are listed in the record. |

Before this batch, Atlas found no existing record for the latter three arXiv
identifiers in git-tracked library, inbox, syntheses or questions. Index
classifications and titles are discovery aids, not independently established
findings.

## Adjacent workflow repositories and experience

These repositories are active discovery leads, not proof of adoption. Trace
actual implementation and tool permissions before treating prompts as enforced
controls. Stars/forks and default-branch dates are snapshots.

| Source | Disposition and evidence to seek |
| --- | --- |
| [Superpowers](https://github.com/obra/superpowers), 337,974/30,184, Dec 12 | Deferred: [pinned subagent skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md) asks for independent acceptance by prompt; that alone is not an enforcement boundary. |
| [Spec Kit](https://github.com/github/spec-kit), 155,583/13,961, Dec 14 | Deferred: distinguish templates from the actual [`workflows/speckit/workflow.yml`](https://github.com/github/spec-kit/blob/main/workflows/speckit/workflow.yml) runner before judging gates. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec), 77,099/5,283, Dec 14 | Curated: [historical archive-overwrite report](https://github.com/Fission-AI/OpenSpec/commit/fef961f6e3e21fadc20074b2042d47d578936821) and [Atlas record](../library/openspec-2025-archive-overwrite.md). A maintainer [closed a separate report of scenario loss as fixed](https://github.com/Fission-AI/OpenSpec/issues/1246#issuecomment-5049852581); Atlas did not verify the latest release. |
| [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD), 56,709/6,269, Dec 13 | Deferred: inspect multi-reviewer prompt triage and actual execution. |
| [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model), 27,195/2,029, Dec 14 | Deferred: [design critic protocol](https://github.com/google/elephant-goldfish-model/blob/2718d152bacfe5ca7ae0f271b5585017f7709d09/agents/design_critic.md); trace host tool grants before calling it read-only. |
| [GSD Core](https://github.com/open-gsd/gsd-core), 12,255/891, Dec 13 on `next` | Deferred: examine the workstream-local state machine and actual gates. |
| [Spec Kitty](https://github.com/spec-kitty/spec-kitty), 1,778/205, Dec 15, 4.x prerelease | Deferred: trace artifacts and acceptance CLI to actual gates. |

Reject [archived GSD predecessor](https://github.com/gsd-build/get-shit-done)
as a current example despite 64,039 stars; reject archived
[Spec Kit translation](https://github.com/Linfee/spec-kit-cn),
[Superpowers predecessor](https://github.com/obra/superpowers-skills), and
name collisions [Superpowers Core](https://github.com/superpowers/superpowers-core)
and [Superpowers Game](https://github.com/superpowers/superpowers-game), both
archived and unrelated to the agent workflow.

| Public experience | Disposition and limit |
| --- | --- |
| [Asana's spec-driven development account](https://asana.com/inside-asana/spec-driven-development) | Curated in [Atlas](../library/li-batra-2026-asana-spec-driven.md): internal experience and uncontrolled numbers; some engineers had tried Spec Kit and OpenSpec without making either routine. Qualifies general adoption claims. |
| [Alludium's retiring spec pipelines](https://donalocallaghan.com/work/spec-driven/) | Curated in [Atlas](../library/ocallaghan-2026-retiring-spec-pipelines.md): the team customized Spec Kit, then retired its replacement while retaining layer skills, an agreed outcome and proportionate proof. Provides a counterexample to assuming the pipeline must be retained. |
| [Tan Le's Spec Kit account](https://tanle.ca/blog/spec-driven-development-spec-kit/) | Deferred positive contrast: one author reports two shipped features and a design problem caught by analysis; 2,600 document lines and production also falsified assumptions. |
| [OpenSpec and Superpowers after three weeks](https://austinxyz.github.io/blogs/blog/openspec-superpowers-three-weeks-later) | Deferred: one combined-workflow case lost a planned UI in handoff. |
| [Superpowers skills account](https://leftofthe.dev/2026/02/19/claude-code-skills-superpowers.html) | Deferred: assess practical use with its token ceiling. |
| [OpenSpec discussion 1159](https://github.com/Fission-AI/OpenSpec/discussions/1159) | Deferred: one test and its limits. |
| [Hacker News discussion](https://news.ycombinator.com/item?id=48739459) | Deferred: pseudonymous comments only. |
| [Compound engineering guide](https://every.to/guides/compound-engineering) and [plugin](https://github.com/EveryInc/compound-engineering-plugin), 26,457/2,042 | Deferred: maintainer practice and implementation lead, not independent adoption evidence. |

These selected anecdotes cannot estimate retention or a majority pattern.

## Harnesses, traces and measurement

Prioritize inspectable artifacts and bounded comparisons, not benchmark rank as
a proxy for accepted human outcomes. Stars/forks and dates are search snapshots.

| Source | Disposition and limits |
| --- | --- |
| [mini-swe-agent output files](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/docs/usage/output_files.md), 10,569/1,431, Sep 3; [SWE-bench experiments](https://github.com/SWE-bench/experiments), 289/349, Sep 3 | Deferred, high priority: select one transcribed run and compare its [manifest](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/metadata.yaml), predictions and [submitter trajectories](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/tree/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/trajs). Do not infer all 500 have traces or equate test regrading with independent reproduction. |
| [TokenEconomizer](https://github.com/microsoft/TokenEconomizer/tree/7993da53b42288263e2837c96707a2fc30f90066), 9,209/668, Dec 1 | Deferred first-party lead: [experiments](https://github.com/microsoft/TokenEconomizer/blob/7993da53b42288263e2837c96707a2fc30f90066/experiments/README.md) describe task matching, baselines, ablations and token overhead. Authors report 277 matched coding tasks across five combinations, 18.4–30.9% lower mean cost, and higher Pass@1 in four of five combinations. Preregistration and independent reproduction were not established. |
| [Aider leaderboards](https://aider.chat/docs/leaderboards/), repository 50,474/5,182, May 22 | Deferred: dated cost and context counters compare models in the same harness; latest runs are October 2025 and do not measure human-accepted results. |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent), 20,982/2,294, Jul 16; [OpenHands](https://github.com/OpenHands/OpenHands), 95,567/12,841, Dec 15; [OpenHands benchmarks](https://github.com/OpenHands/benchmarks), 139/98, Nov 24 | Deferred: SWE-agent has packaged demos. This pass found no comparable trace set for these sources; that does not establish that none exists. |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench), 6,332/1,084, Sep 2; [SWE-smith](https://github.com/SWE-bench/SWE-smith), 851/143, Mar 21 | Deferred: benchmark lookup and generated-task lead respectively. |
| [DeepSWE vendor pilot](https://deepswe.datacurve.ai/blog/deepswe-v1-1) | Deferred for separate review: the authors compared mini-swe-agent and native harnesses on ten tasks. The small, benchmark-specific pilot does not establish a general ranking. |
| [Vals harness benchmark](https://www.vals.ai/benchmarks/harness-benchmark) | Curated in [Atlas](../library/vals-2026-harness-benchmark.md): near scores do not establish equivalence; costs and benchmark selection differ. Qualifies harness-comparison claims. |
| [Strands harness-choice report](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/) | Deferred: reports self-evaluation, 82,400 matched trials of roughly 94,000, estimated costs, accuracy excluding errors and mixed noncoding tasks; no human acceptance outcome. |

## Knowledge disposition and gaps

The five curated records add bounded evidence about intent, review and cost, and
workflow state. The OpenSpec report concerns a historical failure and recovery;
the two experience reports are uncontrolled cases; the review and harness
benchmarks do not measure human acceptance. The results extend the
[spec-driven coding comparison](../library/sacouto-2026-spec-driven-coding.md)
to production accounts without repeating that experiment. The batch does not
change the existing [verification](../questions/questions.md#how-are-results-independently-checked-and-escalated)
or accepted-result cost questions: comparable longitudinal data, review effort,
and acceptance criteria remain missing. No new term or synthesis is needed.
Deduplication beyond the sampled sources, Chinese-language source review, rights
and independent reproduction remain open.

## Search record

GitHub MCP searches ran on 2026-12-15, first page, stars descending, with at most
10 results per query for each group below. Exact finalist lookups used
`repo:<owner>/<repo>`. Direct retrieval checked selected evidence, not every
hit. Search favors popular English-indexed repositories and recently visible
projects; exclusions remove general catalogs, translations and archived
variants without distinct evidence, generic agent platforms, promotion-only posts,
offensive material and out-of-scope datasets.

<details>
<summary>Peer queries</summary>

```text
"context engineering" agentic coding agents notes in:readme stars:>30
"agentic software engineering" literature survey curated in:readme
"harness engineering" OR "context engineering" agent harness notes in:readme stars:>20
"harness engineering" in:name,description
awesome curated agentic coding agents research wiki in:name,description stars:>100
topic:ai-agent-research in:name,description stars:>10
```
</details>

<details>
<summary>Workflow queries</summary>

```text
spec driven development agentic spec kit
spec-kit in:name
openspec in:name
superpowers in:name
bmad in:name
agentic development methodology workflow in:description stars:>300
multi agent orchestration code review acceptance criteria in:description stars:>500
multi agent orchestration workflow claude code swarm team in:description stars:>800
topic:spec-driven-development stars:>300
```
</details>

<details>
<summary>Harness queries</summary>

```text
topic:coding-agent stars:>300 archived:false
topic:ai-coding-assistant stars:>200 archived:false
swe-bench agent evaluation benchmark stars:>100 archived:false
coding agent trajectory trace dataset evaluation stars:>50 archived:false
agent context retrieval repository map coding stars:>50 archived:false
agent checkpoint resume session state harness stars:>50 archived:false
coding agent cost tokens per task evaluation experiment stars:>50 archived:false
agent benchmark evaluation stars:>50 archived:false
agent harness stars:>50 archived:false
OpenHands in:name
SWE-bench in:name stars:>100
aider in:name user:Aider-AI
```
</details>

The supplemental sweep used GitHub MCP, first page, stars descending,
up to 30 results per query. It returned 267 unique repositories across those
pages, not 267 fully screened repositories.

<details>
<summary>Supplemental queries and throttled queries</summary>

```text
topic:ai-agents stars:>2000 pushed:>2026-06-15
topic:claude-code stars:>2000 pushed:>2026-06-15
topic:agent-skills stars:>1000 pushed:>2026-06-15
topic:context-engineering stars:>1000
topic:prompt-engineering stars:>2000 pushed:>2026-06-15
topic:agentic stars:>2000 pushed:>2026-06-15
topic:ai-engineering stars:>1000 pushed:>2026-06-15
topic:spec-driven-development stars:>1000 pushed:>2026-06-15
awesome agentic in:name pushed:>2026-06-15
awesome ai-agents in:name pushed:>2026-06-15
topic:agent-evaluation stars:>500 pushed:>2026-06-15
topic:mcp stars:>3000 pushed:>2026-06-15
coding agent in:name,description,topics stars:>4000 pushed:>2026-06-15
```

The following were throttled and excluded from the 267 count:

```text
awesome claude-code in:name pushed:>2026-06-15
awesome context-engineering in:name
awesome agent-skills in:name
ai agents research in:name,description stars:>500 pushed:>2026-06-15
coding agents guide in:name,description stars:>1000 pushed:>2026-06-15
agent harness in:name,description,readme stars:>1500 pushed:>2026-06-15
topic:swe-bench stars:>500
```
</details>

Firecrawl CLI 1.26.3 used the pinned `https://api.firecrawl.dev` backend,
web-only, `--limit 8 --no-highlights`; each query returned eight hits and cost
two credits.

```text
public GitHub evidence libraries or annotated research collections about AI coding agents and harness engineering that trace claims to original papers and implementation
public comparison of coding agent harnesses with reproducible traces benchmark results and human acceptance developer time empirical limits
```

Exa web returned up to eight hits per query; the first two were repeated because
of truncation. Exact queries:

```text
engineering writeup from a team that actually adopted GitHub Spec Kit spec-driven development on production code, including friction, what broke, and whether the team kept using it
OpenSpec spec-driven development GitHub repository user discussion: does it work in practice, complaints about context drift, overhead, abandoned adoption
engineers reporting actual daily use of Superpowers Claude Code skills or comparable agent workflow skill packs: what changed in daily work, friction, things abandoned
Hacker News practitioners discussing spec-driven development and agentic coding workflow methods with concrete details: skepticism, failure modes, whether teams actually follow them
```
