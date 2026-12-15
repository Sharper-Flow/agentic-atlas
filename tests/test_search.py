import tempfile
import unittest
from pathlib import Path

from atlas.search import IndexError, build_index, search


class IndexInterfaceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.index = Path(self.directory.name) / ".atlas" / "index.sqlite3"

    def test_empty_collection_can_be_built_and_searched(self):
        self.assertEqual(build_index([], self.index), 0)
        self.assertEqual(search(self.index, "x"), [])
        self.assertEqual(build_index([], self.index), 0)

    def test_missing_index_explains_how_to_recover(self):
        with self.assertRaisesRegex(IndexError, "build the index"):
            search(self.index, "x")

    def test_invalid_query_arguments_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Query"):
            search(self.index, " ")
        with self.assertRaisesRegex(ValueError, "top_k"):
            search(self.index, "x", top_k=0)

    def test_invalid_index_explains_how_to_recover(self):
        self.index.parent.mkdir()
        self.index.write_bytes(b"not a database")
        with self.assertRaisesRegex(IndexError, "rebuild"):
            search(self.index, "x")


if __name__ == "__main__":
    unittest.main()
