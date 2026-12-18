#!/usr/bin/env python3
"""Counted mergers with two expanding shortcut prefixes, through clock 36."""
import json

LIMIT = 36
P3 = [3**j for j in range(LIMIT + 1)]
P2 = [2**j for j in range(LIMIT + 1)]

# At each feasible clock and grade, bound the normalized affine spread exactly.
frontier = {}
for h in range(1, LIMIT + 1):
    for q in range(1, h + 1):
        d = P3[q]
        if d <= P2[h]:
            continue
        u = sum(P3[q-1-i] << min(h-q+i, (P3[i]-1).bit_length()-1 if i else 0)
                for i in range(q))
        width = u - (d - P2[q])
        for delta in range(4, width // d + 1, 4):
            frontier.setdefault(delta, set()).add((h, q))

report = []
for delta, endpoints in sorted(frontier.items()):
    possible = [set() for _ in P2]
    for j in range(LIMIT + 1):
        for h, q in endpoints:
            if h >= j:
                counts = range(max(0, q - (h-j)), min(j, q)+1)
                possible[j].update((a,b) for a in counts for b in counts)
    visits = [0]
    checked = {h: 0 for h, q in sorted(endpoints)}
    first = [None]

    def visit(j, k, x, y, a, b):
        if (a, b) not in possible[j]:
            return
        visits[0] += 1
        if a == b and (j, a) in endpoints:
            checked[j] += 1
            if x == y and (first[0] is None or j < first[0]["clock"]):
                first[0] = {"clock": j, "residue": k, "site": x, "odds": a}
        if j == LIMIT:
            return
        for bit in (0, 1):
            u, v = x + bit*P3[a], y + bit*P3[b]
            e, f = u%2, v%2
            if P3[a+e] > P2[j+1] and P3[b+f] > P2[j+1]:
                visit(j+1, k + bit*P2[j],
                      (3*u+1)//2 if e else u//2,
                      (3*v+1)//2 if f else v//2, a+e, b+f)

    visit(0, 0, 0, delta, 0, 0)
    report.append({"shift": delta, "eligible_clock_grades": sorted(endpoints),
                   "nodes": visits[0], "leaves_by_clock": checked, "first": first[0]})
print(json.dumps({"clock_cap": LIMIT, "searches": report}, indent=2))
