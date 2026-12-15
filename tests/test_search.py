import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from atlas.search import SearchIndexError, build_index, search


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
        with self.assertRaisesRegex(SearchIndexError, "build the index"):
            search(self.index, "x")

    def test_invalid_query_arguments_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Query"):
            search(self.index, " ")
        with self.assertRaisesRegex(ValueError, "top_k"):
            search(self.index, "x", top_k=0)

    def test_invalid_index_explains_how_to_recover(self):
        self.index.parent.mkdir()
        self.index.write_bytes(b"not a database")
        with self.assertRaisesRegex(SearchIndexError, "rebuild"):
            search(self.index, "x")
        with self.assertRaisesRegex(SearchIndexError, "rebuild"):
            build_index([], self.index)

    def test_malformed_record_is_rejected_without_replacing_the_index(self):
        build_index([], self.index)
        record = SimpleNamespace(id="a", title="t", source="s", kind="k", date="d",
                                 topics="t", related=(), body="b", path="p")
        with self.assertRaisesRegex(ValueError, "topics"):
            build_index([record], self.index)
        self.assertEqual(search(self.index, "x"), [])


if __name__ == "__main__":
    unittest.main()
