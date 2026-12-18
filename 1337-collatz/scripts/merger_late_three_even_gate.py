#!/usr/bin/env python3
"""Exact inverse-word table for the mixed late three-even landing band."""
from itertools import combinations
import json


def words(e,q):
    for slots in combinations(range(e+q-1),e):
        yield "".join("E" if i in slots else "O" for i in range(e+q))


def affine(w):
    a,b,d=1,0,1
    for step in w:
        a*=2
        if step=="E":
            b*=2
        else:
            b,d=2*b-d,3*d
    return a,b,d,(-b*pow(a,-1,d))%d


def cheaper(w,a,b,d):
    if 243*a<=128*d and b<0:
        return "all"
    # At 2*y>=3*n and n>=160 this word is never smaller.
    if 3*a>=2*d and 160*(3*a-2*d)+2*b>=0:
        return "none"
    if w in ("O","OEOO","EOOO","OOEO"):
        return "height"
    raise ArithmeticError(("unclassified word",w,a,b,d))


def main():
    cheap=[]
    for e in range(3):
        for q in range(1,6):
            for w in words(e,q):
                a,b,d,r=affine(w)
                state=cheaper(w,a,b,d)
                if state!="none":
                    cheap.append((w,d,r,state))
    rows=[]
    for w in words(3,7):
        if w[:w.rfind("E")].count("O")>=5:
            continue
        a,b,d,r=affine(w)
        if r%3!=2:
            continue
        matches=[(v,s) for v,k,l,s in cheap if r%k==l]
        if any(s=="all" for v,s in matches):
            rows.append([w,r,b,"excluded",[v for v,s in matches if s=="all"]])
        else:
            rows.append([w,r,b,"retained",[v for v,s in matches if v!="O"]])
    print(json.dumps(rows,separators=(",",":")))


if __name__=="__main__":
    main()
