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