#!/usr/bin/env python3
"""Clock floors sharpened by exact bounds on the last odd runs."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache


def log3(x):
    # The argument is positive; a negative log bound is not needed here.
    j=0
    v=1
    while 3*v<=x:
        v*=3
        j+=1
    return j


def compositions(total,parts):
    if parts==1:
        yield (total,)
    else:
        for x in range(total+1):
            for tail in compositions(total-x,parts-1):
                yield (x,*tail)


@lru_cache(None)
def minimum_target(E,odds):
    b=odds+E
    D=1<<b
    A=3**odds
    inverse=pow(A,-1,D)
    p3=[3**j for j in range(odds+1)]
    best=None
    for runs in compositions(odds,E+1):
        C=j=0
        for L in runs:
            C=p3[L]*C+((p3[L]-(1<<L))<<j)
            j+=L+1
        start=(-C*inverse)%D or D
        yplus=(A*start+C)//D+1
        if best is None or yplus<best:
            best=yplus
    return best


def exact_tail(E,limit,X):
    for odds in range(limit,-1,-1):
        if minimum_target(E,odds)<=X:
            return odds
    return 0


def certificate(r,trimmed,exact_e=0):
    A=3**r
    j=A.bit_length()
    D=1<<j
    alpha=Fraction(A,D)
    if trimmed:
        beta=Fraction(3**(r-1),D)+Fraction(3**(r-1),2**(r-1))
    else:
        beta=Fraction(A,2**r)
    U=max(2,(beta-1-alpha)//(1-alpha)+1)
    initial=U
    stages=[]
    while U>2:
        X=alpha*(U-2)+beta
        R=0
        B=[]
        for i in range(j-r):
            R=min(r,log3(X*(1<<(R+i))))
            if 1<=i<=exact_e:
                R=exact_tail(i,R,X)
            B.append(R)
            if R==r:
                break
        z=Fraction(1)
        for k in range(r):
            if trimmed and k==0:
                z+=Fraction(3**(r-1),D)
            else:
                e=sum(k<r-R0 for R0 in B)
                z+=Fraction(3**(r-1-k),1<<(r+e-k))
        if z>=beta:
            break
        beta=z
        U=max(2,(beta-1-alpha)//(1-alpha)+1)
        stages.append([U,B])
    return dict(initial_floor=initial,certified_floor=U,stages=stages)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--floor-bit',type=int,default=71)
    p.add_argument('--max-odd',type=int,default=150)
    p.add_argument('--exact-tail-evens',type=int,choices=(0,1,2,3),default=0)
    p.add_argument('--only-odd',type=int,nargs='+')
    p.add_argument('--trace',action='store_true')
    a=p.parse_args()
    F=1<<a.floor_bit
    odds=a.only_odd or range(1,a.max_odd+1)
    results={mode:[certificate(r,trim,a.exact_tail_evens) for r in odds]
             for mode,trim in [('plain',False),('trimmed',True)]}
    misses={mode:next((r for r,z in zip(odds,rows) if z['certified_floor']>F),None)
            for mode,rows in results.items()}
    if not a.trace:
        results={mode:[[z["initial_floor"],z["certified_floor"]] for z in rows]
                 for mode,rows in results.items()}
    print(json.dumps(dict(floor=F,odds=list(odds),exact_tail_evens=a.exact_tail_evens,
                          first_miss=misses,results=results),separators=(',',':'),sort_keys=True))


if __name__=='__main__':
    main()
