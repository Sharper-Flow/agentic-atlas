import tempfile
import unittest
from pathlib import Path

from atlas.records import load_records


def write(root, name, ident="a", source="s", date="", topics='[]', related='[]'):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f'+++\nid = "{ident}"\ntitle = "t"\nsource = "{source}"\n'
        f'kind = "k"\ndate = "{date}"\ntopics = {topics}\nrelated = {related}\n+++\nbody\n',
        encoding="utf-8",
    )
    return path


class RecordsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_empty_and_missing_roots(self):
        self.assertEqual(load_records(self.root), [])
        with self.assertRaisesRegex(ValueError, "collection root must be an existing non-symlink directory"):
            load_records(self.root / "missing")

    def test_markdown_extensions_are_case_insensitive(self):
        write(self.root, "a.MD", "a", "s1")
        write(self.root, "sub/b.Md", "b", "s2")
        self.assertEqual([r.path for r in load_records(self.root)], ["a.MD", "sub/b.Md"])
        (self.root / "sub/b.Md").write_text("invalid", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, r"b\.Md.*frontmatter"):
            load_records(self.root)

    def test_utf8_bom_before_frontmatter(self):
        path = write(self.root, "a.md")
        path.write_bytes(b"\xef\xbb\xbf" + path.read_bytes())
        self.assertEqual(load_records(self.root)[0].body, "body\n")
        path.write_text("\ufeffinvalid", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "opening .*frontmatter delimiter"):
            load_records(self.root)

    def test_order_fields_and_relative_paths(self):
        write(self.root, "sub/b.md", "b", "s2", "2024-01-01", '["x", "y"]', '["a"]')
        write(self.root, "a.md", "a", "s1", "2024-01-01")
        write(self.root, "c.md", "c", "s3")
        write(self.root, "d.md", "d", "s4", "2025-01-01")
        records = load_records(self.root)
        self.assertEqual([r.id for r in records], ["d", "a", "b", "c"])
        self.assertEqual(records[2].path, "sub/b.md")
        self.assertEqual(records[2].topics, ("x", "y"))
        self.assertEqual(records[2].related, ("a",))
        self.assertEqual(records[2].body, "body\n")

    def test_duplicate_id_and_source(self):
        write(self.root, "a.md")
        for ident, source, field in [("a", "other", "id"), ("b", "s", "source")]:
            with self.subTest(field=field):
                write(self.root, "b.md", ident, source)
                with self.assertRaisesRegex(ValueError, f"b.md.*duplicate {field}"):
                    load_records(self.root)

    def test_invalid_metadata_and_dangling_reference(self):
        for kwargs, message in [
            ({"date": "2024-02-30"}, "date"),
            ({"topics": '[1]'}, "topics"),
            ({"related": '["absent"]'}, "related ID"),
        ]:
            with self.subTest(message=message):
                write(self.root, "a.md", **kwargs)
                with self.assertRaisesRegex(ValueError, f"a.md.*{message}"):
                    load_records(self.root)
        (self.root / "a.md").write_text("not frontmatter", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "a.md.*frontmatter"):
            load_records(self.root)

    def test_blank_required_field_is_invalid(self):
        write(self.root, "a.md", ident="")
        with self.assertRaisesRegex(ValueError, "id must be a nonempty string"):
            load_records(self.root)

    def test_ignores_unrelated_files_and_symlinks(self):
        write(self.root, "a.md")
        (self.root / "other.txt").write_text("not a record", encoding="utf-8")
        (self.root / "linked.md").symlink_to(self.root / "a.md")
        (self.root / "linked.MD").symlink_to(self.root / "a.md")
        with tempfile.TemporaryDirectory() as outside:
            write(Path(outside), "b.md", "b", "s2")
            (self.root / "linked-dir").symlink_to(outside, target_is_directory=True)
            self.assertEqual([r.id for r in load_records(self.root)], ["a"])
        with self.assertRaises(ValueError):
            load_records(self.root / "linked-dir")


if __name__ == "__main__":
    unittest.main()
