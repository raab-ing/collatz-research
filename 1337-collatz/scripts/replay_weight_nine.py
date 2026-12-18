"""Enumerate the fixed-binary-weight frontier for the shortcut Collatz map."""

import hashlib
import json


BLOCK = 12
CAP = 12_000
MAX_WEIGHT = 9


def step(n):
    return (3 * n + 1) >> 1 if n & 1 else n >> 1


def make_blocks():
    """Tabulate final affine maps and a lower bound throughout each block."""
    entries = []
    for residue in range(1 << BLOCK):
        remainder, coefficient = residue, 1 << BLOCK
        minimum = coefficient
        for _ in range(BLOCK):
            if remainder & 1:
                coefficient *= 3
            coefficient >>= 1
            remainder = step(remainder)
            minimum = min(minimum, coefficient)
        entries.append((minimum, coefficient, remainder))
    return entries


def first_descent(start, blocks):
    x = start
    mask = (1 << BLOCK) - 1
    for elapsed in range(0, CAP, BLOCK):
        quotient = x >> BLOCK
        minimum, coefficient, remainder = blocks[x & mask]
        if quotient * minimum >= start:
            x = quotient * coefficient + remainder
            continue
        for j in range(1, BLOCK + 1):
            x = step(x)
            if x < start:
                return elapsed + j
    return None


def enumerate_tree(first_time=first_descent, block_builder=make_blocks):
    """Enumerate high-bit extensions using a parity-prefix stopping rule."""
    blocks = block_builder()
    levels = {w: {"nodes": 0, "max_steps": 0, "least_maximizer": None,
                  "maximizers": 0, "max_start_bits": 0, "unresolved": []}
              for w in range(2, MAX_WEIGHT + 1)}
    digests = {w: hashlib.sha256() for w in levels}

    def visit(start, weight):
        record = levels[weight]
        record["nodes"] += 1
        record["max_start_bits"] = max(record["max_start_bits"], start.bit_length())
        time = first_time(start, blocks)
        digests[weight].update(f"{start:x}:{time}\n".encode("ascii"))
        if time is None:
            record["unresolved"].append(start)
            if weight < MAX_WEIGHT:
                raise RuntimeError(f"Unresolved parent at weight {weight}, start {start}")
            return
        if time > record["max_steps"]:
            record.update(max_steps=time, least_maximizer=start, maximizers=1)
        elif time == record["max_steps"]:
            record["least_maximizer"] = min(start, record["least_maximizer"])
            record["maximizers"] += 1
        if weight < MAX_WEIGHT:
            for bit in range(start.bit_length(), time):
                visit(start + (1 << bit), weight + 1)

    # The two steps from 1 have parities odd, even and slope 3/4. For both
    # supported rules this certifies lifts with next bit >= 2, leaving only 3.
    visit(3, 2)
    for w, data in levels.items():
        data["sha256"] = digests[w].hexdigest()
    return {"step_cap": CAP, "levels": levels}


if __name__ == "__main__":
    print(json.dumps(enumerate_tree(), indent=2))
