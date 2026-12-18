#!/usr/bin/env python3
"""Exact collision carry restricted by the upper-edge cheaper suffix screen."""
from functools import lru_cache
from fractions import Fraction
import json
import sys
from merger_first_split_loss_carry import v2
from merger_first_split_tail_screen import tail_candidates


def expands(w,margin):
    A,B,D=1,0,1
    for c in w:
        if c=="E":
            A,B=2*A,2*B-D
        else:
            A,B,D=2*A,2*B,3*D
    z=(-B*pow(A,-1,D))%D or D
    return A>D and (A-D)*z+B>=margin*D


def screen(cap,ell,P=3,Q=2,sample=4):
    # P/Q bounds U times the full inverse slope.
    minima=[0]
    for j in range(1,cap+1):
        q=ell
        while Q*2**(j+q)>=P*3**q:
            q+=1
        minima.append(q-ell)
    rho=Fraction(2,3)
    bound=sum(2**(j-1)*rho**minima[j] for j in range(1,cap+1))
    acc=[2**i-1 for i in range(cap+1)]
    @lru_cache(None)
    def go(i,j,carry,t):
        if not -(2**cap-2**i)<=carry<=2**cap-2**j:
            return ()
        if t is not None:
            emax=i
            while emax<cap and minima[emax+1]<=t:
                emax+=1
            omax=j
            while omax<cap and minima[omax+1]<=t:
                omax+=1
        else:
            emax=omax=cap
        out=[]
        for p in range(i,emax+1):
            for q in range(j,omax+1):
                if p==i and q==j:
                    continue
                h=carry-(acc[q]-acc[j])+(acc[p]-acc[i])
                if p==q==cap:
                    if h==0 and q==j and (p-i)%2==0:
                        out.append(((p-i,q-j,None),))
                elif p>cap-2:
                    continue
                elif not h:
                    out.extend(((p-i,q-j,"*"),)+tail for tail in go(p,q,0,None))
                else:
                    for d in range(1,v2(h)+1):
                        nxt=None if t is None else t+d
                        out.extend(((p-i,q-j,d),)+tail for tail in go(p,q,(h>>d)*3**d,nxt))
        return tuple(out)
    gaps=[]
    for mag in range(3**ell,min(2**cap-1, (bound.numerator+bound.denominator-1)//bound.denominator),3**ell):
        for g in (mag,-mag):
            shapes=go(0,0,g,0)
            if shapes:
                delta=abs(g)*2**ell//3**ell
                left=[s for s in shapes
                      if not any(expands(w,0) for w in tail_candidates(s,ell,"O" if g>0 else "E"))
                      and not any(expands(w,delta) for w in tail_candidates(s,ell,"E" if g>0 else "O"))]
                gaps.append([g,len(shapes),len(left),left[:sample]])
    return dict(cap=cap,ell=ell,edge=[P,Q],states=go.cache_info().currsize,gaps=gaps)


def main():
    L,H=int(sys.argv[1]),int(sys.argv[2])
    P,Q=map(int,sys.argv[3:5]) if len(sys.argv)==5 else (3,2)
    for b in range(L,H+1):
        ell=1
        while 2**(ell+1)*Q<P*b:
            print(json.dumps(screen(b,ell,P,Q),separators=(",",":")),flush=True)
            ell+=1


if __name__=="__main__":
    main()
