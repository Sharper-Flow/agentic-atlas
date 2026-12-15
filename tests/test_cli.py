"""CLI checks using an empty local collection."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.workdir = Path(self.temp.name)

    def cli(self, *args):
        env = os.environ.copy()
        env["PYTHONPATH"] = str(ROOT)
        return subprocess.run(
            [sys.executable, "-m", "atlas", *args],
            cwd=self.workdir, env=env, text=True, capture_output=True,
        )

    def test_init_is_idempotent_and_preserves_files(self):
        self.assertEqual(self.cli("init").returncode, 0)
        marker = self.workdir / "inbox" / "keep"
        marker.write_text("keep", encoding="utf-8")
        self.assertEqual(self.cli("init").returncode, 0)
        self.assertEqual(marker.read_text(encoding="utf-8"), "keep")
        self.assertTrue((self.workdir / "library").is_dir())
        self.assertFalse((self.workdir / ".atlas").exists())

    def test_empty_collection_check_and_list(self):
        self.assertEqual(self.cli("init").returncode, 0)
        self.assertEqual(self.cli("check").returncode, 0)
        result = self.cli("list", "--topic", "topic", "--limit", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [])

    def test_errors_do_not_create_local_state(self):
        for args in (("check",), ("list", "--limit", "0")):
            result = self.cli(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertTrue(result.stderr)
        self.assertFalse((self.workdir / ".atlas").exists())

    def test_list_filters_and_limits_ordered_records(self):
        self.assertEqual(self.cli("init").returncode, 0)
        library = self.workdir / "library"
        for ident, date, topics in (("a", "2023-01-01", '["x"]'),
                                    ("b", "2024-01-01", '["X"]'),
                                    ("c", "2025-01-01", '["y"]')):
            (library / f"{ident}.md").write_text(
                f'+++\nid = "{ident}"\ntitle = "t"\nsource = "{ident}"\n'
                f'kind = "k"\ndate = "{date}"\ntopics = {topics}\nrelated = []\n+++\n',
                encoding="utf-8",
            )
        result = self.cli("list", "--topic", "x", "--limit", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([item["id"] for item in json.loads(result.stdout)], ["b"])

    def test_batch_errors_are_reported_without_partial_listing(self):
        self.assertEqual(self.cli("init").returncode, 0)
        library = self.workdir / "library"
        def record(name, ident, source, related="[]"):
            (library / name).write_text(
                f'+++\nid = "{ident}"\ntitle = "t"\nsource = "{source}"\n'
                f'kind = "k"\ndate = ""\ntopics = []\nrelated = {related}\n+++\n',
                encoding="utf-8",
            )
        (library / "bad.md").write_text("bad", encoding="utf-8")
        record("a.md", "a", "s")
        record("b.md", "a", "s", '["missing"]')
        for command in ("check", "list"):
            with self.subTest(command=command):
                result = self.cli(command)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                for error in ("bad.md", "duplicate id", "duplicate source", "related ID 'missing'"):
                    self.assertIn(error, result.stderr)


if __name__ == "__main__":
    unittest.main()
