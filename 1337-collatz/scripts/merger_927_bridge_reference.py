#!/usr/bin/env python3
"""Complete window search in O* (E+ O)* O*, sharing dead bridge states."""
import json
import sys
from functools import lru_cache

from merger_927_asynchronous_ladder import T


def scan(n,D):
    J=n.bit_length()-1
    H=n*3**J//2**J
    nodes=0

    @lru_cache(maxsize=1000000)
    def bridge(z):
        nonlocal nodes
        nodes+=1
        x,k=z,0
        while x>=n and x%3==2:
            x=(2*x-1)//3
            k+=1
        if x<n:
            return x,"O"*k
        if z%3==0:
            return None
        e=1 if z%3==1 else 2
        v=2**e*z
        while 2*v+2<=3*H:
            m=(2*v-1)//3
            if m%3:
                child=bridge(m)
                if child:
                    return child[0],"E"*e+"O"+child[1]
            e+=2
            v*=4
        return None

    y=n
    first=None
    for a in range(D):
        if y<n:
            raise ArithmeticError("early descent")
        z,r=y,0
        while True:
            if z<n:
                first=[a,y,z,"O"*r]
                break
            if z+1<=H and z%3:
                ans=bridge(z)
                if ans:
                    first=[a,y,ans[0],"O"*r+ans[1]]
                    break
            if z%3!=2:
                break
            z=(2*z-1)//3
            r+=1
        if first:
            m=first[2]
            for c in reversed(first[3]):
                if (m%2==1)!=(c=="O"):
                    raise ArithmeticError("parity incorrect")
                m=T(m)
            if m!=y:
                raise ArithmeticError("wrong visit")
            break
        y=T(y)
    if first is None and y>=n:
        raise ArithmeticError("expected descent unseen")
    return {"n":n,"descent":D,"height_cap":H,"bridge_calls":nodes,
            "cache_hits":bridge.cache_info().hits,"first":first}


if __name__=="__main__":
    table=((1289946015,54),(180500631575004063,111),(10573308525478815,165))
    print(json.dumps(scan(*table[int(sys.argv[1])]),indent=2))
