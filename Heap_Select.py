from heap import Heap


def heap_select(stream, k):
    if k <= 0:
        return []
    h = Heap(before=lambda a, b: a < b)

    for seq, (rid, cost) in enumerate(stream):
        item = (cost, -seq, rid)
        if h.size() < k:
            h.push(item)
        elif item > h.peek():
            h.replace_top(item)

    chosen = sorted(h.to_list(), reverse=True)
    return [t[2] for t in chosen]

def reference(stream, k):
    items = [(-cost, seq, rid) for seq, (rid, cost) in enumerate(stream)]
    items.sort()
    return [t[2] for t in items[:max(k, 0)]]