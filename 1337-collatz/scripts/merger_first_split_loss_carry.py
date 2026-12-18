#!/usr/bin/env python3
"""Finite, exact carry enumeration for first-split inverse affine losses."""
from functools import lru_cache
import json
import sys


def v2(n):
    n=abs(n)
    return (n&-n).bit_length()-1


def solve(cap,gap):
    # Each row is (count from E-first, count from O-first, next exponent gap).
    # A star denotes any positive next exponent gap, at a zero carry.
    acc=[2**i-1 for i in range(cap+1)]
    @lru_cache(None)
    def go(i,j,carry):
        out=[]
        for p in range(i,cap+1):
            for q in range(j,cap+1):
                if p==i and q==j:
                    continue
                h=carry-(acc[q]-acc[j])+(acc[p]-acc[i])
                if p==q==cap:
                    if h==0 and q==j and (p-i)%2==0:
                        out.append(((p-i,q-j,None),))
                elif not h:
                    out.extend(((p-i,q-j,"*"),)+tail for tail in go(p,q,0))
                else:
                    for d in range(1,v2(h)+1):
                        H=(h>>d)*3**d
                        out.extend(((p-i,q-j,d),)+tail for tail in go(p,q,H))
        return tuple(out)
    shapes=go(0,0,gap)
    return dict(gap=gap,states=go.cache_info().currsize,count=len(shapes),shapes=shapes)


def main():
    cap=int(sys.argv[1])
    ell=int(sys.argv[2])
    for magnitude in range(3**ell,2**cap-1,3**ell):
        for sign in (-1,1):
            row=solve(cap,sign*magnitude)
            print(json.dumps(row,separators=(",",":")))


if __name__=="__main__":
    main()
