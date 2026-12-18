#!/usr/bin/env python3
"""Exact terminal word census inside the two-word collision progression."""
import json
from merger_twelve_split_clock4 import N,Y,LEFT,RIGHT


def catalog(y,n):
    out={27:[],28:[]}
    stack=[(y,0,0,"")]
    while stack:
        x,e,q,w=stack.pop()
        if e==15 and q in out and w.endswith("O"):
            if x>=n:
                raise ArithmeticError("legal terminal source not smaller")
            out[q].append((x,w))
        if q>=28 or x%3==0:
            continue
        if e<15:
            stack.append((2*x,e+1,q,w+"E"))
        if x%3==2:
            stack.append(((2*x-1)//3,e,q+1,w+"O"))
    return {str(q):sorted(v) for q,v in out.items()}


def main():
    out=[]
    for t in range(3):
        n=N+2**13*3**24*t
        y=Y+2**9*3**27*t
        out.append([t,catalog(y,n)])
    print(json.dumps(out,separators=(",",":")))


if __name__=="__main__":
    main()
