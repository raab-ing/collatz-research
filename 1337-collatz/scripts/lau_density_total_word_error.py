#!/usr/bin/env python3
"""Verify the rational deficit margins and a newly admitted short word."""
from fractions import Fraction as F
import json

Q = 120000
assert F(693148,10**6)+F(1,Q) < F(694,1000)
assert F(694,1000)*F(347606,10**5) < 3
margins = []
for q,C,C0,lower in [(1,170,F("169.8074"),F(19)),
                      (3,439,F("438.9456"),F(1,10**6))]:
    s = (F(8259,50)*F(693147,10**6)*(C-C0-F(1,10**6))
         +F(q-1,2)-q*F(347606,10**5)*(F(693148,10**6)+F(1,Q))
         -C0*F(694,1000)*F(1,2**110))
    assert s > lower
    margins.append(s*10**9//1)

t = 124796
word = (1,2,2,1,1)
states = []
p = t
for e in word:
    p, rem = divmod(2**e*p-1,3)
    assert rem == 0 and p % 2 and p % 3 and p > 0
    states.append(p)
h = 2*len(word)-sum(word)
assert p <= t < p*p and t < 2**22 and min(states) < Q
assert sum(F(1,3*x) for x in states) <= F(h,Q)
x = t
for step in range(1,88):
    assert x != 1
    x = 3*x+1 if x % 2 else x//2
assert x == 1
print(json.dumps(dict(Q=Q,surplus_floor_1e9=margins,target=t,
                      labels=word,children=states,deficit=h,
                      ordinary_steps_to_one=step),indent=2))
