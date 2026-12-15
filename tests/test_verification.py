import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("replay", ROOT / "examples/verification/replay.py")
replay = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(replay)


class VerificationTests(unittest.TestCase):
    def test_actual_candidates_and_verdicts(self):
        result = replay.replay()
        self.assertEqual([r["reference_pass"] for r in result["candidates"]], [True, False, False, False])
        self.assertEqual(result["summary"], {
            "builder": {"escapes": 3, "false_blocks": 0},
            "review": {"escapes": 0, "false_blocks": 0},
            "combined": {"escapes": 0, "false_blocks": 0},
        })
        self.assertEqual([result["details"][f"candidate_{n}"]["review"]["verdict"] for n in range(1, 5)],
                         ["ACCEPT", "BLOCK", "BLOCK", "BLOCK"])

    def test_scoring_false_blocks_and_escapes(self):
        rows = [
            {"candidate": "a", "reference_pass": True, "builder_accept": False, "review_accept": True},
            {"candidate": "b", "reference_pass": True, "builder_accept": True, "review_accept": False},
            {"candidate": "c", "reference_pass": False, "builder_accept": True, "review_accept": True},
            {"candidate": "d", "reference_pass": False, "builder_accept": False, "review_accept": True},
        ]
        result = replay.score(rows)
        self.assertEqual(result["summary"], {
            "builder": {"escapes": 1, "false_blocks": 1},
            "review": {"escapes": 2, "false_blocks": 1},
            "combined": {"escapes": 1, "false_blocks": 2},
        })
        self.assertEqual(result["candidates"][3]["outcomes"], {
            "builder": "block", "review": "escape", "combined": "block"})

    def test_strict_scoring_input(self):
        good = {"candidate": "a", "reference_pass": True, "builder_accept": True, "review_accept": False}
        for invalid in ([], {}, [good, good], [{**good, "builder_accept": 1}],
                        [{**good, "candidate": ""}], [{**good, "extra": 1}],
                        [{k: v for k, v in good.items() if k != "review_accept"}]):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                replay.score(invalid)

    def test_builder_rejects_failed_example_or_error(self):
        def raises(value):
            raise ValueError()
        for function in (lambda value: [], raises):
            with self.subTest(function=function):
                self.assertFalse(replay.builder_accepts(SimpleNamespace(merge_intervals=function)))

    def test_reference_catches_mutation_even_on_exception(self):
        def mutates_then_raises(value):
            if isinstance(value, list):
                value.append((0, 1))
            raise ValueError()
        self.assertTrue(any("mutated input" in failure for failure in replay.reference_failures(mutates_then_raises)))


if __name__ == "__main__":
    unittest.main()
