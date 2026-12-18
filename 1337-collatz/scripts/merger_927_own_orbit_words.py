#!/usr/bin/env python3
"""Find visitors whose whole word is read on the original's own orbit."""
import json
from collections import defaultdict

from merger_927_asynchronous_ladder import T


def v3(n):
    if n==0:
        raise ArithmeticError("zero has no finite valuation")
    n=abs(n)
    q=0
    while n%3==0:
        n//=3
        q+=1
    return q


def screen(n,expected_descent):
    x,p=[n],[0]
    while x[-1]!=1 and len(x)<=2000:
        p.append(p[-1]+x[-1]%2)
        x.append(T(x[-1]))
    if x[-1]!=1 or len(set(x))!=len(x):
        raise ArithmeticError("reference cycle not verified")
    I=len(x)-1
    D=next(i for i,y in enumerate(x) if y<n)
    if D!=expected_descent or any(3**p[a]<2**a for a in range(D)) or 3**p[D]>=2**D:
        raise ArithmeticError("first descent does not transfer")
    Q=max(v3(x[a]-r) for a in range(D) for r in (1,2))
    for _ in range(2*Q+2):
        p.append(p[-1]+x[-1]%2)
        x.append(T(x[-1]))
    prec=0
    for k in range(I+2):
        for a in range(D):
            delta=x[a]-x[k]
            if delta:
                prec=max(prec,v3(delta)+1-min(p[a],p[k]))
            elif a!=k:
                raise ArithmeticError("earlier unequal clocks agree")
    powers=[3**q for q in range(p[-1]+1)]
    targets=[]
    for P in powers:
        byres=defaultdict(list)
        for a in range(D):
            byres[x[a]%P].append(a)
        targets.append(byres)
    hits,contract=[],[]
    segments,legal=0,0
    for j in range(len(x)):
        for k in range(j+1,len(x)):
            q,b=p[k]-p[j],k-j
            P=powers[q]
            segments+=1
            for a in targets[q].get(x[k]%P,()):
                legal+=1
                m=x[j]+2**b*((x[a]-x[k])//P)
                if m<=0:
                    raise ArithmeticError("nonpositive legal source")
                if m<n:
                    word="".join("O" if y%2 else "E" for y in x[j:k])
                    w=m
                    for c in word:
                        if (w%2==1)!=(c=="O"):
                            raise ArithmeticError("wrong source parity")
                        w=T(w)
                    if w!=x[a]:
                        raise ArithmeticError("wrong endpoint")
                    hits.append([a,j,k,m,word])
                if 2**b*powers[p[a]]<2**a*P:
                    contract.append([a,j,k,m])
    return {"n":n,"first_descent":D,"first_one":I,"first_one_odds":p[I],
            "cycle_odd_cap":Q,"checked_segments":segments,
            "legal_comparisons":legal,"sufficient_ternary_precision":prec,
            "pre_descent_visitors":hits,"strict_slope_words":contract}


if __name__=="__main__":
    print(json.dumps([screen(1289946015,54),screen(180500631575004063,111)],indent=2))
