"""cfe_truncation.py — fraction of C captured by sigma<=H truncation.
Also: does truncated count preserve exponential rate? Measure C_H/C.
"""
import math
from math import comb
import numpy as np

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count(k,d,L,m,H=None,dist=False):
    E=E_list(k,d,L,m); f={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if not f: return (0,{}) if dist else 0
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            if H is not None and sp>H: continue   # TRUNCATE: drop paths exceeding H
            lo=max(0,sp-gv+1)
            if suff[lo]: nf[sp]=suff[lo]
        f=nf
    return (sum(f.values()),f) if dist else sum(f.values())

# NOTE: truncation as coded drops paths that STEP above H, but a path could
# go above H then come back -- those are lost (correct for subset count).
# But also paths currently <=H that later exceed are kept until they exceed.
# This counts paths staying <=H throughout? No -- it counts paths whose
# sigma never exceeds H at any step (since we drop sp>H each step). Correct subset.

RECS=[(149,94),(233,147),(317,200),(401,253),(485,306)]
for k,d in RECS:
    s=3; L=k-1-s; m=d-2
    C=sigma_count(k,d,L,m)
    print(f"(k,d)=({k},{d}) L={L} m={m} logC={math.log(C):.2f}")
    for H in [3,5,8,12,20,30,50]:
        CH=sigma_count(k,d,L,m,H=H)
        print(f"    H={H:3d}: C_H={CH:.4e}  C_H/C={CH/C:.4f}  logratio={math.log(CH/C) if CH>0 else -999:.3f}")
