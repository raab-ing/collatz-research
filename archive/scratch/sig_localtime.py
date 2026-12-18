"""sig_localtime.py — measure boundary local time of sigma-chain:
E[#visits sigma<=j], E[sum_v 3^{-V_v(sigma_v)}], and its convergence.
Also check returns-to-0 frequency (renewal structure).
"""
import math
import numpy as np
from numba import njit

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO; THETA=2*math.pi/27

@njit(cache=True)
def E_list(k,d,L,m):
    E=np.zeros(m+1,dtype=np.int64)
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E[v]=min(Dv,L)
    return E

@njit(cache=True)
def sigma_moments(k,d,L,m,H):
    """forward DP carrying count cc and moments:
       n0=sum 1[sig<=j] for j=0..5 accumulated? too many; carry:
       loc[j] = expected #visits to sigma==j  (j=0..5)
       Tloc = sum_v 3^{-V_v(sig)}  (the twist exponent)
    We carry per-state: count cc[sig], and for the FUNCTIONAL we need
    prod-weighted sums -> carry complex mass like before but ALSO
    first moments of the additive functional.
    Simpler: carry count cc[sig] and additive-functional mass:
       for each state sig, mass M[sig] = sum over paths of (sum_v w_v(sig_v)).
    That's a first-moment recursion: M'[sp] = sum_{pred} [ M[pred] + w_{v+1}(sp)*cc[pred] ]
    where w_{v+1}(sp)=3^{-V_{v+1}(sp)}.
    Also second moment for variance? carry S2 similarly.
    """
    E=E_list(k,d,L,m)
    N=H+1
    cc=np.zeros(N); cc[0]=1.0
    # additive functional A = sum_v wv(sig_v), wv(sig)=3^{-V_v(sig)}
    # M1[sig] = sum over paths reaching sig of A(path so far)
    # M2[sig] = sum of A^2
    M1=np.zeros(N); M2=np.zeros(N)
    # v=1: sig=0, A contribution w_1(0)
    Ev=E[1]; V=(1-1)-(Ev-0-1)*RHO; w1=3.0**(-V)
    M1[0]=w1*cc[0]; M2[0]=w1*w1*cc[0]
    # also track visit counts to sigma<=5 via extra arrays? use M-visits:
    # carry Vst[j][sig]? too heavy; instead track total visits to sigma==j via
    # separate moment: N[j] = expected #visits to state j. Carry per-state
    # count of visits: this is like a 'local time' -- do it by carrying
    # arrays LV[j] as functionals. Simplify: report E[#visits sig<=3] via
    # carrying three functionals is complex; instead we carry the SUM over
    # v of indicator via augmenting state? Skip: use Tloc only + final dist.
    for v in range(1,m):
        gv=E[v+1]-E[v]
        Nn=H+gv+3
        # suffix sums of cc, M1, M2 over sigma
        scc=np.zeros(Nn); sM1=np.zeros(Nn); sM2=np.zeros(Nn)
        for s in range(N):
            scc[s]=cc[s]; sM1[s]=M1[s]; sM2[s]=M2[s]
        for i in range(Nn-2,-1,-1):
            scc[i]+=scc[i+1]; sM1[i]+=sM1[i+1]; sM2[i]+=sM2[i+1]
        ncc=np.zeros(N); nM1=np.zeros(N); nM2=np.zeros(N)
        Ev1=E[v+1]; hi=min(H,H+gv-1)
        for sp in range(0,hi+1):
            lo=sp-gv+1
            if lo<0: lo=0
            # predecessor mass aggregates
            Pc=scc[lo]; P1=sM1[lo]; P2=sM2[lo]
            # new state's own weight w_{v+1}(sp)=3^{-V_{v+1}(sp)}
            V=(v+1-1)-(Ev1-sp-1)*RHO; w=3.0**(-V)
            ncc[sp]=Pc
            # A_new = A_pred + w ; sum A_new = P1 + w*Pc ; sum A_new^2 = P2 + 2w P1 + w^2 Pc
            nM1[sp]=P1 + w*Pc
            nM2[sp]=P2 + 2.0*w*P1 + w*w*Pc
        cc=ncc; M1=nM1; M2=nM2
    C=cc.sum()
    ET1=M1.sum()/C
    # E[A^2] -> Var
    EA2=M2.sum()/C
    return C, ET1, EA2-ET1*ET1

for (k,d,s) in [(149,94,3),(233,147,3),(317,200,3),(485,306,3)]:
    L=k-1-s; w0=d-2; m=w0
    H=int(3*math.sqrt(m))+5
    C,ET1,Var=sigma_moments(k,d,L,m,H)
    print(f"({k},{d}) s={s} m={m}: E[Tloc]={ET1:.4f} Var={Var:.4f} sd={math.sqrt(max(Var,0)):.4f}  (twist angle pi/18*ET1={math.pi/18*ET1:.4f})")
