#!/usr/bin/env python3
"""First descents for ten-one starts, partitioned by their lowest twelve bits."""
import argparse
import json

W, LOW, MIN, LIMIT = 10, 12, 6, 12000
M = (0, 2, 4, 7, 59, 137, 214, 365, 552, 634)
stats = {}
best = (0, 0)
calls = 0

def sigma(n):
    x = n
    for t in range(1, LIMIT + 1):
        x = (3*x+1)//2 if x & 1 else x//2
        if x < n:
            return t
    raise RuntimeError(("no descent at cap", n, LIMIT))

def visit(y, j, p, row):
    global best, calls
    s = sigma(y)
    calls += 1
    if j == W:
        row["terminal"] += 1
        row["maxTerminal"] = max(row["maxTerminal"], s)
        if s > best[0]:
            best = (s, y)
        return
    if s > M[j]:
        raise RuntimeError(("published cap exceeded", y, j, s))
    row["parents"] += 1
    row["zeroChild"] += p >= s
    row["prunedBound"] = max(row["prunedBound"], s)
    for k in range(p, s):
        visit(y+(1<<k), j+1, k+1, row)

ap = argparse.ArgumentParser(description=__doc__)
mode = ap.add_mutually_exclusive_group()
mode.add_argument("--exact-low", type=int, choices=range(2, 11))
mode.add_argument("--few-low-frontier", action="store_true")
arg = ap.parse_args()

if arg.few_low_frontier:
    # The only one-bit odd residue is 1; n > 1 and n == 1 (mod 4)
    # strictly descends at clock 2, even though the representative 1 does not.
    rows = []
    for i in range(3, 1<<LOW, 2):
        if i.bit_count() <= 4:
            t = sigma(i)
            if t > LOW:
                rows.append([i, i.bit_count(), t])
    print(json.dumps(rows))
    raise SystemExit

for i in range(1, 1<<LOW, 2):
    j = i.bit_count()
    wanted = MIN <= j <= W if arg.exact_low is None else j == arg.exact_low
    if wanted:
        row = stats.setdefault(j, dict(lowClasses=0, parents=0, terminal=0,
                                       zeroChild=0, prunedBound=0, maxTerminal=0))
        row["lowClasses"] += 1
        visit(i, j, LOW, row)

print(json.dumps(dict(c=stats, best=[best[0], str(best[1])], calls=calls),
                 sort_keys=True))
