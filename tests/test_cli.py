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
        self.assertTrue((self.workdir / ".atlas").is_dir())

    def test_empty_collection_check_index_list_and_search(self):
        self.assertEqual(self.cli("init").returncode, 0)
        self.assertEqual(self.cli("check").returncode, 0)
        self.assertEqual(self.cli("index").returncode, 0)
        self.assertTrue((self.workdir / ".atlas" / "index.sqlite3").is_file())
        for args in (("list", "--topic", "topic", "--limit", "1"),
                     ("search", "query", "--topic", "topic", "--limit", "1")):
            result = self.cli(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), [])

    def test_errors_do_not_create_an_index(self):
        for args in (("check",), ("index",), ("search", "query"),
                     ("search", " ",), ("list", "--limit", "0")):
            result = self.cli(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertTrue(result.stderr)
        self.assertFalse((self.workdir / ".atlas").exists())


if __name__ == "__main__":
    unittest.main()
