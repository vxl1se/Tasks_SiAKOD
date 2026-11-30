class Heap:
    def __init__(self, before=None):
        self.before = before if before is not None else (lambda a, b: a < b)
        self.a = []

    def size(self):
        return len(self.a)

    def peek(self):
        if not self.a:
            raise IndexError
        return self.a[0]

    def push(self, x):
        self.a.append(x)
        self._sift_up(len(self.a) - 1)

    def _sift_up(self, i):
        a = self.a
        while i > 0:
            p = (i - 1) // 2
            if self.before(a[i], a[p]):
                a[i], a[p] = a[p], a[i]
                i = p
            else:
                break

    def pop(self):
        if not self.a:
            raise IndexError("pop from empty heap")
        top = self.a[0]
        last = self.a.pop()
        if self.a:
            self.a[0] = last
            self._sift_down(0)
        return top

    def _sift_down(self, i):
        a = self.a
        n = len(a)
        while True:
            l = 2 * i + 1
            r = l + 1
            best = i
            if l < n and self.before(a[l], a[best]):
                best = l
            if r < n and self.before(a[r], a[best]):
                best = r
            if best == i:
                break
            a[i], a[best] = a[best], a[i]
            i = best

    def replace_top(self, x):
        # меняем вершину и один раз спускаем вниз, это быстрее чем pop + push
        if not self.a:
            raise IndexError("replace_top on empty heap")
        old = self.a[0]
        self.a[0] = x
        self._sift_down(0)
        return old

    def heapify(self, data):
        # строим кучу прямо в переданном списке (по месту), O(n)
        self.a = data
        for i in range(len(data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def to_list(self):
        return self.a