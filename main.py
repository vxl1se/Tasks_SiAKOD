import json
import sys
from Heap_Select import heap_select


def read_input(path):
    f = open(path, encoding="utf-8")
    k = int(json.loads(f.readline())["k"])

    def stream():
        with f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                yield str(obj["id"]), int(obj["cost"])

    return k, stream()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "v02_input.jsonl"
    k, stream = read_input(path)
    print(json.dumps(heap_select(stream, k)))