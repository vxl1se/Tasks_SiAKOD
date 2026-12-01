import json
import sys
from Heap_Select import heap_select
from main import read_input

inp = sys.argv[1] if len(sys.argv) > 1 else "v02.input.jsonl"
exp = sys.argv[2] if len(sys.argv) > 2 else "v02.expected.jsonl"

k, stream = read_input(inp)
got = heap_select(stream, k)

with open(exp, encoding="utf-8") as f:
    expected = json.loads(f.readline())

print("совпало" if got == expected else "НЕ совпало")
print("у нас:   ", got)
print("ожидали: ", expected)