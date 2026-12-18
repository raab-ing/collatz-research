#!/usr/bin/env python3
"""Exact early scan with two separated shrinking strings on an actual 927 start."""
import json
from functools import lru_cache
from merger_927_asynchronous_ladder import T


def main():
    n=983967
    B=[n]
    for _ in range(2):
        p=B[-1].bit_length()-1
        B.append(B[-1]*3**p//2**p)
    nodes=0
    @lru_cache(maxsize=750000)
    def walk(x,k):
        nonlocal nodes
        nodes+=1
        if x<n:
            return x,""
        if not k or x+1>B[k] or x%3==0:
            return None
        y=x
        q=0
        while y%3==2:
            y=(2*y-1)//3
            q+=1
            if y<n:
                return y,"O"*q
            if y+1<=B[k-1]:
                v=walk(y,k-1)
                if v:
                    return v[0],"O"*q+v[1]
        e=1 if x%3==1 else 2
        d=2**e*x
        while 2*d+2<=3*B[k]:
            y=(2*d-1)//3
            if y%3:
                v=walk(y,k)
                if v:
                    return v[0],"E"*e+"O"+v[1]
            e+=2
            d*=4
        return None

    y=n
    result=None
    for a in range(8):
        if y<n:
            raise ArithmeticError("unexpected early descent")
        z=y
        r=0
        while True:
            v=walk(z,2)
            if v:
                m,w=v[0],"O"*r+v[1]
                x=m
                for letter in reversed(w):
                    if (x%2==1)!=(letter=="O"):
                        raise ArithmeticError("incorrect inverse reconstruction")
                    x=T(x)
                if x!=y:
                    raise ArithmeticError("bad endpoint")
                result=[a,y,m,w]
                break
            if z%3!=2:
                break
            z=(2*z-1)//3
            r+=1
        if result:
            break
        y=T(y)
    print(json.dumps({"n":n,"odd_tail_cap":2,"height_caps":B,
                      "max_checked_clock":7,"bridge_states":nodes,"first":result},indent=2))

if __name__=="__main__":
    main()
