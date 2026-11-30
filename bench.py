# bench.py
import json
import random
import time
import tracemalloc
from Heap_Select import heap_select, reference
from main import read_stream


def make_file(path, n, seed=42):
    rnd = random.Random(seed)
    with open(path, "w", encoding="utf-8") as f:
        for i in range(n):
            f.write(json.dumps({"id": i, "cost": rnd.randint(1, 10**6)}) + "\n")


def measure(func, path, k):
    tracemalloc.start()
    t = time.perf_counter()
    res = func(read_stream(path), k)
    dt = time.perf_counter() - t
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, dt, peak / 1024


if __name__ == "__main__":
    k = 100
    print(f"k = {k}")
    print(f"{'n':>9} | {'метод':<10} | {'время, с':>9} | {'пик памяти, КБ':>14}")
    for n in (10_000, 100_000, 1_000_000):
        path = f"bench_{n}.jsonl"
        make_file(path, n)
        r1, t1, m1 = measure(heap_select, path, k)
        r2, t2, m2 = measure(reference, path, k)
        assert r1 == r2
        print(f"{n:>9} | {'куча':<10} | {t1:>9.3f} | {m1:>14.1f}")
        print(f"{n:>9} | {'эталон':<10} | {t2:>9.3f} | {m2:>14.1f}")