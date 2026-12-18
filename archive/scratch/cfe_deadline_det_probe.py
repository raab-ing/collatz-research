"""cfe_deadline_det_probe.py — verify deadline reduction + find exact determinant.

w-path = up-times 1<=u_1<...<u_m<=L, m=d-2 (w0=d-2 ups total, w_0=0).
Constraint w_t >= floor(t d/k)+1 for t=1..L  <=>  u_v <= D_v,
   D_v = ceil(k(v-1)/d)  (first t where boundary needs v ups), clipped to L.

C(L,w0) = #{u_1<...<u_m in [L] : u_v <= E_v},  E_v=min(D_v,L).

This is a binomial determinant (LGV / ballot). Test candidate formulas.
"""
import math
from math import comb, gcd, ceil
from fractions import Fraction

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
        Dv=math.ceil(k*(v-1)/d)  # careful: k*(v-1)/d may be int
        # exact ceil of rational k(v-1)/d
        num=k*(v-1); Dv=(num+d-1)//d
        E.append(min(Dv,L))
    return E

def det_bareiss(M):
    """exact integer determinant via Bareiss algorithm. M: list of lists int."""
    n=len(M)
    A=[row[:] for row in M]
    sign=1
    prev=1
    for i in range(n-1):
        # pivot
        if A[i][i]==0:
            for r in range(i+1,n):
                if A[r][i]!=0:
                    A[i],A[r]=A[r],A[i]; sign=-sign; break
            else:
                return 0
        for r in range(i+1,n):
            for c in range(i+1,n):
                A[r][c]=(A[r][c]*A[i][i]-A[r][i]*A[i][c])//prev
        prev=A[i][i]
        for r in range(i+1,n):
            A[r][i]=0
        for c in range(i+1,n):
            A[i][c]=0  # optional
    return sign*A[n-1][n-1]

def count_dp_subset(L,E,m):
    """brute force count for tiny cases via DP over positions."""
    # count u_1<...<u_m<=L with u_v<=E_v
    # DP: choose positions; standard: iterate t=1..L track how many chosen
    # simpler: recursion for small
    from functools import lru_cache
    E=tuple(E)
    @lru_cache(maxsize=None)
    def f(t,v):  # at time t, have chosen v ups so far (v=next index 0-based)
        if v==m: return 1
        if t>L: return 0
        # option: place v-th up at time t (requires t<=E[v])
        tot=0
        if t<=E[v]:
            tot+=f(t+1,v+1)
        # option: skip t
        tot+=f(t+1,v)
        return tot
    return f(1,0)

def det_formula(L,E,m,variant):
    """build m x m determinant candidate."""
    if variant=='A':   # det[ binom(E_j, i) ] i=row,j=col
        return det_bareiss([[comb(E[j],i+1) if E[j]>=i+1 else 0 for j in range(m)] for i in range(m)])
    if variant=='B':   # det[ binom(E_j, m-i) ]
        return det_bareiss([[comb(E[j],m-i) if E[j]>=m-i else 0 for j in range(m)] for i in range(m)])
    if variant=='C':   # det[ binom(E_j - j, i - j) ] shifted
        return det_bareiss([[comb(E[j]-j,i-j) if E[j]-j>=i-j>=0 else 0 for j in range(m)] for i in range(m)])
    if variant=='D':   # det[ binom(E_j, i-j+1) ]
        return det_bareiss([[comb(E[j],i-j+1) if E[j]>=i-j+1>=0 else 0 for j in range(m)] for i in range(m)])
    if variant=='E':   # det[ binom(E_j - (j-1), i) ]  0-based shift
        return det_bareiss([[comb(E[j]-(j),i+1) if E[j]-j>=i+1 else 0 for j in range(m)] for i in range(m)])

RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41)]
print("=== deadline reduction sanity + determinant variants ===")
for k,d in RECS:
    for s in [3,4,5,8]:
        L=k-1-s; w0=d-2; m=w0
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        E=deadlines(k,d,L,m)
        # brute-force subset count for small m*L
        brute=count_dp_subset(L,E,m) if m*L<4000 else None
        row=f"(k,d)=({k},{d}) s={s} L={L} m={m} C={C}"
        if brute is not None:
            row+=f" brute={brute} {'MATCH' if brute==C else 'MISMATCH!'}"
        print(row)
        for var in 'ABCDE':
            try:
                val=det_formula(L,E,m,var)
            except Exception as e:
                val=f"err:{e}"
            print(f"    det{var}={val}  ratio C/val={C/val if isinstance(val,int) and val else '-'}")
    print()
