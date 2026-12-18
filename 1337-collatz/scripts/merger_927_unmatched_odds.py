#!/usr/bin/env python3
"""Optimize unmatched odd letters in complete inverse words on two 927 examples."""
import json

from merger_927_asynchronous_ladder import T


def advance(pending,odd,exposed):
    if pending<0:
        return odd,exposed
    if pending!=odd:
        return -1,exposed
    return odd,exposed+odd


def check(n,D,J):
    if 6*(3**J-2**J)>=(n-2)*2**J:
        raise ArithmeticError("additive cap is too weak")
    E=0
    while 2*3**(J+E)>2**J*4**E:
        E+=1
    E-=1
    Q=E+J
    y=n
    nodes=0
    hit=None
    for a in range(D):
        if y<n:
            raise ArithmeticError("unexpected early descent")
        queue=[(y,0,0,-1,0,"")]
        seen=set()
        while queue:
            x,e,q,pending,used,w=queue.pop()
            key=(x,e,q,pending,used)
            if key in seen:
                continue
            seen.add(key)
            nodes+=1
            if x<n and used+(pending==1)<=J:
                z=x
                for c in reversed(w):
                    if z%2!=(c=="O"):
                        raise ArithmeticError("wrong reconstructed parity")
                    z=T(z)
                if z!=y:
                    raise ArithmeticError("wrong reconstructed site")
                hit=[a,y,x,e,q,used+(pending==1),w]
                break
            if e<E and (x<n or x%3):
                p,u=advance(pending,0,used)
                if u<=J:
                    queue.append((2*x,e+1,q,p,u,w+"E"))
            if q<Q and x%3==2:
                p,u=advance(pending,1,used)
                if u<=J:
                    queue.append(((2*x-1)//3,e,q+1,p,u,w+"O"))
        if hit:
            break
        y=T(y)
    if hit is None and y>=n:
        raise ArithmeticError("first descent wasn't checked")
    return {"n":n,"descent":D,"unmatched_odd_cap":J,"derived_evens":E,
            "derived_odds":Q,"nodes":nodes,"first":hit}


def larger_pool(n,D):
    y,p=n,0
    sites={}
    ceiling=n
    for a in range(D):
        sites[y]=(a,p)
        ceiling=max(ceiling,2**a*y//3**p)
        p+=y%2
        y=T(y)
    visits=[]
    for m in range(n,ceiling+1):
        y,q,b=m,0,0
        while y!=1 and b<2000:
            if y in sites:
                a,p=sites[y]
                if 2**b*3**p<2**a*3**q:
                    raise ArithmeticError("a larger strict-slope visitor exists")
            q+=y%2
            y=T(y)
            b+=1
        if y!=1:
            raise ArithmeticError("larger pool trace did not reach 1")
        visits.append([m,b])
    return visits


if __name__=="__main__":
    rows=[check(n,D,j) for n,D,js in [(1289946015,54,[5,6]),
                                    (180500631575004063,111,[10,11,12])]
          for j in js]
    print(json.dumps({"screens":rows,"larger_source_pools":
                      [larger_pool(n,d) for n,d in [(1289946015,54),(180500631575004063,111)]]},indent=2))
