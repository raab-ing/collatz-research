"""cfe_det_formula.py — verify determinant formula for C(L,w0).

C = #{u_1<...<u_m in [L] : u_v <= E_v},  m=d-2,  E_v=min(max(1,ceil(k(v-1)/d)),L).
Candidate (LGV/ballot):  C = det_{1<=i,j<=m} [ binom(E_j - j + 1, i - j + 1) ]
(0-based python: det[ binom(E[j]-j, i-j) ] with j,i 0-based and entry
 binom(E_j - j, i - j)  where valid iff E_j-j >= i-j >=0.)

Wait — need care with 0/1-based. Derivation gave (1-based):
   M[i][j] = binom(E_j - j + 1, i - j + 1), i,j=1..m.
In 0-based python indices p=i-1,q=j-1: M[p][q] = binom(E[q+1]-(q+1)+1, (p+1)-(q+1)+1)
   = binom(E_{q+1} - q, p - q + 1).  Let me just implement 1-based clearly.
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

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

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

def Cdet(k,d,L,m):
    """det[ binom(E_j - j + 1, i - j + 1) ] 1-based i,j=1..m -> python M[i-1][j-1]."""
    E=E_list(k,d,L,m)
    M=[]
    for i in range(1,m+1):
        row=[]
        for j in range(1,m+1):
            a=E[j-1]-j+1      # E_j - j + 1
            b=i-j+1          # i - j + 1
            if b<0 or a<b: row.append(0)
            else: row.append(comb(a,b))
        M.append(row)
    return det_bareiss(M)

RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147)]
print("=== determinant formula vs DP ===")
allok=True
for k,d in RECS:
    for s in [3,4,5,6,7,8,10,12,15]:
        L=k-1-s; w0=d-2; m=w0
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        dv=Cdet(k,d,L,m)
        ok=(dv==C)
        if not ok: allok=False
        print(f"(k,d)=({k},{d}) s={s:2d} L={L:3d} m={m:3d} C={C} det={dv} {'OK' if ok else 'FAIL'}")
print("ALL OK" if allok else "FAILURES")
