"""Generate small inputs for the ten priority-queue tasks."""

import argparse
import json
import random
import sys


def dataset(variant, count, seed):
    rng = random.Random(seed)
    if variant == 1:
        ids = []
        for index in range(count):
            if index == 0:
                yield {"op": "TAKE"}
                continue
            action = rng.random()
            if not ids or action < 0.5:
                job_id = f"job-{len(ids)}"
                ids.append(job_id)
                yield {"op": "ADD", "id": job_id, "urgency": rng.randint(0, 3), "work": rng.randint(0, 100)}
            elif action < 0.75:
                # A previously extracted ID is also valid: CHANGE then does nothing.
                yield {"op": "CHANGE", "id": rng.choice(ids + ["missing"]), "urgency": rng.randint(0, 3), "work": rng.randint(0, 100)}
            else:
                yield {"op": "TAKE"}
    elif variant == 2:
        yield {"k": 5}
        for index in range(count):
            yield {"id": f"request-{index}", "cost": rng.randint(0, 100)}
    elif variant == 3:
        sources = [[] for _ in range(8)]
        for index in range(count):
            sources[rng.randrange(len(sources))].append({"id": f"record-{index}", "time": rng.randint(0, 100)})
        for source in sources:
            source.sort(key=lambda record: record["time"])
        yield {"sources": sources}
    elif variant == 4:
        for _ in range(count):
            yield rng.randint(0, 200)
    elif variant == 5:
        lag = 5
        yield {"lag": lag}
        latest = 0
        for index in range(count):
            time = rng.randint(max(0, latest - lag), latest + 3)
            latest = max(latest, time)
            yield {"id": f"event-{index}", "time": time}
    elif variant == 6:
        now = 0
        for index in range(count):
            action = rng.random()
            if index == 0 or action >= 0.75:
                now += rng.randint(0, 15) if index else 0
                yield {"op": "ADVANCE", "to": now}
            elif action < 0.55:
                yield {"op": "SET", "id": f"timer-{rng.randrange(6)}", "at": now + rng.randint(0, 30)}
            else:
                yield {"op": "CANCEL", "id": f"timer-{rng.randrange(6)}"}
    elif variant == 7:
        yield {"sizes": [rng.randint(0, 100) for _ in range(count)]}
    elif variant == 8:
        for index in range(count):
            start = rng.randint(0, 30)
            yield {"id": f"resource-{index}", "start": start, "end": start + rng.randint(1, 10)}
    elif variant == 9:
        for index in range(count):
            yield {
                "id": f"order-{index}",
                "side": rng.choice(["BUY", "SELL"]),
                "price": rng.randint(8, 12),
                "quantity": rng.randint(1, 10),
            }
    elif variant == 10:
        for index in range(count):
            yield {"id": f"export-{index}", "duration": rng.randint(1, 20), "deadline": rng.randint(0, 3 * count)}
    else:
        raise ValueError("variant must be between 1 and 10")


def nonnegative_int(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--variant", type=int, choices=range(1, 11), required=True)
    parser.add_argument("--count", type=nonnegative_int, default=200)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    for row in dataset(args.variant, args.count, args.seed):
        sys.stdout.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
