#!/usr/bin/env python3
"""Complete external-orbit bank search on a fixed smaller-source target."""
import json
import sys
from functools import lru_cache
from fractions import Fraction
from math import ceil

from merger_927_asynchronous_ladder import T


def orbit(n):
    x=[n]
    while x[-1]!=1 and len(x)<=2000:
        x.append(T(x[-1]))
    if x[-1]!=1:
        raise ArithmeticError(("orbit did not reach 1",n))
    return x


def main():
    S,R,which=map(int,sys.argv[1:])
    n=(180500631575004063,10573308525478815)[which]
    trace=orbit(n)
    D=next(a for a,y in enumerate(trace) if y<n)
    if n%3!=0:
        raise ArithmeticError("clock zero needs its own case")
    bank={x for s in range(1,S+1) for x in orbit(s)}|{2}
    tails={x:orbit(x) for x in bank}
    M=max(len(x)-1 for x in tails.values())
    maxima={}
    for root,states in tails.items():
        q=0
        for b,y in enumerate(states[1:]+[2],1):
            prev=states[b-1]
            q+=prev%2
            C=2**b*y-3**q*root
            maxima[b,q]=max(maxima.get((b,q),0),C)
    A=max([Fraction(1)]+[Fraction(3**q,2**b) for b,q in maxima])
    initial_C=max(Fraction(C,2**b) for (b,_),C in maxima.items())
    C=ceil(Fraction(3,2)*max(initial_C,2)+Fraction(1,2))
    total_C=C*sum(A**j for j in range(R))
    cap=None
    if 2*total_C<n:
        ell=0
        while 2*A**R*Fraction(3,4)**ell>=1:
            ell+=1
        cap=R*(M+1)+ell-1
    H=[n-1]
    for _ in range(1,R):
        h=H[-1]
        H.append(max(h,max((3**q*h+C)//2**b for (b,q),C in maxima.items())))
    W=max(H[-1],max(trace[:D]))
    Q=0
    while 3**(Q+1)<=W:
        Q+=1
    maps={}
    for root,states in tails.items():
        x=states[:]
        for _ in range(2*Q+1):
            x.append(T(x[-1]))
        q=0
        for b,y in enumerate(x[1:],1):
            q+=x[b-1]%2
            P=3**q
            scale=2**b
            off=P*root-scale*y
            maps.setdefault(P,{}).setdefault(y%P,{}).setdefault((scale,off),(root,b))
    cat=list(maps.items())
    seen=0
    @lru_cache(maxsize=200000)
    def visit(y,k):
        nonlocal seen
        if y<n:
            return y,()
        if not k:
            return None
        for P,rows in cat:
            for (A,B),rb in rows.get(y%P,{}).items():
                seen+=1
                x=(A*y+B)//P
                if 0<x<=H[k-1]:
                    ans=visit(x,k-1)
                    if ans:
                        return ans[0],ans[1]+(rb,)
        return None
    found=None
    for a in range(1,D):
        hit=visit(trace[a],R)
        if hit:
            m,words=hit
            y=m
            word=""
            for r,b in words:
                for _ in range(b):
                    if y%2!=r%2:
                        raise ArithmeticError("word mismatch")
                    word+="O" if r%2 else "E"
                    r,y=T(r),T(y)
            if y!=trace[a]:
                raise ArithmeticError("endpoint mismatch")
            found=[a,trace[a],m,words,word]
            break
    print(json.dumps({"n":n,"first_descent":D,"external_seed_cap":S,
                      "external_states":len(bank),"maximum_transient":M,"segment_cap":R,
                      "height_caps":H,"cycle_odd_cap":Q,"uniform_odd_cap_for_N_ge_n":cap,
                      "single_window_gain_upper":str(A),"single_window_offset_upper":C,
                      "comparisons":seen,
                      "first":found},indent=2))


if __name__=="__main__":
    main()
