"""Reversal / ceiling-meander count check + exact D(L,w0) for tiny cases.

Reversal bijection (proved in memo): positive paths 0->w0 length L
  <-> {0,+1}-paths 0->w0 length L with w_p <= w0 - floor((L-p)*rho) - 1  (p<L)
  ("ceiling meander"; equivalent to endpoint-strict-max-height H_p < H_L).
Compute ceiling count directly and compare to C(L,w0).
"""
from fractions import Fraction
from exact_dp import minw_list, forward
import math

RHO=math.log(2)/math.log(3)

def ceiling_count(L,w0):
    """# {0,+1} paths 0->w0 length L staying under ceiling w_p <= w0-floor((L-p)rho)-1."""
    # DP over (p,w): w_p in [0,w0]
    W=w0+1
    cur=[0]*W; cur[0]=1
    for p in range(1,L+1):
        # ceiling at position p: w <= w0 - floor((L-p)*rho) - 1  (for p<L); at p=L: w=w0
        if p==L:
            cap=w0
        else:
            cap=w0 - int(math.floor((L-p)*RHO)) - 1
        nxt=[0]*W
        for w in range(W):
            if cur[w]==0: continue
            # stay -> w ; up -> w+1 ; target must be <= cap and <=w0
            if w<=cap: nxt[w]+=cur[w]
            if w+1<=cap and w+1<=w0: nxt[w+1]+=cur[w]
        cur=nxt
    return cur[w0]

def pos_count(L,w0):
    mw=minw_list(L)
    F=[[0]*(w0+1) for _ in range(L+1)]
    F[0][0]=1
    for p in range(1,L+1):
        m=mw[p]
        for w in range(m,w0+1):
            if F[p-1][w]: F[p][w]+=F[p-1][w]
            if w>=1 and F[p-1][w-1]: F[p][w]+=F[p-1][w-1]
    return F[L][w0]

if __name__=='__main__':
    for L in [4,10,23,42]:
        for w0 in range(max(1,int(L*RHO)),L+1):
            c1=pos_count(L,w0); c2=ceiling_count(L,w0)
            print(f'L={L} w0={w0}: C={c1} ceiling={c2} equal={c1==c2}')
