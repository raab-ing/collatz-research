"""cfe_sigma_asymptotic.py — validate sigma-chain C ~ mu^L L^-3/2 G(x_L)
across records; compute U(L)=C/binom*L and C*L^1.5/mu^L convergence.
"""
import math
from math import comb, lgamma, log, exp
import numpy as np

RHO=math.log(2)/math.log(3)
ALPHA=1/RHO
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU=2.0**H2
LOGMU=math.log(MU)

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count_big(k,d,L,m):
    """sigma DP with float rescaling to avoid overflow; returns log10(C) and dist."""
    E=E_list(k,d,L,m)
    f={0:1.0}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if not f: return -1e300,None
        maxs=max(f)
        arr=np.zeros(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=np.zeros(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]>0: nf[sp]=suff[lo]
        f=nf
        # rescale to avoid overflow
        mx=max(f.values())
        if mx>1e250:
            f={s:c/mx for s,c in f.items()}
    # we lost the scale; recompute with log tracking instead
    return None,None

def sigma_count_log(k,d,L,m):
    """track log-count via periodic renormalization, return (logC, dist_log)."""
    E=E_list(k,d,L,m)
    f={0:1.0}; logscale=0.0
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if not f: return -1e300,None
        maxs=max(f)
        arr=np.zeros(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=np.zeros(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]>0: nf[sp]=suff[lo]
        f=nf
        mx=max(f.values())
        if mx>1e200:
            f={s:c/mx for s,c in f.items()}; logscale+=math.log(mx)
    C=sum(f.values())
    logC=logscale+math.log(C)
    return logC,f

def logbinom(L,w): return lgamma(L+1)-lgamma(w+1)-lgamma(L-w+1)

RECS=[(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),(5755,3631),(7863,4961),(8917,5626)]
for s in [3,8,12]:
    print(f"=== s={s}  x_s*={RHO*(s+1)-2:.3f} ===")
    for k,d in RECS:
        L=k-1-s; m=d-2
        if L<=0 or m<=0 or m>L: continue
        logC,dist=sigma_count_log(k,d,L,m)
        if logC<-1e200: 
            print(f"  k={k}: dead"); continue
        C_over_muL = logC - L*LOGMU + 1.5*math.log(L)   # log(C*L^1.5/mu^L)
        U = math.exp(logC + L*LOGMU + math.log(L) - logbinom(L,d-2))
        xL=(d-2)-L*RHO
        print(f"  k={k:6d} L={L:6d} m={m:5d} logC={logC:.2f}  C*L^1.5/mu^L=e^{C_over_muL:.3f}={math.exp(C_over_muL):.4f}  U={U:.5f} xL={xL:+.3f}")
    print()
