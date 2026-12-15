import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/collection_integrity.py"


class CollectionIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "library").mkdir()
        (self.root / "topics").mkdir()
        (self.root / "TOPICS.md").write_text(
            "# Map\n\n`context` — [Guide](topics/context.md)\n"
        )
        (self.root / "topics/context.md").write_text(
            "# Guide\n\n[Record](../library/a.md#claim)\n"
        )
        self.record("a", "one", "citation one")

    def record(self, name, identifier, source, topics='["context"]', related="[]"):
        (self.root / f"library/{name}.md").write_text(
            f'+++\nid = "{identifier}"\nsource = "{source}"\n'
            f"topics = {topics}\nrelated = {related}\n+++\n# Record\n"
        )

    def run_check(self):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--root", str(self.root)],
            text=True, capture_output=True, check=False,
        )

    def test_valid_collection(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0 errors, 0 advisories", result.stdout)

    def test_duplicate_ids_and_citations(self):
        self.record("b", "one", "citation one")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate id", result.stderr)
        self.assertIn("duplicate source", result.stderr)
        self.assertIn("library/a.md", result.stderr)
        self.assertIn("library/b.md", result.stderr)

    def test_unknown_references(self):
        self.record("a", "one", "citation one", '["missing"]', '["absent"]')
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unknown related ID 'absent'", result.stderr)
        self.assertIn("unknown topic slug 'missing'", result.stderr)

    def test_invalid_toml_and_array_types(self):
        self.record("a", "one", "citation one", "3")
        (self.root / "library/b.md").write_text("+++\nid = [\n+++\n")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("topics must be an array of strings", result.stderr)
        self.assertIn("invalid TOML metadata", result.stderr)

    def test_metadata_fences_allow_trailing_whitespace(self):
        (self.root / "library/a.md").write_text(
            '+++ \nid = "one"\nsource = "citation one"\n'
            'topics = ["context"]\nrelated = []\n+++\t\n# Record\n'
        )
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_guide_coverage_is_advisory_and_ignores_code(self):
        (self.root / "topics/context.md").write_text(
            "```\n[Record](../library/a.md)\n```\n"
        )
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("advisory:", result.stderr)
        self.assertIn("topics/context.md has no direct link", result.stderr)

    def test_reference_style_link_counts(self):
        (self.root / "topics/context.md").write_text(
            "[Record][source]\n\n[source]: ../library/a.md#claim\n"
        )
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0 advisories", result.stdout)


if __name__ == "__main__":
    unittest.main()
