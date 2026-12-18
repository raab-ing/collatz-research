#!/usr/bin/env python3
"""Replay the finite 27 shadow and construct genuine high-budget visitors."""
import json
import sys


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def shadow():
    r = 27
    y,p,a = r,0,0
    sites = {}
    while a<=59 and y>=r:
        if y in sites or 3**p<2**a:
            raise ArithmeticError("shadow assumptions failed")
        sites[y]=(a,p)
        p+=y%2
        y=T(y)
        a+=1
    if (a,y,p)!=(59,23,37) or 3**p>=2**a:
        raise ArithmeticError("wrong first descent")
    limit=max((x*2**a)//3**p for x,(a,p) in sites.items())
    checked=0
    for m in range(1,limit+1):
        x,q,b=m,0,0
        seen=set()
        while x not in seen and b<200:
            if x in sites:
                a,p=sites[x]
                if m<r or 3**p*2**b<2**a*3**q:
                    raise ArithmeticError(("smaller or contracting",m,x,a,p,b,q))
            seen.add(x)
            q+=x%2
            x=T(x)
            b+=1
        if x not in seen:
            raise ArithmeticError(("reference orbit did not close",m))
        checked+=b
    return {"reference":r,"descent":[59,23],"largest_site":max(sites),
            "source_limit":limit,"source_states_replayed":checked}


def build(E):
    if E<0:
        raise ValueError("budget must be nonnegative")
    B=2*E+7
    q,L=B+1,6*(B+1)
    x,step=41,3**(B+1)*2**58
    stride=2**59*3**B
    word=""
    for _ in range(q):
        for d in range(4):
            if (x*2**d)%9 in (2,8):
                break
        else:
            raise ArithmeticError("unit bridge failed")
        word+="E"*d+"O"
        x=(2**(d+1)*x-1)//3
        step=2**(d+1)*step//3
    mod=3**L
    u=(-x-1)*pow(step,-1,mod)%mod
    n=27+stride*u
    m=(x+step*u+1)*2**L//mod-1
    word+="O"*L
    if word.count("E")<=E or not 1<=m<n:
        raise ArithmeticError("wrong budget or order")
    z=m
    for c in reversed(word):
        if (z%2==1)!=(c=="O"):
            raise ArithmeticError("word has the wrong parity")
        z=T(z)
    if z!=T(n):
        raise ArithmeticError("merge failed")
    return {"excluded_even_cap":E,"ternary_digits":B,
            "visitor_evens":word.count("E"),"visitor_odds":q+L,
            "representative":n,"visitor":m,"period":stride*mod,
            "reverse_word":word}


if __name__=="__main__":
    budgets=list(map(int,sys.argv[1:])) or [0,1,9,20]
    print(json.dumps({"finite_shadow":shadow(),
                      "examples":[build(E) for E in budgets]},indent=2))
