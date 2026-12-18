#!/usr/bin/env python3
"""Crossing schedules for two-rise shadows, and one mixed witness."""
import json

def schedules(k):
    f = 3**k - 2**(k+1)
    cutoff = (f+3).bit_length()-1
    paths = []
    nodes = 0

    def search(d, j, tail):
        nonlocal nodes
        nodes += 1
        if j < 2:
            return
        p, rem = divmod(d-(1 << j), 3)
        if not rem:
            if p == -1:
                paths.append((j,)+tail)
            elif p > 0:
                search(p, j-1, (j,)+tail)
        search(d, j-1, tail)

    search(f, cutoff, ())
    return dict(second_rise=k, last_odd_index_cap=cutoff, nodes=nodes,
                crossing_and_later_odd_indices=sorted(paths))

def path(n, h):
    w = ""
    q = 0
    min_t, min_q = 0, 0
    z = n
    for t in range(1, h+1):
        e = z % 2
        w += "OE"[1-e]
        q += e
        z = (3*z+1)//2 if e else z//2
        if t == 1 or (3**q << min_t) < (3**min_q << t):
            min_t, min_q = t, q
    return dict(start=n, clock=h, endpoint=z, word=w, odds=q,
                minimum_positive_prefix=[min_t,min_q])

n = 10862032111
m = 64*(8*n+7)//729 - 1
print(json.dumps(dict(shadows=[schedules(k) for k in range(2,13)],
                      formal_example=path(n,24),
                      meeting=[path(n,23),path(m,32)]), indent=2))
