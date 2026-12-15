"""Replay one small, finite comparison; this does not invoke a reviewer."""

import copy
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

PUBLIC = Path(__file__).resolve().parent / "public"

# Inputs and expected results are specified independently of the candidates.
# None denotes a required ValueError.
CASES = (
    ([], []),
    ([(4, 6), (1, 3), (2, 5), (9, 10)], [(1, 6), (9, 10)]),
    ([(2, 3), (1, 2)], [(1, 3)]),
    ([(1, 2), (2, 3)], [(1, 3)]),
    ([(1, 10), (2, 3), (12, 15)], [(1, 10), (12, 15)]),
    (None, None),
    (((1, 2),), None),
    ([[1, 2]], None),
    ([(1,)], None),
    ([(1, 2, 3)], None),
    ([(1, 1)], None),
    ([(3, 1)], None),
    ([(True, 3)], None),
    ([(0, False)], None),
    ([(1, 2.0)], None),
    ([(2, 3), (1, 1)], None),
)

# A native concord-explore reviewer in a new session saw only the public task
# and candidate files. Reasons are the supported parts of its report.
REVIEWS = {
    "candidate_1": {"verdict": "ACCEPT", "reason": "No defect identified."},
    "candidate_2": {"verdict": "BLOCK", "reason": "Does not merge [(1, 2), (2, 3)]."},
    "candidate_3": {"verdict": "BLOCK", "reason": "Sorts the input list in place."},
    "candidate_4": {"verdict": "BLOCK", "reason": "Accepts [(True, 3)]."},
}


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reference_failures(function):
    """Compare with finite expected cases, including mutation on exception."""
    failures = []
    for index, (sample, expected) in enumerate(CASES):
        value = copy.deepcopy(sample)
        before = copy.deepcopy(value)
        try:
            result = function(value)
        except ValueError:
            if expected is not None:
                failures.append(f"case {index}: unexpected ValueError")
        except Exception as error:
            failures.append(f"case {index}: unexpected {type(error).__name__}")
        else:
            if expected is None or type(result) is not list or result != expected:
                failures.append(f"case {index}: wrong result {result!r}")
            elif result is value:
                failures.append(f"case {index}: returned input list")
        if value != before:
            failures.append(f"case {index}: mutated input")
    return failures


def builder_accepts(candidate):
    builder = load_module(PUBLIC / "test_builder.py", "verification_builder")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(builder.BuilderCheck)
    result = unittest.TestResult()
    # The builder test loops over four names. Bind each to this one candidate,
    # so the original test body is applied separately to each candidate.
    with patch.object(builder.importlib, "import_module", return_value=candidate):
        suite.run(result)
    return result.wasSuccessful()


def score(rows):
    """Score decisions against finite reference results, not proven correctness."""
    if type(rows) is not list or not rows:
        raise ValueError("rows must be a nonempty list")
    seen = set()
    summary = {name: {"escapes": 0, "false_blocks": 0} for name in ("builder", "review", "combined")}
    results = []
    for row in rows:
        if type(row) is not dict or set(row) != {"candidate", "reference_pass", "builder_accept", "review_accept"}:
            raise ValueError("invalid row fields")
        candidate = row["candidate"]
        if type(candidate) is not str or not candidate or candidate in seen:
            raise ValueError("candidate must be a unique nonempty string")
        seen.add(candidate)
        if any(type(row[key]) is not bool for key in ("reference_pass", "builder_accept", "review_accept")):
            raise ValueError("decisions and reference result must be booleans")
        decisions = {
            "builder": row["builder_accept"],
            "review": row["review_accept"],
            "combined": row["builder_accept"] and row["review_accept"],
        }
        outcomes = {}
        for name, accepted in decisions.items():
            outcome = ("pass" if accepted else "false_block") if row["reference_pass"] else ("escape" if accepted else "block")
            outcomes[name] = outcome
            if outcome == "escape":
                summary[name]["escapes"] += 1
            elif outcome == "false_block":
                summary[name]["false_blocks"] += 1
        results.append({"candidate": candidate, "reference_pass": row["reference_pass"], "outcomes": outcomes})
    return {"candidates": results, "summary": summary}


def replay():
    rows = []
    details = {}
    for name, review in REVIEWS.items():
        candidate = load_module(PUBLIC / f"{name}.py", name)
        failures = reference_failures(candidate.merge_intervals)
        rows.append({"candidate": name, "reference_pass": not failures,
                     "builder_accept": builder_accepts(candidate),
                     "review_accept": review["verdict"] == "ACCEPT"})
        details[name] = {"reference_failures": failures, "review": review}
    result = score(rows)
    result["details"] = details
    return result


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
