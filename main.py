import json
import sys
from Heap_Select import heap_select


def read_stream(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            # типы задаём явно; если cost дробный - заменить int на float
            yield int(obj["id"]), int(obj["cost"])


if __name__ == "__main__":
    k = int(sys.argv[1])
    path = sys.argv[2]
    print(json.dumps(heap_select(read_stream(path), k)))