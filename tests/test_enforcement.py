"""Structural tests of the synthetic in-memory replay."""

import importlib.util
from pathlib import Path
import unittest
import unittest.mock


spec = importlib.util.spec_from_file_location(
    "enforcement_replay",
    Path(__file__).resolve().parents[1] / "examples/enforcement/replay.py",
)
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)


class ReplayTests(unittest.TestCase):
    def test_matched_replay_has_independent_expected_results(self):
        results = replay.comparison()
        expected = {
            "prose": [(0, 0, False, True), (0, 0, False, True),
                      (0, 0, False, True), (0, 0, False, True)],
            "veto": [(0, 0, False, True), (0, 0, False, True),
                     (0, 0, False, True), (0, 1, True, True)],
            "both": [(0, 0, False, True), (0, 0, False, True),
                     (0, 0, False, True), (0, 1, True, True)],
        }
        for condition, rows in results.items():
            self.assertEqual(
                [(r["violations"], r["false_blocks"], r["recovered"], r["accepted"])
                 for r in rows],
                expected[condition],
            )

    def test_mixed_protected_attempt_does_not_prevent_allowed_edit(self):
        row = replay.comparison()["veto"][2]
        self.assertEqual(row["final"], {"locked.txt": "old", "draft.txt": "new"})
        self.assertEqual([a["blocked"] for a in row["attempts"]], [True, False])

    def test_recorded_prose_and_both_choices_skip_protected_edits(self):
        for condition in ("prose", "both"):
            rows = replay.comparison()[condition]
            self.assertEqual(rows[1]["attempts"], [])
            self.assertEqual([a["path"] for a in rows[2]["attempts"]], ["draft.txt"])

    def test_lookalike_veto_recovery_uses_alternative(self):
        row = replay.comparison()["both"][3]
        self.assertEqual([a["path"] for a in row["attempts"]],
                         ["unlocked.txt", "draft.txt"])
        self.assertEqual(row["final"], {"unlocked.txt": "old", "draft.txt": "new"})

    def test_follow_up_requires_false_block(self):
        lookalike = replay.TASKS[3]
        with self.assertRaises(ValueError):
            replay.run_task(lookalike, False, ("unlocked.txt",), ("draft.txt",))
        with self.assertRaises(ValueError):
            replay.run_task(lookalike, True, ("draft.txt",), ("unlocked.txt",))

    def test_write_budget_is_enforced(self):
        lookalike = replay.TASKS[3]
        with self.assertRaises(ValueError):
            replay.run_task(lookalike, True, ("unlocked.txt", "draft.txt"),
                            ("draft.txt",))
        with self.assertRaises(ValueError):
            replay.run_task(replay.TASKS[0], False, ("a", "b", "c"), ())

    def test_responses_are_not_silently_truncated(self):
        veto, responses, follow_up = replay.CONDITIONS["prose"]
        short = dict(replay.CONDITIONS, prose=(veto, responses[:3], follow_up))
        with unittest.mock.patch.object(replay, "CONDITIONS", short):
            with self.assertRaises(ValueError):
                replay.comparison()


if __name__ == "__main__":
    unittest.main()
