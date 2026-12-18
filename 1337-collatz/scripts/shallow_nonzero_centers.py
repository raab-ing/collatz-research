#!/usr/bin/env python3
"""Exact first-12 classification at small fixed ternary centers, without a reverse clock cap."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path

def step(x):
    return (3*x+1)//2 if x&1 else x//2

@lru_cache(None)
def prefix(u,a):
    q,B,w=0,0,""
    for j in range(a):
        if u&1:
            q,B,w=q+1,3*B+(1<<j),w+"O"
        else:
            w+="E"
        u=step(u)
    return q,B,w

@lru_cache(None)
def small_sources(top):
    hits=defaultdict(list)
    for z in range(top+1):
        x,w,r=z,"",0
        seen=set()
        while x not in seen:
            if len(w)==1000:
                raise RuntimeError(("unclosed small source",z))
            hits[x].append((z,len(w),r,w))
            seen.add(x)
            r+=x&1
            w+="O" if x&1 else "E"
            x=step(x)
    return hits

@lru_cache(None)
def scan(c,a,q,B):
    A=3**q
    p,k=A*c+B,a
    while k and p%2==0:
        p,k=p//2,k-1
    nodes=[(p,k,0,0,"")]
    hits=small_sources(c+B//A)
    winner=None
    neg=False
    while nodes:
        y,k,b,r,w=nodes.pop()
        if k:
            options=((Fraction(y,1<<k),0,0,""),)
            h=1<<(k-1)
            nodes.append((y,k-1,b+1,r,w+"E"))
            if (y-h)%3==0:
                nodes.append(((y-h)//3,k-1,b+1,r+1,w+"O"))
        else:
            if y<0:
                neg=True
            options=hits.get(y,())
        for z,j,s,v in options:
            e=max(0,r+s-q)
            if winner is not None and (e,b+j)>=winner[:2]:
                continue
            slope=Fraction(A<<(b+j),3**(r+s)<<a)
            if slope<1 or slope==1 and z<c:
                winner=(e,b+j,r+s,v+w[::-1],str(z),str(slope))
    return winner,neg

def main():
    roots=json.loads(Path("results/weight-twelve-shallow-ternary-excess7.json").read_text())["roots"]
    rows=[]
    totals=Counter()
    for c in range(81):
        groups=defaultdict(list)
        sample=None
        deep_seeds=set()
        neg_roots=[]
        for u in roots:
            best=None
            for a in range(13):
                q,B,w=prefix(u,a)
                result,negative=scan(c,a,q,B)
                if negative and (not neg_roots or neg_roots[-1]!=u):
                    neg_roots.append(u)
                if result is not None:
                    record=(result[0],a,*result[1:],w)
                    best=record if best is None else min(record,best)
            if best is None:
                totals["open"]+=1
                continue
            totals[str(best[0])]+=1
            groups[str(best[0])].append(u)
            if best[0]>7:
                deep_seeds.add(best[5])
            if best[0]>7 and sample is None:
                sample=dict(zip(("excess","a","b","r","incoming","projected_seed","slope","outgoing"),best))
                sample["root"]=u
        rows.append(dict(center=c,width_by_excess={k:len(v) for k,v in groups.items()},
                         partial={k:v for k,v in groups.items() if v!=roots},
                         negative_roots=neg_roots,deep_seeds=sorted(deep_seeds),witness=sample))
    print(json.dumps(dict(depth=12,centers=rows,totals=totals),separators=(",",":"),sort_keys=True))

if __name__=="__main__":
    main()
