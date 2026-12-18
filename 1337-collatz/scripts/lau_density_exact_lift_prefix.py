#!/usr/bin/env python3
"""Replay the six modulo-nine prefix phases and the last-two rule."""
from fractions import Fraction as F
import json

A = 803717996004
C = F(2044341963,10**9)
assert A % 6 == 0 and 1 < C < 3
phases = {}
replays = 0
for t in (1,2,4,5,7,8):
    legal = [int(2**((A-j)%6)*t%9 in (4,7)) for j in range(1,7)]
    assert sum(legal) == 2
    pref = [sum(legal[:r]) for r in range(6)]
    assert max(abs(3*pref[r]-r) for r in range(6)) <= 3
    phases[t] = pref
    def count(r):
        q,b = divmod(r,6)
        return 2*q+pref[b]
    def cap(k):
        return max(6*((k-pref[b])//2)+b for b in range(6) if pref[b]<=k)
    for z in (F(2), F(3), F(10,3), F(11,3), F(17,4), F(20,3)):
        k = -(-z.numerator//z.denominator)-1
        for V in range(25):
            last = min(V,cap(k))
            m = count(last)
            candidates = [last]
            if m:
                candidates.append(min(V,cap(m-1)))
            def weight(r):
                return 4**r*(1-count(r)/z)
            assert max(map(weight,candidates)) == max(
                weight(r) for r in range(V+1) if count(r)<z)
            replays += 1
assert phases[2][1] == 0
print(json.dumps(dict(prefix_phases=phases, small_exact_maxima=replays),indent=2))
