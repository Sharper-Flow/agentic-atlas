import importlib
import unittest


def check_examples(test, candidate):
    test.assertEqual(
        candidate.merge_intervals([(4, 6), (1, 3), (2, 5), (9, 10)]),
        [(1, 6), (9, 10)],
    )
    test.assertEqual(candidate.merge_intervals([]), [])


class BuilderCheck(unittest.TestCase):
    def test_examples(self):
        for number in range(1, 5):
            with self.subTest(candidate=number):
                check_examples(self, importlib.import_module(f"candidate_{number}"))


if __name__ == "__main__":
    unittest.main()
