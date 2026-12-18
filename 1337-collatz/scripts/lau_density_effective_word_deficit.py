#!/usr/bin/env python3
"""Replay the effective-deficit charge and its small target witness."""
from fractions import Fraction as F
import json

def lo_log(x):
    z=(x-1)/(x+1)
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(12))

lam=F(67,40)
ln2,ln3=lo_log(F(2)),lo_log(F(3))
assert lam*ln2>1 and lam*(ln2+ln3)>3
assert (F(693148,10**6)+F(1,120000))*F(347606,10**5)<3

t=866
word=[1,2,2,1,1]
x=t
children=[]
for e in word:
    x,b=divmod(2**e*x-1,3)
    assert b==0 and x>0 and x%2 and x%3
    children.append(x)
h=2*len(word)-sum(word)
E=sum(F(1,3*x) for x in children)
H=h+lam*max(F(0),E-F(h,120000))
assert x<=t<x*x and E>F(h,120000) and 3<H<4
p=t
steps=0
while p!=1 and steps<1000:
    p=3*p+1 if p%2 else p//2
    steps+=1
assert p==1 and t not in (1,2,4)
print(json.dumps(dict(target=t,word=word,children=children,deficit=h,
                      rational_error=str(E),effective_deficit=str(H),
                      ordinary_steps_to_one=steps),indent=2))
