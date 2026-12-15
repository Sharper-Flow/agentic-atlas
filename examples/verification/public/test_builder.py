import importlib
import unittest


class BuilderCheck(unittest.TestCase):
    def test_examples(self):
        for number in range(1, 5):
            with self.subTest(candidate=number):
                candidate = importlib.import_module(f"candidate_{number}")
                self.assertEqual(
                    candidate.merge_intervals([(4, 6), (1, 3), (2, 5), (9, 10)]),
                    [(1, 6), (9, 10)],
                )
                self.assertEqual(candidate.merge_intervals([]), [])


if __name__ == "__main__":
    unittest.main()
