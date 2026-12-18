#!/usr/bin/env python3
"""Small sharpness fixtures for first-split even counts and tail spacings."""
from merger_late_four_even_gate import affine, words
import json


def tail(w):
    return len(w)-len(w.rstrip("O"))


def find(e,required_tail,gap,maxq):
    for q in range(required_tail,maxq+1):
        E={}
        O={}
        for w in words(e,q):
            A,B,D,r=affine(w)
            if r%3!=2 or tail(w)<required_tail:
                continue
            if w.startswith("EE"):
                E.setdefault(r,[]).append((w,A,B,D))
            elif w.startswith("O"):
                O.setdefault(r,[]).append((w,A,B,D))
        for r in sorted(E.keys()&O.keys()):
            for u in E[r]:
                for v in O[r]:
                    if abs(u[2]-v[2])==gap*u[3]:
                        return [q,r,u,v]
    return None


def main():
    params=[(4,1,2,10),(5,2,4,12),(5,2,8,12),(6,3,8,14)]
    print(json.dumps([[p,find(*p)] for p in params],separators=(",",":")))


if __name__=="__main__":
    main()
