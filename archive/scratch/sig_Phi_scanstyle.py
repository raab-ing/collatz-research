"""Sigma-chain DP but normalize cc,cr,ci ALL by count-total S (scan-style),
then Phi=(sum cr+i ci)/(sum cc). Tests whether modulus-normalization caused drift.
"""
import math, sys
import numpy as np
from numba import njit

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO; THETA=2*math.pi/27

@njit(cache=True)
def E_arr(k,d,L,m):
    E=np.zeros(m+1,dtype=np.int64)
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E[v]=min(Dv,L)
    return E

@njit(cache=True)
def phi_scanstyle(k,d,L,m,H):
    E=E_arr(k,d,L,m)
    cc=np.zeros(H+1); cr=np.zeros(H+1); ci=np.zeros(H+1)
    cc[0]=1.0
    Ev=E[1]; V=(1-1)-(Ev-0-1)*RHO; ang=-THETA*(3.0**(-V))
    cr[0]=math.cos(ang); ci[0]=math.sin(ang)
    for v in range(1,m):
        gv=E[v+1]-E[v]; N=H+gv+3
        scc=np.zeros(N); scr=np.zeros(N); sci=np.zeros(N)
        for i in range(N):
            if i<=H: scc[i]=cc[i]; scr[i]=cr[i]; sci[i]=ci[i]
        for i in range(N-2,-1,-1):
            scc[i]+=scc[i+1]; scr[i]+=scr[i+1]; sci[i]+=sci[i+1]
        ncc=np.zeros(H+1); ncr=np.zeros(H+1); nci=np.zeros(H+1)
        hi=min(H,H+gv-1); Ev1=E[v+1]; S=0.0
        for sp in range(0,hi+1):
            lo=sp-gv+1
            if lo<0: lo=0
            ncc[sp]=scc[lo]; S+=scc[lo]
            V=(v+1-1)-(Ev1-sp-1)*RHO; ang=-THETA*(3.0**(-V))
            fr=math.cos(ang); fi=math.sin(ang)
            xr=scr[lo]; xi=sci[lo]
            ncr[sp]=xr*fr-xi*fi; nci[sp]=xr*fi+xi*fr
        if S<=0.0: return 0.0,0.0
        inv=1.0/S
        for i in range(H+1):
            cc[i]=ncc[i]*inv; cr[i]=ncr[i]*inv; ci[i]=nci[i]*inv
    # Phi = (sum cr + i sum ci)/(sum cc)
    Sc=0.0; Sr=0.0; Si=0.0
    for i in range(H+1):
        Sc+=cc[i]; Sr+=cr[i]; Si+=ci[i]
    if Sc==0.0: return 0.0,0.0
    return Sr/Sc, Si/Sc

def upper_records(max_weight,max_length):
    rows=[];best=None
    for weight in range(1,max_weight+1):
        length=math.ceil(weight*ALPHA)
        if length<=weight*ALPHA: length+=1
        eps=length-weight*ALPHA
        if best is None or eps<best: best=eps; rows.append((length,weight))
    return [r for r in rows if r[0]<=max_length]

if __name__=='__main__':
    recs=upper_records(200000,400000); kd={k:d for (k,d) in recs}
    for k in [125743,301994]:
        d=kd[k]; s=3; L=k-1-s; m=d-2; H=int(5.0*math.sqrt(m))+8
        re,im=phi_scanstyle(k,d,L,m,H)
        print(f'k={k} m={m}: scanstyle Phi={re:.6f}{im:+.6f}j')
    print('scan targets: k=125743 -> -0.396485-0.211722j ; k=301994 -> -0.396395-0.211609j')
    print('modulus-DP gave k=301994 -> -0.396244-0.210987j')
