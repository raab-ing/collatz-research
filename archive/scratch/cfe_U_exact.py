"""cfe_U_exact.py — EXACT check: is U(L)*L = C*L^2/binom(L,w0) exactly linear in L?
Use Python integers/Fractions for C (sigma DP exact) and binom.
"""
from fractions import Fraction
from math import comb
import numpy as np

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count_exact(k,d,L,m):
    """exact integer sigma DP."""
    E=E_list(k,d,L,m)
    f={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if not f: return 0
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]: nf[sp]=suff[lo]
        f=nf
    return sum(f.values())

RECS=[(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),(5755,3631),(7863,4961),(8917,5626)]
for s in [3,5]:
    print(f"=== s={s} ===")
    data=[]
    for k,d in RECS:
        L=k-1-s; m=d-2
        if L<=0 or m<=0 or m>L: continue
        C=sigma_count_exact(k,d,L,m)
        b=comb(L,d-2)
        # U*L = C*L^2 / binom  (exact Fraction)
        UL=Fraction(C*L*L, b)
        data.append((L,k,C,b,UL))
        print(f"  k={k:5d} L={L:5d} m={m:4d}: U*L={float(UL):.6f}  = {UL.numerator}/{UL.denominator}")
    # test linearity: second differences of UL vs L should be ~0
    Ls=[d[0] for d in data]; ULs=[d[4] for d in data]
    print("  second differences of U*L (should be ~0 if linear):")
    for i in range(1,len(data)-1):
        # only meaningful for equally spaced L; records have varying gaps
        pass
    # fit UL = a*L + b on the LARGE records (last 4)
    tail=data[-4:]
    import numpy as np
    x=np.array([float(d[0]) for d in tail]); y=np.array([float(d[4]) for d in tail])
    A=np.vstack([x,np.ones_like(x)]).T
    coef,res,_,_=np.linalg.lstsq(A,y,rcond=None)
    pred=A@coef
    print(f"  tail fit UL={coef[0]:.6f}*L+{coef[1]:.4f}  maxres={np.max(np.abs(y-pred)):.3e}")
    # residuals in units of 1/L: U - (a + b/L)
    print("  U values tail:", [float(d[4]/d[0]) for d in tail])
    print()
