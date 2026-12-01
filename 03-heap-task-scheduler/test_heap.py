import random
import unittest
from heap import MaxHeap, heap_sort
from scheduler import HeapScheduler


class HeapTests(unittest.TestCase):
    def test_extract_order(self):
        h = MaxHeap()
        for x in [3, 9, 5, 7]:
            h.insert(x)
        self.assertEqual([h.extract_max() for _ in range(4)], [9, 7, 5, 3])

    def test_build_from_list(self):
        h = MaxHeap([4, 1, 3, 2, 16, 9, 10, 14, 8, 7])
        self.assertEqual(h.peek(), 16)

    def test_empty(self):
        with self.assertRaises(IndexError):
            MaxHeap().extract_max()

    def test_heap_sort(self):
        self.assertEqual(heap_sort([5, 3, 8, 1, 9, 2, 7]), [1, 2, 3, 5, 7, 8, 9])
        for _ in range(200):
            a = [random.randint(-30, 30) for _ in range(random.randint(0, 50))]
            self.assertEqual(heap_sort(a), sorted(a))

    def test_scheduler_lecture_example(self):
        s = HeapScheduler()
        for name, p in [("A", 3), ("B", 9), ("C", 5), ("D", 7)]:
            s.add(name, p)
        self.assertEqual([s.run_next().name for _ in range(4)], ["B", "D", "C", "A"])

    def test_scheduler_ties_are_first_come_first_served(self):
        s = HeapScheduler()
        for name in "XYZ":
            s.add(name, 5)
        self.assertEqual([s.run_next().name for _ in range(3)], ["X", "Y", "Z"])


if __name__ == "__main__":
    unittest.main()
