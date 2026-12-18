"""cfe_U_linearity.py — is U(L)=C/binom*L exactly U_s + a_s/L ?
Check if U*L is linear in L across records (fixed s). Also U vs 1/L fit residual.
"""
import math
from math import lgamma, log, exp
import numpy as np

RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU=2.0**H2; LOGMU=math.log(MU)

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_logC(k,d,L,m):
    E=E_list(k,d,L,m); f={0:1.0}; logscale=0.0
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if not f: return -1e300
        maxs=max(f); arr=np.zeros(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=np.zeros(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]>0: nf[sp]=suff[lo]
        f=nf
        mx=max(f.values())
        if mx>1e200: f={s:c/mx for s,c in f.items()}; logscale+=math.log(mx)
    return logscale+math.log(sum(f.values()))

def logbinom(L,w): return lgamma(L+1)-lgamma(w+1)-lgamma(L-w+1)

RECS=[(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306)]
for s in [3,5,8]:
    print(f"=== s={s} ===")
    Us=[];Ls=[]
    for k,d in RECS:
        L=k-1-s;m=d-2
        if L<=0 or m<=0 or m>L: continue
        logC=sigma_logC(k,d,L,m)
        logU=logC - logbinom(L,d-2) + math.log(L)
        U=math.exp(logU)
        Us.append(U);Ls.append(L)
        print(f"  k={k:4d} L={L:4d}: U={U:.6f}  U*L={U*L:.4f}  U-1/L={U-1/L:.6f}")
    # fit U = a + b/L ; residual
    x=np.array([1.0/L for L in Ls]); y=np.array(Us)
    A=np.vstack([np.ones_like(x),x]).T
    coef,res,_,_=np.linalg.lstsq(A,y,rcond=None)
    pred=A@coef
    rms=np.sqrt(np.mean((y-pred)**2))
    print(f"  fit U={coef[0]:.6f}+{coef[1]:.4f}/L  rms={rms:.2e}  maxres={np.max(np.abs(y-pred)):.2e}")
    # fit U = a + b/L + c/L^2 ; residual
    A2=np.vstack([np.ones_like(x),x,x**2]).T
    coef2,res2,_,_=np.linalg.lstsq(A2,y,rcond=None)
    pred2=A2@coef2
    print(f"  fit +c/L^2: rms={np.sqrt(np.mean((y-pred2)**2)):.2e}")
    print()
