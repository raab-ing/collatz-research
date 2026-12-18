#!/usr/bin/env python3
"""Exact minimum incoming length and tie-breaking offset by ternary residue."""
import argparse
import json

def better(a,b):
    if a is None:return b
    if b is None:return a
    return min(a,b,key=lambda v:(v[0],-v[1]))

def tables(R):
    out=[[(0,0)]]
    for r in range(1,R+1):
        old=out[-1]
        m=len(old)
        modulus=3*m
        new=[None]*modulus
        for a,e in ((1,2),(2,1)):
            v=a
            ring=[]
            for _ in range(m):
                ring.append(v)
                v=4*v%modulus
            run=None
            for j in range(2*m-1,-1,-1):
                v=ring[j%m]
                child=old[(((v<<e)-1)//3)%m]
                own=None if child is None else (child[0],(1<<child[0])+3*child[1])
                run=better(own,None if run is None else (run[0]+2,run[1]))
                if j<m and run is not None:
                    new[v]=(run[0]+e,run[1])
        out.append(new)
    return out

def compare(R,B):
    actual=tables(R)
    literal=[{} for _ in actual]
    for b in range(B+1):
        for s in range(1<<b):
            v,r=s,0
            for _ in range(b):
                r+=v&1
                v=(3*v+1)//2 if v&1 else v//2
            if r<=R and v not in literal[r]:
                literal[r][v]=(b,(v<<b)-3**r*s)
    keys=0
    for r,table in enumerate(actual):
        for v,entry in enumerate(table):
            expected=literal[r].get(v)
            got=entry if entry is not None and entry[0]<=B else None
            if got!=expected:
                raise RuntimeError((r,v,got,expected))
            keys+=1
    return dict(max_grade=R,clock_cap=B,keys=keys,mismatches=0)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("grade",type=int)
    ap.add_argument("clock",type=int)
    a=ap.parse_args()
    print(json.dumps(compare(a.grade,a.clock),sort_keys=True))
