+++
id = "swe-bench-2026-mini-gemini-run"
title = "mini-SWE-agent Gemini 3.5 Flash SWE-bench Verified submission"
source = "SWE-bench experiments, mini-SWE-agent 2.4.2 Gemini 3.5 Flash submission. https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/README.md"
kind = "benchmark submission"
date = ""
topics = ["cost-and-models", "verification", "the-landscape"]
related = ["vals-2026-harness-benchmark"]
+++

# mini-SWE-agent Gemini 3.5 Flash SWE-bench Verified submission

## Scope and currency

Source date unknown; checked 2026-12-15. This is one benchmark submission with multiple constituent artifacts, not independent studies. The [metadata](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/metadata.yaml) identifies mini-SWE-agent 2.4.2, Gemini 3.5 Flash and the matching artifact repository commit. The environment includes a mutable `:latest` image tag. A new model, harness, environment or source revision could change the result.

Topics: [Cost and models](../TOPICS.md#cost-and-models), [Verification](../TOPICS.md#verification), [The landscape](../TOPICS.md#the-landscape).

## Evidence

### One submission reports 359 resolved out of 500 suite instances

The [submission README](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/README.md) lists one attempt per instance but counts 441 as attempted, 59 without a patch, and 359 of 500 resolved. The authors report re-deriving verdicts from recorded test output with `swebench submit package`. This measures the combined model and harness against benchmark tests, not human acceptance.

The submission provides inspectable artifacts, but its own report and regrading are not independent reproduction. Atlas did not independently rerun the benchmark. There is no baseline comparison here; budget, human effort, human acceptance, merge outcomes and total cost including failures are unknown. The recorded `instance_cost` of 0.0 does not establish free execution. Results apply to this suite and configuration, not necessarily other tasks or environments.

### Call averages depend on the denominator and missing attempts

The [metadata](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/metadata.yaml) reports 39.03 calls per instance. Atlas summed `api_calls` in the 441 keyed entries of [per-instance details](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20260901_mini-v2.4.2_gemini-3-5-flash/per_instance_details.json): 19,515 calls. Dividing by 441 gives 44.25 per listed attempt; dividing by 500 gives 39.03 per suite item. The records do not establish whether the other 59 items consumed any calls.

This artifact-based accounting **extends** [Vals's stock harness scores and costs](vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model) with inspectable per-instance call counts and a denominator distinction. Vals evaluates a different composite task set, including SWE-bench Multimodal rather than Verified, and reports monetary cost per test; neither submission replicates the other or establishes cost per human-accepted result.

### One instance joins submission, patch and recorded verdict

The pinned artifact repository contains 441 [predictions](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/blob/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/all_preds.jsonl), 441 log entries and 441 trajectories, not 500. For `django__django-14089`, Atlas joined by `instance_id`: the [trajectory](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/blob/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/trajs/django__django-14089.traj.json) `info.submission`, the prediction's parsed `model_patch` and the [patch file](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/blob/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/logs/django__django-14089/patch.diff) were byte-equal after UTF-8 encoding: 400 bytes, SHA-256 `44b7b405705194187d0e1e55ec0b0d59b1ae396eb4384c58d20efb936bf2e5bd`. Both per-instance details and trajectory `info.model_stats` report 15 calls. A submitted patch is not itself a verdict.

The instance [report](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/blob/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/logs/django__django-14089/report.json) records patch applied, `resolved: true` and `test_reversed` passed. Atlas decoded the [recorded test output](https://github.com/SWE-bench/20260901_mini-v2.4.2_gemini-3-5-flash/blob/2f6637a2557da1f7b5f2b583ab7090a077bbeed2/logs/django__django-14089/test_output.txt.gz) and observed `test_reversed` ok and 44 tests OK. These artifacts support an audit of this recorded instance, not an independent rerun or a claim about all traces. The prediction identifier `gemini-3-5-flash-fair` differs from the metadata tag `gemini-3-5-flash`; the reason is unknown.
