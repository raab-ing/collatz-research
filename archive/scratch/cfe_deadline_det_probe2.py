"""cfe_deadline_det_probe2.py — corrected deadline + brute force + determinant.

Deadline for v-th up (v=1..m, m=d-2): u_v <= E_v where
   E_v = min( max(1, ceil(k(v-1)/d)), L ).
Brute-force the subset count on small cases to PROVE the reduction,
then confirm determinant formula detC on all cases.
"""
import math
from math import comb

def rat_ballot_dp(L,k,d,w0):
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if k*nw > t*d:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

def deadlines(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d   # ceil(k(v-1)/d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def count_dp_subset(L,E,m):
    """count u_1<...<u_m<=L, u_v<=E_v  via position DP (exact)."""
    # f[t][v] too big; do recursion with lru over (t,v)
    from functools import lru_cache
    E=tuple(E)
    @lru_cache(maxsize=None)
    def f(t,v):
        if v==m: return 1
        if t>L: return 0
        tot=0
        if t<=E[v]:
            tot+=f(t+1,v+1)
        tot+=f(t+1,v)
        return tot
    return f(1,0)

def det_bareiss(M):
    n=len(M); A=[row[:] for row in M]; sign=1; prev=1
    for i in range(n-1):
        if A[i][i]==0:
            for r in range(i+1,n):
                if A[r][i]!=0: A[i],A[r]=A[r],A[i]; sign=-sign; break
            else: return 0
        for r in range(i+1,n):
            for c in range(i+1,n):
                A[r][c]=(A[r][c]*A[i][i]-A[r][i]*A[i][c])//prev
        prev=A[i][i]
        for r in range(i+1,n): A[r][i]=0
    return sign*A[n-1][n-1]

def detC(L,E,m):
    # det[ binom(E_j - j, i - j) ]_{i,j=0..m-1}, zero if invalid
    return det_bareiss([[ (comb(E[j]-j, i-j) if (E[j]-j>=i-j>=0) else 0)
                          for j in range(m)] for i in range(m)])

RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41)]
print("=== corrected: deadline reduction (brute) + detC ===")
allok=True
for k,d in RECS:
    for s in [3,4,5,6,7,8,10,12]:
        L=k-1-s; w0=d-2; m=w0
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        E=deadlines(k,d,L,m)
        brute=count_dp_subset(L,E,m)
        red = (brute==C)
        dv=detC(L,E,m) if m<=60 else None
        dok = (dv==C) if dv is not None else None
        if not red or dok is False: allok=False
        print(f"(k,d)=({k},{d}) s={s:2d} L={L:3d} m={m:3d} C={C} brute={brute} red={'OK' if red else 'FAIL'} detC={dv} {'OK' if dok else ('skip' if dok is None else 'FAIL')}")
print("ALL OK" if allok else "SOME FAILURES")
