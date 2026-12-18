#!/usr/bin/env python3
"""Project the zero ternary phase until a new witness or an unresolved negative cut."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

def step(x):
    return (3*x+1)//2 if x&1 else x//2

def prefix(u, a):
    q = B = 0
    for j in range(a):
        if u&1:
            q += 1
            B = 3*B+(1<<j)
        u = step(u)
    return q, B

def screen(a, q, B):
    powers = [3**r for r in range(a+16)]
    A = powers[q]
    # Any nonnegative integer terminal seed is at most floor(B/A).
    # Repeated nonnegative cycles cannot improve slope or odd count.
    hits = {}
    for z in range(B//A+1):
        seen = set()
        x, b, r = z, 0, 0
        while x not in seen:
            seen.add(x)
            hits.setdefault(x, []).append((b,r,z))
            b,r = b+1,r+(x&1)
            x = step(x)

    needed = None
    negative = 0
    todo = [(B,a,0)]
    while todo:
        c,k,r = todo.pop()
        b = a-k
        if c < 0 and not k:
            negative += 1
        choices = [(0,0,c)] if k else hits.get(c, [])
        for t,s,z in choices:
            num,den=A<<(b+t),powers[r+s]<<a
            if num<den or (num==den and z<0):
                e = max(0,r+s-q)
                needed = e if needed is None else min(needed,e)
        if k:
            h = 1<<(k-1)
            todo.append((c,k-1,r))
            if (c-h)%3==0:
                todo.append(((c-h)//3,k-1,r+1))
    return needed, negative

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=21, choices=range(13,23))
    args = parser.parse_args()
    source = Path("results/weight-twelve-shallow-ternary-excess7.json")
    active = json.loads(source.read_text())["roots"]
    layers = []
    for a in range(13,args.depth+1):
        counts = Counter()
        live, shadows, anomalous = [],[],[]
        for v in active:
            for u in (v,v+(1<<(a-1))):
                q,B = prefix(u,a)
                if 3**q<1<<a:
                    counts["direct"] += 1
                    continue
                e, neg = screen(a,q,B)
                if neg:
                    one_odd = (2*B-(1<<a)) % 3 == 0 and (1<<a)>2*3**(q-1)
                    shadows.append(dict(root=u,odd=q,offset=B,negative_paths=neg,
                                        one_odd_dominates=one_odd,min_checked_excess=e))
                if e==0:
                    counts["dyadic_merger"] += 1
                elif neg or e is not None:
                    anomalous.append([u,e,neg])
                else:
                    live.append(u)
        layers.append(dict(clock=a,counts=dict(counts),retained=len(live),
                           negative_projections=sorted(shadows,key=lambda x:x["root"]),
                           unresolved_or_extra=sorted(anomalous)))
        if anomalous:
            break
        active=live
    print(json.dumps(dict(layers=layers),sort_keys=True))

if __name__ == "__main__":
    main()
