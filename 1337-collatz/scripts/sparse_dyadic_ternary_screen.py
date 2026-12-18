#!/usr/bin/env python3
"""Exact capped inverse screen on the 33 depth-12 low-weight dyadic roots."""
import argparse
from collections import Counter
from fractions import Fraction
import json

D = 12
F = 1 << 71

def step(x):
    return (3*x+1)//2 if x&1 else x//2

def first(n, excess):
    powers = [3**i for i in range(D+excess+1)]
    x=q=0
    x=n
    for a in range(D+1):
        if x<n:
            return a, "drop"
        limit = a + (powers[excess].bit_length()-1)
        todo = [(x,0,0)]
        while todo:
            y,b,r = todo.pop()
            A = (1<<b)*powers[max(q-r,0)]
            B = (1<<a)*powers[max(r-q,0)]
            if y<n and A<=B:
                return a, "merger"
            k=min(limit-b,q+excess-r)
            # Odd reverse steps multiply slope and shifted height by 2/3;
            # even steps cannot reduce either quantity.
            if b==limit or (A<<k)>B*powers[k] or ((y+1)<<k)>n*powers[k]:
                continue
            todo.append((2*y,b+1,r))
            if r<q+excess and y%3==2:
                todo.append(((2*y-1)//3,b+1,r+1))
        if a<D:
            q+=x&1
            x=step(x)
    return None,"open"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--max-excess",type=int,choices=range(8),default=6)
    args=p.parse_args()
    roots=[u for u in range(1,1<<D,2) if u.bit_count()<=6 and first(F+u,0)[0] is None]
    reports=[]
    rho=max([Fraction(3**k,1<<j) for j in range(1,D+1) for k in range(D+1)
             if 3**k<1<<j]+[Fraction(1<<((3**k).bit_length()-1),3**k)
                             for k in range(1,args.max_excess+1)])
    for e in range(args.max_excess+1):
        clocks=Counter()
        by_root={}
        for u in roots:
            fresh=[]
            for c in range(3**e):
                n=F+u+(c<<D)
                a,typ=first(n,e)
                clocks[str(a) if a is not None else typ]+=1
                if a is not None and a>0:fresh.append(n%3**e)
            by_root[u]=sorted(fresh)
        profiles=sorted({tuple(v) for v in by_root.values()})
        reports.append(dict(excess=e,cells=len(roots)*3**e,first_clocks=dict(clocks),
                            positive_clock_residue_profiles=[list(t) for t in profiles]))
    print(json.dumps(dict(depth=D,floor=F,rho=[rho.numerator,rho.denominator],roots=roots,reports=reports),
                     separators=(",",":"),sort_keys=True))

if __name__=="__main__":
    main()
