# test_select.py
import random
import unittest
from Heap_Select import heap_select, reference


class TestSelect(unittest.TestCase):
    def test_k_zero(self):
        self.assertEqual(heap_select([(1, 10), (2, 20)], 0), [])

    def test_k_one(self):
        self.assertEqual(heap_select([(1, 10), (2, 20), (3, 5)], 1), [2])

    def test_k_bigger_than_n(self):
        data = [(1, 10), (2, 30), (3, 20)]
        self.assertEqual(heap_select(data, 100), [2, 3, 1])

    def test_empty_stream(self):
        self.assertEqual(heap_select([], 5), [])

    def test_equal_costs_earlier_first(self):
        data = [(1, 5), (2, 5), (3, 5), (4, 5)]
        self.assertEqual(heap_select(data, 2), [1, 2])
        self.assertEqual(heap_select(data, 4), [1, 2, 3, 4])

    def test_equal_costs_mixed(self):
        data = [(1, 5), (2, 9), (3, 5), (4, 9), (5, 1)]
        self.assertEqual(heap_select(data, 3), [2, 4, 1])

    def test_random_vs_reference(self):
        rnd = random.Random(1)
        for _ in range(300):
            n = rnd.randint(0, 60)
            data = [(i, rnd.randint(0, 5)) for i in range(n)]  # много равных
            k = rnd.randint(0, 70)
            self.assertEqual(heap_select(data, k), reference(data, k))


if __name__ == "__main__":
    unittest.main()