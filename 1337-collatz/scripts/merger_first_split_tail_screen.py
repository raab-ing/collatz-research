#!/usr/bin/env python3
"""Exact expanding-suffix screen for colliding inverse words."""
from collections import Counter
from merger_first_split_loss_carry import solve
import json
import sys


def tail_candidates(shape,ell,first):
    t=0
    counts=[]
    for e,o,d in shape:
        count=e if first=="E" else o
        counts.extend([t]*count)
        if d=="*":
            break
        t+=d or 0
    for j,n in enumerate(counts):
        top=n
        w=""
        for k in range(j,-1,-1):
            w+="O"*(top-counts[k])+"E"
            top=counts[k]
        w+="O"*(top+ell)
        yield w


def tail_certificate(w):
    A,B,D=1,0,1
    for c in w:
        if c=="E":
            A,B=2*A,2*B-D
        else:
            A,B,D=2*A,2*B,3*D
    least=(-B*pow(A,-1,D))%D or D
    if 2*A>=3*D and (A-D)*least+B>=0:
        return [w,A,B,D,least]


def check(cap,ell):
    result=[]
    for magnitude in range(3**ell,2**cap-1,3**ell):
        for sign in (-1,1):
            row=solve(cap,sign*magnitude)
            selected=Counter()
            unresolved=[]
            for shape in row["shapes"]:
                first="O" if sign>0 else "E"
                for w in tail_candidates(shape,ell,first):
                    if tail_certificate(w):
                        selected[w]+=1
                        break
                else:
                    unresolved.append(shape)
            if row["count"]:
                result.append(dict(gap=row["gap"],count=row["count"],
                                   selected=sorted(selected.items()),unresolved=unresolved))
    print(json.dumps(dict(cap=cap,ell=ell,result=result),separators=(",",":")))


def bounds():
    from fractions import Fraction
    r=Fraction(2,3)
    rows=[]
    for beta in (Fraction(3,2),Fraction(1)):
        line=[]
        for ell in range(1,6):
            b=0
            total=Fraction(0)
            while total<=3**ell:
                b+=1
                q=ell
                while 2**b*r**q>=beta:
                    q+=1
                total+=2**(b-1)*r**(q-ell)
            line.append(b)
        rows.append(line)
    print(json.dumps(rows,separators=(",",":")))


if __name__=="__main__":
    if sys.argv[1]=="bounds":
        bounds()
    else:
        check(int(sys.argv[1]),int(sys.argv[2]))
