#!/usr/bin/env python3
"""Reuse directed subtree scores by residue class, before first-branch deletion."""
from array import array
import json

S = 2**37
CAP = 20


def stage(prev, mod):
    current = array("Q", [0]) * mod
    powers = [pow(2, e, mod) for e in range(1, CAP+1)]
    for t0 in (1, 2, 4, 5, 7, 8):
        factors = [(p, 2*e) for e,p in enumerate(powers, 1)
                   if (p*t0-1) % 9 in (3,6)]
        for t in range(t0, mod, 9):
            total = S
            for p,sh in factors:
                total += (9*prev[((p*t-1) % mod)//3]) >> sh
            current[t] = min(512*S, total)
    return current


def protected(prev, mod):
    best = (2**63, 0)
    for t0 in (1, 2, 4, 5, 7, 8):
        factors = [(pow(2,e,mod),2*e) for e in range(1,CAP+1)
                   if (pow(2,e,9)*t0-1) % 9 in (3,6)]
        for t in range(t0,mod,9):
            total, largest = S, 0
            for p,sh in factors:
                b = (9*prev[((p*t-1) % mod)//3]) >> sh
                total += b
                largest = max(largest,b)
            if (total-largest,t) < best:
                best = (total-largest,t)
    return best


def grouped(prev, m):
    scores = array("Q", [0])*m
    for t in range(1,len(prev)):
        if t % 3:
            j = t % m
            if not scores[j] or prev[t] < scores[j]:
                scores[j] = prev[t]
    return scores


def replay():
    base = array("Q", [0,S,S])
    for _ in range(7):
        base = stage(base, len(base)*3)
    result = []
    for m in (3,9,27,81,243):
        t = grouped(base,m)
        while len(t)*3 < 3**14:
            t = stage(t, len(t)*3)
        p,r = protected(t,3**14)
        result.append(dict(modulus=m,bottom_nonzero=[z for z in grouped(base,m) if z],
                           minimum=p,residue=r,gain=p-137805057776))
    return result


if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
