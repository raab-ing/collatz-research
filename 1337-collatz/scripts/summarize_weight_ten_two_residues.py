#!/usr/bin/env python3
"""Check and summarize the sorted exact shard output for residues 27 and 71."""
import json
import sys

def descent(n):
    x, q = n, 0
    for t in range(1, 12001):
        q += x & 1
        x = (3*x+1)//2 if x & 1 else x//2
        if x < n:
            return t, q
    raise RuntimeError(("No descent at cap", n))

rows = [list(map(int, line.split())) for line in sys.stdin if line.strip()]
roots = (27, 71)
expected = [(r,p) for r in roots for p in range(12,descent(r)[0])]
if [tuple(row[:2]) for row in rows] != expected:
    raise RuntimeError("Missing, duplicated, or unordered shards")
summaries = {}
for r in roots:
    block = [row for row in rows if row[0] == r]
    maxima = max(row[6] for row in block)
    best = min(row[8] for row in block if row[6] == maxima)
    for row in block:
        _, p, _, c, _, _, t, ties, n = row
        if not c:
            if t or ties or n:
                raise RuntimeError(("Unexpected extremizer for empty shard",r,p))
            continue
        if n.bit_count()!=10 or n%(1<<p)!=r or not (n>>p)&1 or descent(n)[0]!=t:
            raise RuntimeError(("Bad extremizer",r,p,n))
    summaries[r] = dict(prefixes_including_root=1+sum(row[2] for row in block),
        terminals=sum(row[3] for row in block),
        maximum_prefix_descent=max(descent(r)[0],*(row[5] for row in block)),
        maximum_terminal_descent=maxima,
        number_attaining_on_terminals=sum(row[7] for row in block if row[6]==maxima),
        least_attainer=str(best), least_attainer_odd_departures=descent(best)[1],
        least_attainer_set_bits=[j for j in range(best.bit_length()) if best>>j&1])
print(json.dumps(summaries,indent=2,sort_keys=True))
