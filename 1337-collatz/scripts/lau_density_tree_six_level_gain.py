#!/usr/bin/env python3
"""Replay a uniform widened-tree gain through six inverse levels."""
from functools import cache
import json


def run(depth, cap):
    @cache
    def scores(d, p):
        if d == 0:
            return 1, 0
        modulus = 3**(d + 1)
        all_score = 4**(cap * d)  # Count the root in the total only.
        new_score = 0
        for e in range(1, cap + 1):
            a = ((1 << e)*p - 1) % modulus
            if a % 9 in (3, 6):
                weight = 9*4**(cap - e)
                total, new = scores(d - 1, a // 3)
                all_score += weight*total
                new_score += weight*(total if e > 24 else new)
        return all_score, new_score

    modulus = 3**(depth + 1)
    rows = []
    for p in range(1, modulus):
        if p % 3 == 0:
            continue
        branches = []
        for e in range(1, 25):
            a = ((1 << e)*p - 1) % modulus
            if a % 9 in (3, 6):
                branches.append(9*4**(cap - e)*scores(depth - 1, a // 3)[1])
        rows.append((sum(branches) - max(branches), p))
    return min(rows), len(rows)


old, old_size = run(2, 30)
assert old == (385492355544708*4**6, 7) and old_size == 18
new, new_size = run(6, 36)
num = 33139764353533975587451135483207670986700060175149555010242314733010885176330128023398709196989276637505840480256
assert new == (num, 2059) and new_size == 1458
assert num > 14094*4**180 > 5*385492355544708*4**162//2
print(json.dumps({"minimum_residue": new[1], "numerator": str(num),
                  "denominator": "4^216", "unit_residues": new_size}, indent=2))
