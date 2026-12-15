# Public repository landscape: Atlas intake

Search date: 2026-12-15. This is a constrained, popularity-biased discovery sample,
not a ranking or a census. Stars and forks below are discovery snapshots, not
evidence of adoption, retention, effectiveness or collection quality. Dates
refer to the last default-branch commit unless otherwise stated. Maintenance,
collection fit, popularity and evidential strength are separate judgments.
The search did not find a large, established exact Atlas equivalent in this
sample; that says nothing conclusive about the whole web.

## What to take from the sample

- **Building a collection:** borrow the [peers' checks](#priorities-peer-knowledge-collections),
  not their ratings. Count papers separately from software, trace each entry
  to its original, and test the link checker on known failures.
- **Choosing a workflow:** compare [what teams kept](../syntheses/what-to-keep-from-spec-workflows.md)
  with [what a tool can enforce](#adjacent-workflow-repositories-and-experience).
  A prompt, a configured tool list, and a refusal in code answer different questions.
- **Comparing agents:** [follow one task through the evidence](#harnesses-traces-and-measurement).
  Separate the initial attempt, retries, test verdict, and human acceptance.
  Include setup costs before projecting savings to short runs.

These are proposals, not adoption decisions. The rows cover named candidates,
not every search hit or every file. “Deferred” means no separate curated
record, not that the source has nothing to teach. The [search record](#search-record)
describes selection. The follow-up read selected original documents, data,
and code on 2026-12-15; Atlas did not run upstream software or reproduce the
reported experiments.

## Priorities: peer knowledge collections

Atlas can use these collections to locate original sources and compare navigation,
then assess provenance, rights and individual claims before curation. Counts are
stars/forks as observed in this search.

| Source and snapshot | Disposition and next action |
| --- | --- |
| [Awesome Loop Engineering](https://github.com/ChaoYue0307/awesome-loop-engineering), 64/9; [v0.11.0](https://github.com/ChaoYue0307/awesome-loop-engineering/releases/tag/v0.11.0) 2026-10-24, default commit Dec 13 | Deferred as a source record; used as a discovery index. Its pinned [resource table](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/data/resources.csv) has 1,022 data rows, all with `source_line`, and 1,022 distinct canonical URLs. The table assigns A/B/C to 863/140/19 rows; these are the author's judgments, not Atlas evidence grades. Deduplicate original URLs and DOIs; do not import the table. |
| [PurCL/ASE](https://github.com/PurCL/ASE/tree/4c7dfc7b04c6e5c37dee91e148aa3f64d132dbdb), 645/44, Jul 17 | Deferred: compare the reported 1,663 papers with 1,666 keys in the [labels](https://github.com/PurCL/ASE/blob/4c7dfc7b04c6e5c37dee91e148aa3f64d132dbdb/data/labeldata/labeldata.json). Grouping by `type` gives 29 software entries, three blogs, and nine without a type. Normalize case and check [venue coverage](https://github.com/PurCL/ASE/blob/4c7dfc7b04c6e5c37dee91e148aa3f64d132dbdb/data/venues.json) before counting studies. No root license found; link only. |
| [deusyu/harness-engineering](https://github.com/deusyu/harness-engineering/tree/a17cbfc0d3455bec00a9cb42c9b3bd0a29086564), 6,358/552, Dec 13 | Deferred: the Chinese [register](https://github.com/deusyu/harness-engineering/blob/a17cbfc0d3455bec00a9cb42c9b3bd0a29086564/references/articles.md) defines an article as a numbered heading and excludes tracked products. All 79 numbers occurred once. Publish the counting rule next to the count; pair failed checks with a [repair path](https://github.com/deusyu/harness-engineering/blob/a17cbfc0d3455bec00a9cb42c9b3bd0a29086564/concepts/02-mechanical-enforcement.md). Neither establishes article quality. |
| [Dive into Claude Code](https://github.com/VILA-Lab/Dive-into-Claude-Code/tree/3f309448822848004352489f404cfe02160b3bd4), 2,284/341, Dec 7 | Deferred: reuse the [architecture questions](https://github.com/VILA-Lab/Dive-into-Claude-Code/blob/3f309448822848004352489f404cfe02160b3bd4/docs/architecture.md) about reasoning, execution paths, default permissions, and limiting resources. The v2.1.88 account and [paper](https://arxiv.org/abs/2604.14228) are related, not independent confirmation. Atlas did not inspect the third-party code snapshot or establish its provenance. |
| [lopopolo/harness-engineering](https://github.com/lopopolo/harness-engineering/tree/226c8d35fb6ea3ed55467753dba6dea2b5fd5778), 2,785/280, Jul 18 | Deferred historical example: [source register](https://github.com/lopopolo/harness-engineering/blob/226c8d35fb6ea3ed55467753dba6dea2b5fd5778/sources/README.md) separates link, snapshot, retrieval date, review date, and rights. [Validation](https://github.com/lopopolo/harness-engineering/blob/226c8d35fb6ea3ed55467753dba6dea2b5fd5778/sources/scripts/validate_manifest.py) checks artifact paths. Borrow the distinctions, not private evidence or an assumption of ongoing maintenance. |
| [ai-boost/awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering/tree/d502c4e5cd7768938de4e7d51089210c2a360893), 5,372/1,014, Dec 14 | Deferred: the [verification template](https://github.com/ai-boost/awesome-harness-engineering/blob/d502c4e5cd7768938de4e7d51089210c2a360893/templates/VERIFICATION_GATES.md) suggests probing a nonexistent path alongside a real one. If both return the same success page, status alone cannot verify the link. A checklist is not proof the check ran. |
| [walkinglabs/learn-harness-engineering](https://github.com/walkinglabs/learn-harness-engineering/tree/fe2c4ebd2010aa877b504e141437729296c934e8), 27,190/3,141, Nov 24 | Deferred: compare [audit severity and repair hints](https://github.com/walkinglabs/learn-harness-engineering/blob/fe2c4ebd2010aa877b504e141437729296c934e8/tools/audit-harness.sh) with [case-specific expectations](https://github.com/walkinglabs/learn-harness-engineering/blob/fe2c4ebd2010aa877b504e141437729296c934e8/skills/harness-creator/evals/evals.json). Try distinguishing blocking failures from suggestions. Teaching examples do not demonstrate better outcomes. |
| [Picrew/awesome-agent-harness](https://github.com/Picrew/awesome-agent-harness), 2,032/293, last push Nov 4 | Deferred: [catalog checks](https://github.com/Picrew/awesome-agent-harness/blob/e7e8f8d268f7ac5311b778832327e4be2f555507/scripts/verify_catalog.py) compare duplicate links and language editions. Tie results to a revision: the [October 8 report](https://github.com/Picrew/awesome-agent-harness/blob/e7e8f8d268f7ac5311b778832327e4be2f555507/reports/verification/2026-10-08.md) predates November changes. A 403 leaves content unverified. |

One concrete check of the checker: Awesome Loop's [offline fixture](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/scripts/check_url_checker.py)
expects a retry after a transient server error but not after a permanent 404.
That tests error classification, not whether a cited page supports the claim.

### Which other indexes add coverage?

| Source and snapshot | What to use and where to stop |
| --- | --- |
| [VoltAgent/awesome-ai-agent-papers](https://github.com/VoltAgent/awesome-ai-agent-papers/blob/dabcd1079b571a376f4120405484a9ed91a6d395/README.md), 1,946/221, Dec 13 | Deferred: use the categories to find recent preprints, then match identifiers before reading summaries. The topical overlap with PurCL does not establish duplicate papers. |
| [tmgthb/Autonomous-Agents](https://github.com/tmgthb/Autonomous-Agents/blob/ab1074adabe136eb252563388f4f288ddbb0aee1/README.md), 1,397/103, Jun 24 | Deferred: use the dated [archive](https://github.com/tmgthb/Autonomous-Agents/tree/ab1074adabe136eb252563388f4f288ddbb0aee1/resources) to backfill older papers. Check the last dated entry, June 23, rather than relying on the daily update claim. |
| [EmpathYang's proactive AI survey](https://github.com/EmpathYang/Proactive-AI-for-Superintelligent-Agents/tree/92b51a667f251adc3dee79b88011fef159e4dd60), 34/1, Oct 30 | Deferred: try its six capacities as navigation labels, distinguishing anticipation from arbitration and action. A survey taxonomy does not establish when an agent should act. |
| [wquguru/harness-books](https://github.com/wquguru/harness-books/tree/fbf2b43e352443eea00eb9e4a32709a9f2c11a76), 3,296/396, Apr 19 | Deferred: the books pair design arguments with source maps. Ask for a verifiable version and path for each mechanism; not all cited paths could be traced to public upstream code. |
| [Awesome Issue Resolution](https://github.com/DeepSoftwareAnalytics/Awesome-Issue-Resolution/tree/29da4162e9898e9ba073bd126cca24ed5dd69563), 89/4, Nov 24 | Deferred: use topic files to narrow an issue-resolution search, then assess the [survey](https://arxiv.org/abs/2601.11655) and individual studies. A generated list is not independent confirmation. |
| [walkinglabs/awesome-harness-engineering](https://github.com/walkinglabs/awesome-harness-engineering/tree/ae9024f0bffff9fd394f6a385f05811a1e973ab1), 4,898/577, Nov 9 | Deferred: use as a companion to the course. It shares links to OpenAI and Anthropic writing with ai-boost, but some common links do not make the collections duplicates. |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code/tree/8656ff0eefe84c23ffe304ccde5efa4aad6d37b8), 60,052 stars in the initial snapshot | Rejected as practice evidence: a broad ecosystem catalog, not just plugins. Its [resource table](https://github.com/hesreallyhim/awesome-claude-code/blob/8656ff0eefe84c23ffe304ccde5efa4aad6d37b8/THE_RESOURCES_TABLE_NEW.csv) separates last check from active or stale status. Keep that distinction; do not rank evidence by stars. |

**Overlap check.** Atlas extracted distinct numeric IDs from arXiv `abs/`
and `pdf/` links, ignoring version suffixes. The pinned VoltAgent README
had 417 IDs. The tmgthb README plus `Autonomous_Agents_Research_Papers_2026_1.md`
through `_4.md` in the linked archive had 8,920. They shared 212, including
`2606.05697`. This measures shared identifiers, not studies: a later conference
paper can describe the same work under a different citation.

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
| [Governance Decay](https://arxiv.org/abs/2606.22528) | Duplicate: reuse the [counterfactual summary comparison](../library/chen-2026-governance-decay.md#removing-the-rule-from-an-otherwise-identical-summary-caused-the-violations). Remove and restore one rule in otherwise identical summaries and score the resulting action, not just the text. These were simulated tasks. |
| [Addressable Recall Compaction](https://arxiv.org/abs/2607.25066), catalog [line 1355](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1355) | Deferred after full-text review: keep references to omitted tool output. Test exact reconstruction separately from whether the agent chooses the right reference. Compare [LongBench results](https://arxiv.org/html/2607.25066v1#Sx5.T1) with the [budget sweep](https://arxiv.org/html/2607.25066v1#A2.T8): at the smallest budget a sliding window beat ARC on Qwen3-32B. No implementation verified. |
| [MemTxn](https://arxiv.org/abs/2607.27834), catalog [line 1363](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1363) | Deferred after full-text review: persist the visible key-to-version map, reopen after recovery, and compare the whole map. [Table 4](https://arxiv.org/html/2607.27834v1#Sx4.T4) reports no failures in 272 controlled runs at 64 active and 16 affected keys, not concurrent-fault coverage. [Ordered token matching](https://arxiv.org/html/2607.27834v1#Sx4.T1) tests source wording, not truth. |
| [Agentic Code Review in the Terminal](https://arxiv.org/abs/2607.16740), catalog [line 1096](https://github.com/ChaoYue0307/awesome-loop-engineering/blob/7543e0b69cdd46b3cbde8bd567796b14c23fcdbc/README.md#L1096) | Curated in [Atlas](../library/code-review/charoenwet-2026-terminal-agent-review.md): in a 362-task benchmark, two terminal reviewers matched historical human comments more often than five static reviewers; two other terminal reviewers did not uniformly outperform. Phase token costs differ, but the study does not establish human acceptance or total cost per accepted result. Methods and artifacts are listed in the record. |

Before this batch, Atlas found no existing record for the latter three arXiv
identifiers in git-tracked library, inbox, syntheses or questions. Index
classifications and titles are discovery aids, not independently established
findings. For terminal review, track matched comments, confirmed defects,
and accepted fixes separately. The [phase analysis](../library/code-review/charoenwet-2026-terminal-agent-review.md#planning-and-validation-were-associated-with-benchmark-outcomes-not-shown-to-cause-them)
does not justify cutting validation when unsuccessful tasks use more of it.

## Adjacent workflow repositories and experience

These repositories are active discovery leads, not proof of adoption. Trace
actual implementation and tool permissions before treating prompts as enforced
controls. Stars/forks and default-branch dates are snapshots.

| Source | Disposition and evidence to seek |
| --- | --- |
| [Superpowers](https://github.com/obra/superpowers), 337,974/30,184, Dec 12 | Deferred: the [subagent skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md) prompts independent acceptance; [verification guidance](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) asks for fresh command evidence. Test reported results against exit status and output; prompts alone do not enforce either step. |
| [Spec Kit](https://github.com/github/spec-kit), 155,583/13,961, Dec 14 | Deferred: the [workflow](https://github.com/github/spec-kit/blob/88a1d6ca2c67abb2b0069bd3e77b1d869582a76d/workflows/speckit/workflow.yml) selects abort on rejection. The [CLI gate](https://github.com/github/spec-kit/blob/88a1d6ca2c67abb2b0069bd3e77b1d869582a76d/src/specify_cli/workflows/step/gate/__init__.py#L149-L212) pauses without input in noninteractive use and returns failure on rejection under that policy. Other policies differ. Check who supplied a verdict and whether [interrupted writes can repeat](https://github.com/github/spec-kit/blob/88a1d6ca2c67abb2b0069bd3e77b1d869582a76d/docs/workflows/developing.md). |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec), 77,099/5,283, Dec 14 | Curated the [historical archive-overwrite report](https://github.com/Fission-AI/OpenSpec/commit/fef961f6e3e21fadc20074b2042d47d578936821) in [Atlas](../library/openspec-2025-archive-overwrite.md). A maintainer [closed a separate report as fixed](https://github.com/Fission-AI/OpenSpec/issues/1246#issuecomment-5049852581). See the [source check](#what-does-openspec-protect) for what to test; Atlas did not run the latest release. |
| [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD), 56,709/6,269, Dec 13 | Deferred: [review triage](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-code-review/step-03-triage.md) asks reviewers to collect all lenses first. Try preserving finding IDs and sources before deduplication; the prompt does not prove severity. |
| [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model), 27,195/2,029, Dec 14 | Deferred: compare the [critic's instructions](https://github.com/google/elephant-goldfish-model/blob/2718d152bacfe5ca7ae0f271b5585017f7709d09/agents/design_critic.md) with the [Claude adapter](https://github.com/google/elephant-goldfish-model/blob/2718d152bacfe5ca7ae0f271b5585017f7709d09/.claude-plugin/agents/design_critic.md), which lists Read, Grep, and Glob. Test actual tool grants on each host before calling the critic read-only. |
| [GSD Core](https://github.com/open-gsd/gsd-core), 12,255/891, Dec 13 on `next` | Deferred: [gate verdict handling](https://github.com/open-gsd/gsd-core/blob/f39554d356b04823d6f754248f26ed5648cab21d/src/gate-verdict.cts) separates unreadable, empty and pass; blocking is separate, so trace the caller. The [active workstream store](https://github.com/open-gsd/gsd-core/blob/f39554d356b04823d6f754248f26ed5648cab21d/src/active-workstream-store.cts) scopes a pointer by session; test two sessions. |
| [Spec Kitty](https://github.com/spec-kitty/spec-kitty), 1,778/205, Dec 15, 4.x prerelease | Deferred: without a merge record the [acceptance preflight](https://github.com/spec-kitty/spec-kitty/blob/0f655dced447903f4da8d185f3d8c19da06df95c/src/specify_cli/consolidation/preflight_acceptance.py) refuses unreadable metadata but leaves an absent file to a separate checkout check. Test corrupt, missing, and resumed states separately. A recorded acceptance date does not show that it covers later changes. |

### Which repositories should not count as current workflows?

- Reject [the archived GSD repository](https://github.com/gsd-build/get-shit-done/tree/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815)
  for current behavior despite 64,039 stars. Its README redirects to GSD Core;
  keep the old tree for historical comparisons only.
- Reject [spec-kit-cn](https://github.com/Linfee/spec-kit-cn/tree/a118e621ae8f11a4672c840037fd5ab9f30a7f9b)
  as a proxy for upstream. The archived fork targets v0.5.0 and ships its own
  CLI and extensions. Translation alone does not explain the differences.
- Reject [superpowers-skills](https://github.com/obra/superpowers-skills/tree/cdcd624ad3fd8026deb692e565351854569798dd)
  as a second evaluation. It is an archived split of the plugin's skills,
  not an independent implementation of today's workflow.
- Reject two archived name matches: [Superpowers Core](https://github.com/superpowers/superpowers-core/tree/cf03790c3f75371b96991512201e81522deb5f3c)
  is a collaborative development environment and [Superpowers Game](https://github.com/superpowers/superpowers-game/tree/26d1f79e4a58a55de942f9d309f09ed0a1ceb8dc)
  is its game engine. Neither is the agent skill project.

### What did practitioners keep or abandon?

| Public experience | Disposition and limit |
| --- | --- |
| [Asana's spec-driven development account](https://asana.com/inside-asana/spec-driven-development) | Curated in [Atlas](../library/li-batra-2026-asana-spec-driven.md): internal experience and uncontrolled numbers; some engineers had tried Spec Kit and OpenSpec without making either routine. Qualifies general adoption claims. |
| [Alludium's retiring spec pipelines](https://donalocallaghan.com/work/spec-driven/) | Curated in [Atlas](../library/ocallaghan-2026-retiring-spec-pipelines.md): the team customized Spec Kit, then retired its replacement while retaining layer skills, an agreed outcome and proportionate proof. Provides a counterexample to assuming the pipeline must be retained. |
| [Tan Le's Spec Kit account](https://tanle.ca/blog/spec-driven-development-spec-kit/) | Deferred: analysis caught incompatible database escaping in the test environment but missed real production volumes. Keep a quickstart with expected counts and test load assumptions. One author, two features, about 2,600 lines of documentation to review. |
| [Austin Xu on OpenSpec and Superpowers](https://austinxyz.github.io/blogs/blog/openspec-superpowers-three-weeks-later) | Deferred: a dashboard layout became a generic table at handoff. Save the agreed mock, link it from the task, and compare the implementation to it. One retrospective; visual differences also produce false alarms. |
| [Aaron Sumner on Superpowers](https://leftofthe.dev/2026/02/19/claude-code-skills-superpowers.html) | Deferred: compare side-by-side execution with delegated work against a reviewable plan. The author hit a subscription ceiling on larger tasks, not a measured cost threshold for others. |
| [OpenSpec discussion 1159](https://github.com/Fission-AI/OpenSpec/discussions/1159) | Deferred: in [one project](https://github.com/jtlapp/sdd-cmp-plan/blob/main/RESULTS.md), OpenSpec matched the requirements on three of three unambiguous critical gaps versus zero with native Claude Code, but surfaced zero of four planted defects in conversation versus one. Compare both measures and [added complexity](https://github.com/jtlapp/sdd-cmp-plan/blob/main/results/code-analysis.txt), not question counts. The author did not review the generated specs. |
| [Hacker News discussion](https://news.ycombinator.com/item?id=48739459) | Deferred: pseudonymous reports of better test discipline and excessive work on tiny edits suggest comparing skill triggers by task size. No prevalence estimate. The [Superpowers release account](https://blog.fsck.com/2026/06/15/Superpowers-6/) describes correcting its own evaluation errors; audit what the scorer counts before trusting savings. |
| [Compound engineering guide](https://every.to/guides/compound-engineering) | Deferred: the authors ask whether the system would catch the same failure next time. Try replaying it after adding guidance or a check. Their staffing and time allocations are not measured optima. |
| [Compound engineering plugin](https://github.com/EveryInc/compound-engineering-plugin), 26,457/2,042 | Deferred: the [review skill](https://github.com/EveryInc/compound-engineering-plugin/blob/2f1dbd5dbc951f1f4e6dd9ff4ade2b00c854836f/skills/ce-code-review/SKILL.md) distinguishes launching a reviewer from receiving its result. Check the actual returned evidence against the [proof expected for that change type](https://github.com/EveryInc/compound-engineering-plugin/blob/2f1dbd5dbc951f1f4e6dd9ff4ade2b00c854836f/compound.yaml). A declaration does not prove enforcement. |

These selected anecdotes cannot estimate retention or a majority pattern.
For the two curated cases, try [challenging an assumption independently of the spec](../library/li-batra-2026-asana-spec-driven.md#a-shared-spec-can-preserve-a-mistaken-design)
and [keeping reusable guidance separate from the process](../library/ocallaghan-2026-retiring-spec-pipelines.md#retiring-the-pipeline-retained-intent-and-evidence).

### What does OpenSpec protect?

At the inspected revision, the [archive path](https://github.com/Fission-AI/OpenSpec/blob/f0c26a9584064f615d520e5589d070adaaaafc78/src/core/archive.ts#L1829-L1869)
rebuilds a proposed update before writing. For a modified requirement, the
[apply code](https://github.com/Fission-AI/OpenSpec/blob/f0c26a9584064f615d520e5589d070adaaaafc78/src/core/specs-apply.ts#L567-L572)
rejects missing scenario names. The [comparison](https://github.com/Fission-AI/OpenSpec/blob/f0c26a9584064f615d520e5589d070adaaaafc78/src/core/parsers/requirement-blocks.ts#L686-L716)
counts repeated names, and the [authoring validator](https://github.com/Fission-AI/OpenSpec/blob/f0c26a9584064f615d520e5589d070adaaaafc78/src/core/validation/validator.ts#L796-L806)
can flag the loss earlier. This is a source reading, not a tested merge guarantee.

Try two edits to one requirement. After applying the first, check the second
against the updated requirement, including a case with two identically named
scenarios. Then change a scenario's meaning without changing its name.
The name comparison alone cannot detect that loss.

## Harnesses, traces and measurement

Prioritize inspectable artifacts and bounded comparisons, not benchmark rank as
a proxy for accepted human outcomes. Stars/forks and dates are search snapshots.

| Source | Disposition and limits |
| --- | --- |
| [mini-swe-agent output files](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/docs/usage/output_files.md), 10,569/1,431, Sep 3 | Deferred as a separate source: compare the documented fields with a real trace. A submission is not a verdict, and a zero cost field need not mean free execution. |
| [SWE-bench experiments](https://github.com/SWE-bench/experiments), 289/349, Sep 3 | Curated [one submission](../library/swe-bench-2026-mini-gemini-run.md). Link the [manifest](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/metadata.yaml) to a revision and distinguish suite size from the 441 items with call counts. |
| [Submitter trajectories](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/tree/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/trajs) | Part of the same [curated run](../library/swe-bench-2026-mini-gemini-run.md#one-instance-joins-submission-patch-and-recorded-verdict): match patch bytes across trace, prediction, and log before interpreting the test result. The checked Django example is not evidence of all 500 outcomes. |
| [TokenEconomizer](https://github.com/microsoft/TokenEconomizer/tree/7993da53b42288263e2837c96707a2fc30f90066), 9,209/668, Dec 1 | Curated [paper](https://arxiv.org/html/2610.22732v1) in [Atlas](../library/li-2026-tokeneconomizer.md); the [experiments](https://github.com/microsoft/TokenEconomizer/blob/7993da53b42288263e2837c96707a2fc30f90066/experiments/README.md) are supporting artifacts, not a replication. On 277 tasks, mean cache-aware cost fell 18.4–30.9%, but first-attempt success fell in one of five settings. Measure initial overhead and the combined system; do not add isolated savings. |
| [Aider leaderboards](https://aider.chat/docs/leaderboards/), repository 50,474/5,182, May 22 | Deferred: the gpt-5 (high) run dated 2025-08-23 passed 117/225 on the first attempt and 198/225 by the second; 91.6% were well formed. Split retries from format compliance when comparing runs. [Prices are historical](https://aider.chat/docs/leaderboards/notes.html#notes-on-pricing); latest runs are October 2025 and do not measure human-accepted results. |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent), 20,982/2,294, Jul 16 | Deferred: compare [command definitions](https://github.com/SWE-agent/SWE-agent/blob/3ea751c087f32b16e039a2233dd6eefecef325d5/sweagent/tools/commands.py) with [action parsers](https://github.com/SWE-agent/SWE-agent/blob/3ea751c087f32b16e039a2233dd6eefecef325d5/sweagent/tools/parsing.py). Count malformed tool calls separately from failed commands. Demos do not establish failure rates. |
| [OpenHands](https://github.com/OpenHands/OpenHands), 95,567/12,841, Dec 15 | Deferred: the [architecture](https://github.com/OpenHands/OpenHands/blob/729b3b25fa3c1b6e5dbbb5856f624e04f2c995ea/docs/architecture.md) separates the control interface from the server that runs actions. Follow [the agent protocol](https://github.com/OpenHands/OpenHands/blob/729b3b25fa3c1b6e5dbbb5856f624e04f2c995ea/docs/ACP_AGENTS.md) to the execution host before attributing behavior to the UI. Server behavior not tested. |
| [OpenHands benchmarks](https://github.com/OpenHands/benchmarks), 139/98, Nov 24 | Deferred: [Commit0](https://github.com/OpenHands/benchmarks/blob/07f0e162072b71f43379d46d603bce9786fa07c8/benchmarks/commit0/README.md) documents separate patches, test output, and runner exit codes per repository. Retain all three. Filling stubs is not equivalent to solving reported issues. |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench), 6,332/1,084, Sep 2 | Deferred: [grading code](https://github.com/SWE-bench/SWE-bench/blob/02e7a74ffd0b707aab73d203fe87bdc7c76afc8e/swebench/harness/grading.py) looks for positive evidence a test suite ran. Try an empty test log as a negative control. This pin is not necessarily the grader used for the submission above. |
| [SWE-smith](https://github.com/SWE-bench/SWE-smith), 851/143, Mar 21 | Deferred: the [generation pipeline](https://github.com/SWE-bench/SWE-smith/blob/9b74ac08118a85c39c356802f7961893af73e07f/README.md) selects synthetic faults that break at least one test. Use these for known-failure checks, not to estimate how often real defects escape a suite. |
| [DeepSWE vendor pilot](https://deepswe.datacurve.ai/blog/deepswe#evaluation-harness) | Deferred: the authors compared mini-swe-agent and native harnesses for three models on the same ten SWE-Bench Pro tasks. Audit the grader before attributing differences; the small pilot cannot establish a general ranking. Separately defer the [v1.1 grading update](https://deepswe.datacurve.ai/blog/deepswe-v1-1), which grades a committed diff in a fresh verifier. |
| [Vals harness benchmark](https://www.vals.ai/benchmarks/harness-benchmark) | Curated in [Atlas](../library/vals-2026-harness-benchmark.md): near scores do not establish equivalence; costs and benchmark selection differ. Inspect timeout and disk-exhaustion breakdowns rather than only aggregate scores; causes and frequency remain uncertain. Qualifies harness-comparison claims. |
| [Strands harness-choice report](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/) | Deferred: reports self-evaluation and 82,400 matched trials across nine models and matched model-dataset combinations, out of roughly 94,000 trials. Report both denominators: estimated costs include errored trials, while accuracy excludes errors. Mixed noncoding tasks and no human acceptance outcome limit comparison. |

## Knowledge disposition and gaps

Seven curated records cover two production accounts, an archive incident,
terminal review, stock harnesses, a cost controller, and one benchmark
submission. [What to keep from specification workflows](../syntheses/what-to-keep-from-spec-workflows.md)
compares the accounts and incident with the existing staged exercise study.
They do not establish that one workflow beats another in production.

The [single-run cost comparison](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md)
retains its scope. [TokenEconomizer](../library/li-2026-tokeneconomizer.md#early-tasks-could-cost-more-than-the-default)
adds a different question: how many tasks share the cost of learning about a
repository? Its cache-weighted estimate is not a bill. The [SWE-bench audit](../library/swe-bench-2026-mini-gemini-run.md#call-averages-depend-on-the-denominator-and-missing-attempts)
shows how the denominator changes a reported mean, not which intervention
lowers cost. Neither result contradicts the single-run findings.

The [verification](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and [accepted-result cost](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change)
questions remain open. No new term is needed. Across the sample, comparable
review effort, long-term retention, and independent reproduction are missing.
The Chinese-language check covered selected sections, not the full corpus.
Deduplication beyond the sample and rights for further reuse remain open.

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
