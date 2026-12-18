#!/usr/bin/env python3
"""Complete fixed-bank inverse search over words from one actual orbit."""
import json
import sys
from functools import lru_cache

from merger_927_asynchronous_ladder import T


def main():
    opposite="--opposite" in sys.argv
    args=[a for a in sys.argv[1:] if a!="--opposite"]
    n=10573308525478815 if opposite else 180500631575004063
    R=int(args[0])
    cut=int(args[1]) if len(args)>1 else None
    if n%3!=0:
        raise ArithmeticError("clock zero needs separate handling")
    x,p=[n],[0]
    while x[-1]!=1 and len(x)<=2000:
        p.append(p[-1]+x[-1]%2)
        x.append(T(x[-1]))
    if x[-1]!=1 or len(set(x))!=len(x):
        raise ArithmeticError("reference did not first hit 1")
    I=len(x)-1
    D=next(a for a,y in enumerate(x) if y<n)
    known_receipt=known_early=None
    if not opposite:
        known=[(0,3),(159,167),(159,168),(110,119)]
        known_early=[(0,1),(45,54),(46,53),(55,63),(8,12)]
        word="".join("O" if y%2 else "E" for j,k in known for y in x[j:k])
        if word!="".join("O" if y%2 else "E" for j,k in known_early for y in x[j:k]):
            raise ArithmeticError("early five-window decomposition differs")
        m0=178071159596635807
        y=m0
        for c in word:
            if y%2!=(c=="O"):
                raise ArithmeticError("known four-window word has the wrong parity")
            y=T(y)
        if y!=x[10] or m0>=n:
            raise ArithmeticError("known four-window witness failed")
        known_receipt=[10,m0,known,word]
    mx=max(x[a]*2**a//3**p[a] for a in range(D))
    target={x[a]:(a,p[a]) for a in range(D)}
    bigger=[]
    for m in range(n,mx+1):
        y,b,q=m,0,0
        while y!=1 and b<2000:
            if y in target:
                a,pa=target[y]
                if 2**b*3**pa<2**a*3**q:
                    raise ArithmeticError(("larger strict-slope visitor",m,a,b))
            q+=y%2
            y=T(y)
            b+=1
        if y!=1:
            raise ArithmeticError("small pool did not reach 1")
        bigger.append([m,b])

    # Envelope coefficients: over all physical words from this reference,
    # the maximum at any admissible input <= H occurs before a full cycle lap.
    if cut is None:
        p.append(p[-1]+1)
        x.append(2)
    else:
        x,p=x[:cut+1],p[:cut+1]
    qmax=p[-1]
    pow3=[3**q for q in range(qmax+1)]
    maxima={}
    for k in range(len(x)):
        for j in range(k):
            q=p[k]-p[j]
            b=k-j
            P=pow3[q]
            offset=2**b*x[k]-P*x[j]
            key=q,b
            maxima[key]=max(maxima.get(key,0),offset)
    H=[n-1]
    for _ in range(1,R):
        h=H[-1]
        H.append(max(h,max((pow3[q]*h+C)//2**b
                           for (q,b),C in maxima.items())))
    S=max(H[-1],max(x[:D]))
    Q=0
    while 3**(Q+1)<=S:
        Q+=1
    while cut is None and len(x)-1<I+2*Q+2:
        p.append(p[-1]+x[-1]%2)
        x.append(T(x[-1]))
    maps=[{} for _ in range(p[-1]+1)]
    for k in range(len(x)):
        for j in range(k):
            q,b=p[k]-p[j],k-j
            P=3**q
            scale=2**b
            offset=P*x[j]-scale*x[k]
            m=maps[q].setdefault(x[k]%P,{})
            m.setdefault((scale,offset),(j,k))
    catalogue=[(3**q,m) for q,m in enumerate(maps) if m]
    tested=0

    @lru_cache(maxsize=200000)
    def visit(y,k):
        nonlocal tested
        if y<n:
            return y,()
        if not k:
            return None
        for P,m in catalogue:
            for (scale,off),jk in m.get(y%P,{}).items():
                z=(scale*y+off)//P
                tested+=1
                if not 0<z<=H[k-1]:
                    continue
                hit=visit(z,k-1)
                if hit:
                    return hit[0],hit[1]+(jk,)
        return None

    found=None
    for a in range(1,D):
        hit=visit(x[a],R)
        if hit:
            m,windows=hit
            w="".join("O" if z%2 else "E" for j,k in windows for z in x[j:k])
            y=m
            for c in w:
                if y%2!=(c=="O"):
                    raise ArithmeticError("parity mismatch")
                y=T(y)
            if y!=x[a]:
                raise ArithmeticError("endpoint mismatch")
            found=[a,x[a],m,windows,w]
            break
    print(json.dumps({"n":n,"first_one":I,"first_descent":D,"segment_cap":R,
                      "height_caps":H,"cycle_odd_cap":Q,"last_window_clock":len(x)-1,
                      "candidate_comparisons":tested,"first":found,
                      "larger_source_pool":bigger,"known_four":known_receipt,"known_five_early":known_early},indent=2))


if __name__=="__main__":
    main()
