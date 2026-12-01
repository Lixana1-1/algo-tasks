import random
import unittest
from insertion_sort import insertion_sort


class InsertionSortTests(unittest.TestCase):
    def test_empty_and_single(self):
        self.assertEqual(insertion_sort([])[0], [])
        self.assertEqual(insertion_sort([5])[0], [5])

    def test_matches_sorted(self):
        for _ in range(200):
            a = [random.randint(-50, 50) for _ in range(random.randint(0, 40))]
            self.assertEqual(insertion_sort(a)[0], sorted(a))

    def test_reverse_counts(self):
        _, c, s = insertion_sort([4, 3, 2, 1])
        self.assertEqual((c, s), (6, 6))

    def test_sorted_counts(self):
        _, c, s = insertion_sort([1, 2, 3, 4])
        self.assertEqual((c, s), (3, 0))

    def test_input_not_modified(self):
        a = [3, 1, 2]
        insertion_sort(a)
        self.assertEqual(a, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
