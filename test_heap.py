import random
import unittest
from heap import Heap


class TestHeap(unittest.TestCase):
    def test_min_heap(self):
        h = Heap()
        data = [random.randint(-100, 100) for _ in range(200)]
        for x in data:
            h.push(x)
        self.assertEqual(h.size(), 200)
        res = [h.pop() for _ in range(200)]
        self.assertEqual(res, sorted(data))

    def test_max_heap(self):
        h = Heap(before=lambda a, b: a > b)
        data = [random.randint(-100, 100) for _ in range(200)]
        for x in data:
            h.push(x)
        res = [h.pop() for _ in range(200)]
        self.assertEqual(res, sorted(data, reverse=True))

    def test_peek_does_not_remove(self):
        h = Heap()
        h.push(5)
        h.push(3)
        self.assertEqual(h.peek(), 3)
        self.assertEqual(h.size(), 2)

    def test_empty(self):
        h = Heap()
        with self.assertRaises(IndexError):
            h.pop()
        with self.assertRaises(IndexError):
            h.peek()
        with self.assertRaises(IndexError):
            h.replace_top(1)

    def test_replace_top(self):
        h = Heap()
        for x in [1, 5, 3, 8]:
            h.push(x)
        old = h.replace_top(10)
        self.assertEqual(old, 1)
        res = [h.pop() for _ in range(4)]
        self.assertEqual(res, [3, 5, 8, 10])

    def test_heapify(self):
        data = [random.randint(0, 1000) for _ in range(500)]
        arr = data[:]
        h = Heap()
        h.heapify(arr)
        self.assertIs(h.to_list(), arr)  # именно по месту
        res = [h.pop() for _ in range(500)]
        self.assertEqual(res, sorted(data))

    def test_heapify_empty_and_one(self):
        h = Heap()
        h.heapify([])
        self.assertEqual(h.size(), 0)
        h.heapify([7])
        self.assertEqual(h.peek(), 7)


if __name__ == "__main__":
    unittest.main()