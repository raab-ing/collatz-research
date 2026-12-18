#!/usr/bin/env python3
"""Look for a first hit of 1 with expanding prefixes under (3x-1)/2."""
import json

LIMIT, CAP = 50_000, 200

def step(x):
    return (3*x-1)//2 if x%2 else x//2

first_hit, capped, latest_seeds = [], [], []
crossed, latest = 0, 0
for w in range(2, LIMIT+1):
    x, a, b = w, 1, 1
    for j in range(1, CAP+1):
        if x % 2:
            a *= 3
        b *= 2
        x = step(x)
        if a < b:
            crossed += 1
            if j > latest:
                latest, latest_seeds = j, [w]
            elif j == latest:
                latest_seeds.append(w)
            break
        if x == 1:
            first_hit.append([w,j])
            break
    else:
        capped.append(w)

cycles, unresolved = {}, []
for w in capped:
    x, trace = w, [w]
    for j in range(1, CAP+1):
        x = step(x)
        if x == w:
            cycles[w] = trace
            break
        if x == 1 or x in trace:
            unresolved.append(w)
            break
        trace.append(x)
    else:
        unresolved.append(w)

print(json.dumps(dict(seed_interval=[2,LIMIT], shortcut_cap=CAP,
                      coefficient_crossings=crossed,
                      latest_crossing_clock=latest, latest_crossing_seeds=latest_seeds,
                      expanding_first_hits=first_hit, capped_seeds=capped,
                      cycles=cycles, unresolved_after_cycle_check=unresolved), indent=2))
