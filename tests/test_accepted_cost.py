import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "accepted_cost.py"
EXAMPLE = ROOT / "examples" / "cost" / "repairs.json"


def run_ledger(ledger):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "ledger.json"
        path.write_text(json.dumps(ledger), encoding="utf-8")
        return subprocess.run([sys.executable, "-B", str(SCRIPT), str(path)],
                              text=True, capture_output=True, check=False)


def ledger(accepted=True):
    return {"human_cost_per_minute": 2, "workflows": [{"name": "A", "outcomes": [
        {"id": "one", "accepted": accepted, "attempts": [
            {"human_minutes": 3, "machine_cost": 1},
            {"human_minutes": 2, "machine_cost": 2}]}]}]}


class AcceptedCostTest(unittest.TestCase):
    def test_worked_example(self):
        run = subprocess.run([sys.executable, "-B", str(SCRIPT), str(EXAMPLE)],
                             text=True, capture_output=True, check=False)
        self.assertEqual(run.returncode, 0, run.stderr)
        direct, assisted = json.loads(run.stdout)
        self.assertEqual((direct["attempts"], direct["known_accepted"],
                          direct["total_cost"], direct["cost_per_accepted"]),
                         (4, 3, "60", "20"))
        self.assertEqual((assisted["attempts"], assisted["known_accepted"],
                          assisted["total_cost"], assisted["cost_per_accepted"]),
                         (4, 2, "50", "25"))

    def test_retry_adds_cost_not_outcome(self):
        run = run_ledger(ledger())
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads(run.stdout)[0]
        self.assertEqual((result["attempts"], result["outcomes"], result["known_accepted"]),
                         (2, 1, 1))
        self.assertEqual((result["human_minutes"], result["human_cost"],
                          result["machine_cost"], result["total_cost"],
                          result["cost_per_accepted"]), ("5", "10", "3", "13", "13"))

    def test_zero_and_unknown_are_distinct(self):
        for status, state in [(False, "known"), (None, "unknown")]:
            with self.subTest(status=status):
                run = run_ledger(ledger(status))
                self.assertEqual(run.returncode, 0, run.stderr)
                result = json.loads(run.stdout)[0]
                self.assertEqual(result["acceptance"], state)
                self.assertEqual(result["known_accepted"], 0)
                self.assertIsNone(result["cost_per_accepted"])
                self.assertEqual(result["total_cost"], "13")

    def test_unknown_prevents_ratio_even_with_known_acceptance(self):
        data = ledger()
        data["workflows"][0]["outcomes"].append(
            {"id": "two", "accepted": None,
             "attempts": [{"human_minutes": 0, "machine_cost": 0}]})
        result = json.loads(run_ledger(data).stdout)[0]
        self.assertEqual(result["known_accepted"], 1)
        self.assertEqual(result["acceptance"], "unknown")
        self.assertIsNone(result["cost_per_accepted"])

    def test_invalid_ledgers_are_rejected(self):
        bad = []
        data = ledger()
        data["workflows"][0]["outcomes"].append(data["workflows"][0]["outcomes"][0])
        bad.append(data)
        for value in [-1, None, True, "1", float("inf")]:
            data = ledger()
            data["workflows"][0]["outcomes"][0]["attempts"][0]["machine_cost"] = value
            bad.append(data)
        data = ledger()
        data["workflows"][0]["outcomes"][0]["accepted"] = 1
        bad.append(data)
        data = ledger()
        data["workflows"][0]["outcomes"][0]["attempts"] = []
        bad.append(data)
        data = ledger()
        data["extra"] = 1
        bad.append(data)
        for data in bad:
            with self.subTest(data=data):
                run = run_ledger(data)
                self.assertNotEqual(run.returncode, 0)
                self.assertIn("error:", run.stderr)
                self.assertEqual(run.stdout, "")


if __name__ == "__main__":
    unittest.main()
