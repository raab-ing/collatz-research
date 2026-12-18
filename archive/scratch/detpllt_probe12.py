"""detpllt_probe12.py — RESOLVE: does C(m) really have -3/2, and does sigma-truncation at moderate H lose count?
(a) Truncated count C_H(m) vs exact C(m) for record (401,253) s=7, H=8,12,20,40,80.
(b) The DP for C_H: forbid sigma>H (sigma_{v+1} only allowed <=H; also cap).
(c) Check local exponent of C along the record sequence (m=d-2 grows): is C*m^{3/2}/Lam^m -> const?
"""
import math, json
import numpy as np
ALPHA=math.log(3)/math.log(2); RHO=1/ALPHA
MU=1.9318131065; LAM=MU**ALPHA
def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count_H(E,H):
    """count sigma paths with sigma<=H enforced (sigma_{v+1} in [0,min(sigma+gv-1,H)])."""
    m=len(E); f=[0]*(H+1); f[0]=1
    for v in range(1,m):
        gv=E[v]-E[v-1]
        # f'[sp] = sum_{s>=sp-gv+1, s<=H} f[s], for sp in 0..min(H, H+gv-1)=H
        # suffix sums
        suff=[0]*(H+2)
        for i in range(H,-1,-1): suff[i]=suff[i+1]+f[i]
        nf=[0]*(H+1)
        for sp in range(0,H+1):
            lo=max(0,sp-gv+1)
            if lo<=H: nf[sp]=suff[lo]
        f=nf
    return sum(f)

k,d,s=401,253,7
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
C_exact=None
# exact via big-int dict DP
f={0:1}
for v in range(1,m):
    gv=E[v]-E[v-1]; maxs=max(f); arr=[0]*(maxs+gv+2)
    for sg,c in f.items(): arr[sg]=c
    suff=[0]*(len(arr)+1)
    for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
    nf={}
    for sp in range(0,maxs+gv):
        lo=max(0,sp-gv+1); c=suff[lo]
        if c: nf[sp]=c
    f=nf
C_exact=sum(f.values())
print(f"m={m} exact C={C_exact}")
for H in [6,8,10,12,16,24,40,80]:
    CH=sigma_count_H(E,H)
    print(f"  H={H:3d}: C_H={CH}  C_H/C={CH/C_exact:.6e}")
