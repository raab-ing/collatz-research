"""cfe_sigma_growth.py — growth rate & polynomial factor of sigma-chain count.

C = # sigma paths, sigma_1=0, sigma_{v+1} in [0, sigma_v+g_v-1], v=1..m-1.
Study:
 (a) constant-g relaxations g in {0,1,2}: Z_n(g) growth -> Lambda_g, poly exp
 (b) real record g-pattern: C vs m, extract C ~ Lam^m m^{-kappa}
 (c) sigma_max growth with m
"""
import math, numpy as np
from math import comb

def sigma_dp_count(glist, ret_dist=False):
    """glist = [g_1,...,g_{m-1}] (g_v for transition v->v+1). Returns total count."""
    f={0:1}
    for gv in glist:
        # sigma' in [0, sigma+gv-1]; f'[sp]=sum_{sigma>=sp-gv+1} f[sigma]
        maxs=max(f)
        arr=np.zeros(maxs+gv+2,dtype=object)
        for s,c in f.items(): arr[s]=c
        suff=np.zeros(len(arr)+1,dtype=object)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            c=int(suff[lo])
            if c: nf[sp]=c
        f=nf
        if not f: return (0,{}) if ret_dist else 0
    tot=sum(f.values())
    return (tot,f) if ret_dist else tot

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def g_pattern(k,d,L,m):
    E=E_list(k,d,L,m)
    return [E[v]-E[v-1] for v in range(1,m)]  # g_1..g_{m-1}

print("=== constant-g chain growth ===")
for g in [0,1,2,3]:
    # Z_n for n=m-1 transitions
    counts=[]
    n=200
    f={0:1}
    seq=[]
    for step in range(n):
        if not f: break
        maxs=max(f)
        arr=[0]*(maxs+g+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+g):
            lo=max(0,sp-g+1)
            if suff[lo]: nf[sp]=suff[lo]
        f=nf
        seq.append(sum(f.values()))
    # growth rate from last ratios
    r=[seq[i+1]/seq[i] for i in range(len(seq)-1)] if len(seq)>1 else []
    print(f"g={g}: len={len(seq)} Z_last={seq[-1] if seq else 0:.4e}  ratio[-1]={r[-1] if r else 0:.5f} maxsigma={max(f) if f else '-'}")

print("\n=== real record g-pattern: C growth in m ===")
# use a big record, vary s (changes L hence flat tail) AND use several records
RECS=[(149,94),(233,147),(317,200),(401,253),(485,306),(5755,3631),(7863,4961)]
for k,d in RECS:
    s=3
    L=k-1-s; m=d-2
    g=g_pattern(k,d,L,m)
    # DP over sigma (numpy object for big ints)
    f={0:1}
    maxsig=0
    for gv in g:
        if not f: break
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for ss,c in f.items(): arr[ss]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]: nf[sp]=suff[lo]
        f=nf
        maxsig=max(f)
    C=sum(f.values())
    # C ~ mu^L L^-3/2 ; check exponent: logC vs L
    muL = C  # just report log
    import math as M
    print(f"(k,d)=({k},{d}) s={s} L={L} m={m}: logC={M.log(C):.3f}  logC/L={M.log(C)/L:.5f}  C^(1/L)={C**(1.0/L):.5f}  maxsigma={maxsig}  sumg={sum(g)}")
