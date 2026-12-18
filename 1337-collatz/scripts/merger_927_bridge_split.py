#!/usr/bin/env python3
"""Meet halfway on actual bridge witnesses, with no incoming clock cap."""
import json
import sys
from functools import lru_cache

from merger_927_asynchronous_ladder import T


def scan(n,D):
    target={}
    originals=[]
    y=n
    direct=None
    for a in range(D):
        if y<n:
            raise ArithmeticError("unexpected earlier descent")
        originals.append(y)
        z,r=y,0
        while z>=n:
            target.setdefault(z,(a,r))
            if z%3!=2:
                break
            z=(2*z-1)//3
            r+=1
        if z<n and direct is None:
            direct=[a,y,z,"O"*r]
        y=T(y)
    if y>=n:
        raise ArithmeticError("descent missing")
    q0=0
    v=1
    while v<n:
        v*=3
        q0+=1
    X0=n*3**(q0-1)//2**(q0-1)
    short_nodes=0
    @lru_cache(maxsize=600000)
    def short(z):
        nonlocal short_nodes
        short_nodes+=1
        x=z
        for k in range(q0):
            if x<n:
                return x,"O"*k
            if x%3!=2:
                break
            x=(2*x-1)//3
        if z%3==0:
            return None
        e=1 if z%3==1 else 2
        v=2**e*z
        while 2*v+2<=3*X0:
            x=(2*v-1)//3
            if x%3:
                got=short(x)
                if got:
                    return got[0],"E"*e+"O"+got[1]
            e+=2
            v*=4
        return None

    best=direct
    for z,(a,r) in target.items():
        if z+1>X0 or (best and a>=best[0]):
            continue
        got=short(z)
        if got:
            m,w=got
            best=[a,originals[a],m,"O"*r+w]

    long_sources=0
    long_forward_steps=0
    for q in range(q0,n.bit_length()):
        p2,p3=2**q,3**q
        for u in range(1,n//p2+1):
            m=p2*u-1
            if m<1:
                continue
            x=p3*u-1
            long_sources+=1
            w=[]
            while x>=n:
                route=target.get(x)
                if route and (best is None or route[0]<best[0]):
                    a,r=route
                    best=[a,originals[a],m,"O"*r+"".join(reversed(w))+"O"*q]
                if x%2==0:
                    if not w:
                        break
                    x//=2
                    w.append("E")
                else:
                    y=T(x)
                    if y%2:
                        break
                    x=y//2
                    w.extend("OE")
                    long_forward_steps+=1

    if best:
        a,y,m,w=best
        v=m
        for c in reversed(w):
            if (v%2==1)!=(c=="O"):
                raise ArithmeticError("bad reconstructed word")
            v=T(v)
        if v!=y or not 0<m<n:
            raise ArithmeticError("bad reconstructed visitor")
    return {"n":n,"first_descent":D,"tail_split":q0,"initial_roots":len(target),
            "short_nodes":short_nodes,"long_sources":long_sources,
            "long_bridge_odd_steps":long_forward_steps,"first":best}


if __name__=="__main__":
    n,D=((1289946015,54),(180500631575004063,111),(10573308525478815,165))[int(sys.argv[1])]
    print(json.dumps(scan(n,D),indent=2))
