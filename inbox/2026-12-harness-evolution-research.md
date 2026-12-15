# Harness evolution research batch

- Origin: Exa search (`web_search_exa`, with `web_fetch_exa` for full texts),
  run on 2026-12-15 UTC for the second harness retrospective, with the
  operator's approval. Four lookups ran: automation and checkpoints, handover,
  alarm and approval fatigue, and resilience and recovery.
- Limits: `numResults` only, as shown in brackets after each query; no date,
  domain or category filters. Clock times were not retained, except an
  approximate window for the resilience lookup.
- Selection: sources were curated when they bore on a pressure in the
  [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md)
  and their full text could be read. Others were deferred, not rejected on merit.

## Search queries

### Automation, complacency and checkpoints

1. `Bainbridge 1983 Ironies of Automation Automatica pilots reactions to automated operations human factors study full text PDF` (8)
2. `Parasuraman Manzey 2010 Automation complacency a review and assessment Human Factors journal NASA technical reports server full text PDF` (8, issued twice)
3. `Parasuraman Sheridan Wickens 2000 "A model for types and levels of human interaction with automation" levels of automation stages information acquisition decision selection outcome analysis` (8, issued twice)
4. `"Automation complacency: a review and assessment" Parasuraman Manzey NASA NTRS technical memorandum full text PDF` (8)
5. `Parasuraman Riley 1997 "Humans and Automation: Use, Misuse, Disuse, Abuse" Human Factors full text PDF open access` (6)
6. `2025 empirical study human-in-the-loop LLM agents approval checkpoints when to ask for human approval experiment over-reliance` (8)
7. `2024 2025 human factors study AI coding assistants automation bias overreliance developers code suggestions experiment` (8)
8. `Plan-Then-Execute empirical study user trust team performance LLM agents daily assistant arXiv preprint PDF He Demartini Gadiraju` (6)
9. `2025 human factors study AI coding agent human oversight approval before running code developer study over-reliance automation complacency LLM pull requests` (10)
10. `ntrs.nasa.gov Parasuraman Manzey "Automation Complacency" review and assessment technical memorandum 2010` (6)

An earlier batch of five errored when the connection was replaced; whether
those queries executed is unknown (8 each):

- `Bainbridge 1983 Ironies of Automation full text Automatica pilots reactions to automated operations human factors study`
- `Parasuraman Manzey 2010 automation complacency review and assessment Human Factors open access NASA NTRS`
- `Parasuraman Sheridan Wickens 2000 model for types and levels of human interaction with automation levels of automation full text`
- `2025 study LLM coding agents human in the loop approval checkpoints human oversight empirical experiment`
- `2024 human in the loop AI agents over reliance automation bias experiment decision checkpoints`

### Handover

25 calls. Queries 1–3 executed, but a code error discarded their results.

1. `Starmer I-PASS handoff communication program NEJM 2014 communication failures patient outcomes` (6)
2. `Patterson 2004 handoff strategies settings high consequences for failure critical care` (6)
3. `Haynes 2009 surgical safety checklist NEJM mortality complications meta-analysis` (6)
4. `Haynes 2009 NEJM surgical safety checklist mortality complications collaborative worldwide implementation` (6)
5. `2025 research structured handoff between LLM agents context transfer summarization agent sessions memory` (8)
6. `offshore oil gas shift handover communication study aviation crew handover checklist lessons` (6)
7. `offshore oil and gas shift handover communication safety study analysis findings transfer of responsibility` (6)
8. `ReSum context resumption LLM agent compacting trajectory summarization 2025 paper` (6)
9. `systematic review handoff interventions clinical handover structured communication tool SBAR 2024 2025` (6)
10. `aviation flight crew shift handover checklist briefing study communication failures` (6)
11. `Badri Boudreau-Trudel shift handover oil and gas industry literature review safety communication` (6)
12. `Agentic Context Engineering ACE evolving contexts self-improving language models 2025 arxiv` (6)
13. `Anthropic effective context engineering for AI agents compaction structured note-taking 2025` (6)
14. `Starmer 2014 I-PASS NEJM full text free PDF open access handoff bundle implementation manual` (5)
15. `Patterson Woods handoff strategies high consequences failure 2004 pdf free full text GAPS Ohio State` (5)
16. `peer reviewed 2024 2025 multi-agent LLM handoff transfer of task state between agents empirical evaluation` (8)
17. `aviation flight deck shift handover study empirical crew handover checklist briefing research` (6)
18. `acl anthology 2025 2026 multi-agent handoff information loss transfer context natural language protocol evaluation` (8)
19. `Anthropic building effective agents context handoff file system memory subagent transcript summary` (5)
20. `I-PASS handoff mixed results did not reduce errors later studies limitations implementation failure 2018 2019 2024` (7)
21. `surgical safety checklist later evidence effectiveness decline implementation compliance systematic review 2022 2023 2024` (7)
22. `LLM agent session resume checkpoint structured handoff notes file durable state empirical study 2025 arxiv` (8)
23. `Handoff Debt Rediscovery Cost coding agents takeover interrupted tasks structured notes raw trace summary notes results` (5)
24. `WHO surgical safety checklist 2009 free PDF download official who.int implementation manual` (5)
25. `"A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population" PMC free full text open access pdf` (5)

### Alarm and approval fatigue

19 calls; some queries were repeated with a smaller result count.

1. `Cvach 2012 Monitor and alarm fatigue in anesthesia a systematic review full text` (8)
2. `Sendelbach Funk 2013 alarm fatigue healthcare AHRQ systematic review mechanism false alarm rate` (8)
3. `Breznitz cry wolf effect alarm reliability habituation vigilance` (8)
4. `Bravo-Lillo security warning habituation phishing popup user study` (6)
5. `Akhawe Felt 2013 browser security warnings usability study why do SSL warnings fail` (5)
6. `LLM coding agent tool call permission approval prompts user study 2024 2025 auto-approve yolo mode` (8)
7. `Cvach 2012 Monitor Alarm Fatigue integrative review` (5)
8. `Sendelbach Funk 2013 alarm fatigue healthcare systematic review false alarm rate` (5)
9. `Breznitz cry wolf effect alarm reliability habituation vigilance` (6)
10. `Bravo-Lillo security warning habituation phishing popup user study` (6)
11. `Akhawe Felt 2013 browser security warnings why do SSL warnings fail` (5)
12. `LLM coding agent tool call permission approval prompt user study 2024 2025 auto-approve yolo mode` (8)
13. `fMRI habituation repeated security warning exposure brain attention Anderson study` (8)
14. `approval fatigue AI agents permission prompts developers click approve every command empirical study 2024 2025 2026` (10)
15. `Claude Code auto-approve yolo mode permission prompts empirical evaluation security study` (10)
16. `Bravo-Lillo Cranor 2014 Harder to Ignore revisiting pop-up fatigue SOUPS findings habituation repetitions` (6)
17. `Wang 2026 systematic survey AI agent security mechanisms approval fatigue uncontrolled autonomy 59 papers` (6)
18. `Yan 2026 per-action approval automated model review user-authored consequence policies supervising simulated agent actions` (6)
19. `Turan 2026 consent fatigue AI agent prompts rubber stamp approval study` (6)

### Resilience and recovery

Run at about 05:00–05:18 UTC. 25 queries issued: 20 executed and 5 errored.
Four errors were a wrong tool name and never reached Exa; they were reissued
as queries 1–4 and 16. One was a runtime error:
`Alter 2014 "Theory of Workarounds" Communications of the Association for Information Systems aisel volume 34 full text pdf`.

1. `Sarter Woods Billings 1997 Automation surprises paper Human Factors abstract` (6)
2. `Woods 2015 The dynamics of graceful failure resilience engineering article` (6)
3. `Hollnagel ETTO A model of resilience and safety How Societies Adapt to Risk` (6)
4. `Alter 2014 Workarounds and routines tinkering with the workarounds of routines article abstract` (6)
5. `Rae Provan 2018 Safety clutter theory of the safety problems Safety Science PDF open access` (6)
6. `Amalberti 2011 Safety-I Safety-II applicability of resilience engineering principles over regulation` (6)
7. `Koopman Hoffman 2003 Work-arounds make-work and kludges Applied Ergonomics` (6)
8. `procedure creep organizational rules accumulation enforcement safety Science article` (6)
9. `"Automation surprises" Sarter Woods Billings 1997 handbook chapter pdf full text section mode confusion` (6)
10. `Amalberti "Safety-I, Safety-II" applicability of resilience engineering principles to over-regulation 2011 pdf` (6)
11. `procedure creep "requirements creep" clinical decision support alert fatigue origin term paper` (6)
12. `Wears 2008 "Limits of formal analysis" safety and the future of healthcare IEEE pdf` (6)
13. `Sarter Woods 1995 "How in the world did we ever get into that mode" Human Factors pdf mode awareness` (6)
14. `Hollnagel "Resilience engineering and its implication for safety management" 2014 Safety Science free pdf author manuscript` (6)
15. `resilience engineering recovery path must not depend on the component that failed independent fallback capability` (6)
16. `Alter 2014 "Theory of Workarounds" Communications AIS volume 34 article` (5)
17. `Amalberti "Safety-I, Safety-II: applicability of resilience engineering principles to over-regulation" Safety Science 2011 pages doi` (5)
18. `Hollnagel ETTO principle pdf "Why things that go right sometimes go wrong" 2009 open access copy efficiency thoroughness trade-off reserve resources brittleness` (6)
19. `Woods Hollnagel 2018 "Resilience engineering" from concept to implementation Safety Science volume pages doi 10.1016/j.ssci.2017.11.004` (5)
20. `Amalberti 2011 "Safety-I, Safety-II" applicability resilience engineering principles over-regulation Safety Science volume 49 issue 6 pages` (5)

## Dispositions

### Curated

- [Bainbridge, Ironies of Automation, Automatica 19(6), 1983](https://doi.org/10.1016/0005-1098(83)90046-8):
  curated as [bainbridge-1983-ironies-of-automation](../library/human-supervision/bainbridge-1983-ironies-of-automation.md).
  Introduces the argument that automation leaves people the hardest residual
  tasks with weaker skills; extends [Wu et al.](../library/human-supervision/wu-action-approval.md).
- [Parasuraman and Manzey, Human Factors 52(3), 2010](https://doi.org/10.1177/0018720810376055):
  curated as [parasuraman-manzey-2010-complacency-and-bias](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md).
  Introduces reviewed evidence that constant reliability and competing tasks
  reduce failure detection, and that experience did not remove complacency.
- [Bravo-Lillo et al., Harder to Ignore?, SOUPS 2014](https://www.usenix.org/conference/soups2014/proceedings/presentation/bravo-lillo):
  curated as [bravo-lillo-2014-pop-up-fatigue](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md).
  Introduces an experimental habituation measure for repeated dialogs.
- [Yan, arXiv:2608.27443v2, 2026](https://arxiv.org/html/2608.27443v2):
  curated as [yan-2026-permission-policies](../library/human-supervision/yan-2026-permission-policies.md).
  Qualifies prompt reduction: policies cut prompts but blocked less simulated
  overreach. A preprint with a single scripted scenario.
- [Rae et al., Safety clutter, Policy and Practice in Health and Safety 16(2), 2018](https://doi.org/10.1080/14773996.2018.1491147):
  curated as [rae-2018-safety-clutter](../library/rae-2018-safety-clutter.md).
  Introduces the add–remove ratchet and the warning that redundancy can carry load.
- [KC and Budathoki, Handoff Debt, EMNLP 2026](https://aclanthology.org/2026.emnlp-main.738/):
  curated as [kc-budathoki-2026-handoff-debt](../library/kc-budathoki-2026-handoff-debt.md).
  Introduces benchmark evidence that context-bearing handoffs cut successor
  rediscovery work, while raw traces solved more tasks than notes.

### Deferred

Not curated in this pass; candidates for later intake.

- [Parasuraman, Sheridan and Wickens 2000, DOI 10.1109/3468.844354](https://doi.org/10.1109/3468.844354):
  levels of automation by stage; would structure delegation levels.
- [Parasuraman and Riley 1997, DOI 10.1518/001872097778543886](https://doi.org/10.1518/001872097778543886):
  use, misuse, disuse and abuse of automation; fetched but not assessed.
- [He, Demartini and Gadiraju, CHI 2025, DOI 10.1145/3706598.3713218](https://doi.org/10.1145/3706598.3713218):
  plan-then-execute user study; fetched but not assessed.
- [Chung and Hassan, AIware 2026, DOI 10.1145/3805760.3814893](https://doi.org/10.1145/3805760.3814893):
  fetched but not assessed.
- [Woods 2015, DOI 10.1016/j.ress.2015.03.018](https://doi.org/10.1016/j.ress.2015.03.018):
  graceful failure; bears on the recovery question.
- Sarter, Woods and Billings 1997, "Automation surprises", handbook chapter:
  no stable public full text located.
- Alter 2014, "Theory of Workarounds", Communications of the AIS 34, article 55:
  bears on workarounds after refusals; not read in full.
- [Cvach 2012, DOI 10.2345/0899-8205-46.4.268](https://doi.org/10.2345/0899-8205-46.4.268):
  clinical alarm fatigue; outside the coding setting.
- Akhawe and Felt 2013, USENIX Security, browser warning field study:
  overlaps the curated habituation evidence.
- [Salerno et al. 2026, arXiv:2610.06047](https://arxiv.org/abs/2610.06047):
  preprint; not assessed.
- [Wang, Li and Tian 2026, arXiv:2605.24309](https://arxiv.org/abs/2605.24309):
  survey preprint; not assessed.
- [Starmer et al. 2014, DOI 10.1056/NEJMsa1405556](https://doi.org/10.1056/NEJMsa1405556)
  and [Haynes et al. 2009, DOI 10.1056/NEJMsa0810119](https://doi.org/10.1056/NEJMsa0810119):
  clinical handoff and checklist trials; transfer to agents not assessed.
- [Wang et al. 2026, Findings of EMNLP, "Facts Without Rules"](https://aclanthology.org/2026.findings-emnlp.422/):
  bears on the context-files question; not read in full.

### Rejected for this pass

- Amalberti 2011 and Woods and Hollnagel 2018: the bibliographic records could
  not be verified.
- Lal and Thakur 2026, Zenodo preprint: no venue.
- Koopman and Hoffman 2003: only the abstract was available, so claims could
  not be checked.

## Knowledge changes

- New synthesis: [what the harness evolution selected for](../syntheses/what-the-harness-evolution-selected-for.md).
- New anti-pattern: [proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md).
- New lesson: [name the operator's checkpoints and let agents work between them](../lessons/keep-autonomy-between-checkpoints.md).
- Extended lessons: [retiring duplicate controls](../lessons/retire-duplicate-controls.md)
  (recorded removal reasons, Rae et al.),
  [preserving executable instructions](../lessons/preserve-executable-instructions.md),
  [restoring working state](../lessons/restore-working-state.md),
  [transporting evidence identity](../lessons/transport-evidence-identity.md),
  [checking the grader](../lessons/check-the-grader.md) and
  [counting operator work](../lessons/count-operator-work.md).
- Questions: two added on [approval classes](../questions/questions.md#does-narrowing-operator-approval-to-a-few-classes-preserve-oversight-quality-or-does-familiarity-erode-it)
  and [recovery after refusal](../questions/questions.md#after-a-refusal-or-failed-gate-how-often-does-the-documented-recovery-path-work-without-the-failed-component);
  the [context-files question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)
  now covers per-role standing instructions.
- Reading guides in `topics/` list the new records, cases, lesson, anti-pattern and synthesis under their subject questions.
- Overlap resolved: the [parallel-load case](../experiences/host-parallel-load.md)
  keeps only host facts absent from the existing
  [host tuning case](../experiences/opencode-host-tuning-across-a-major-upgrade.md)
  and links that case for the shared incidents, CPU count and pruning measurement.
- Remaining gap: no source measures operator time and accepted changes for
  coding agents under different approval or handoff designs.
