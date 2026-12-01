import random
import unittest
from sorts import ALGORITHMS


class SortTests(unittest.TestCase):
    def test_all_algorithms(self):
        for name, fn in ALGORITHMS.items():
            with self.subTest(name=name):
                self.assertEqual(fn([]), [])
                self.assertEqual(fn([1]), [1])
                self.assertEqual(fn([2, 2, 1, 1]), [1, 1, 2, 2])
                for _ in range(100):
                    a = [random.randint(-100, 100) for _ in range(random.randint(0, 60))]
                    self.assertEqual(fn(a), sorted(a))

    def test_input_not_modified(self):
        for name, fn in ALGORITHMS.items():
            a = [3, 1, 2]
            fn(a)
            self.assertEqual(a, [3, 1, 2], name)

    def test_lecture_examples(self):
        self.assertEqual(ALGORITHMS["merge"]([6, 5, 3, 1, 8, 7, 2, 4]), [1, 2, 3, 4, 5, 6, 7, 8])
        self.assertEqual(ALGORITHMS["quick (random pivot)"]([2, 8, 7, 1, 3, 5, 6, 4]), [1, 2, 3, 4, 5, 6, 7, 8])

    def test_last_pivot_on_sorted_input(self):
        a = list(range(500))
        self.assertEqual(ALGORITHMS["quick (last pivot)"](a), a)

    def test_duplicates(self):
        a = [5] * 50 + [1] * 50
        for fn in ALGORITHMS.values():
            self.assertEqual(fn(a), sorted(a))


if __name__ == "__main__":
    unittest.main()
