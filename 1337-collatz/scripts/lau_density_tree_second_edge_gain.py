#!/usr/bin/env python3
"""Replay the exact gain from the added second-edge exponents 25 through 30."""
import json

def retained_score(p):
    # Represent the root modulo 27 so integer division preserves the child mod 9.
    branches = []
    for e in range(1, 25):
        a = (1 << e) * p - 1
        if a % 9 not in (3, 6):
            continue
        child = a // 3
        branches.append(sum(
            81 * 4**(54-e-f) for f in range(25, 31)
            if ((1 << f)*child - 1) % 9 in (3, 6)
        ))
    return sum(branches) - max(branches)

rows = [(p, retained_score(p)) for p in range(1, 27) if p % 3]
p_min, score_min = min(rows, key=lambda row: row[1])
assert len(rows) == 18
assert (p_min, score_min) == (7, 385492355544708)
assert score_min - 69*81*4**18 == 1419200067204
print(json.dumps({"scale": "4^54", "scores": rows, "minimum": [p_min, score_min]}, separators=(",", ":")))
