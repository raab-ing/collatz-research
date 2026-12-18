"""routeA_kappaq_probe.py — decay of kappa_q(s->y), the q-step killed-walk bridge.
B_q = sum_s 3^{-s} kappa_q(s->y) controls M_Lambda' = sum_q M_q ~ M_r * sum_q B_q/F_min.
If kappa_q ~ q^{-3/2} (meander+return survival), sum_q B_q converges -> M_Lambda' ~ M_r * O(1).
"""
import math, numpy as np
from numba import njit
RHO=math.log(2)/math.log(3); H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
LN3=math.log(3.0)

@njit(cache=True)
def Bq(Lq,q,y):
    # sum_{w_s} 3^{-(w_s-Lq*rho)} * mu^-q * (#q-step killed paths w_s -> w_y)
    # one DP: init d[w_s]=3^{-s} for all valid starts, q steps, read d[w_y].
    L=Lq+q
    wy=int(round(L*RHO+y))
    wlo_all=int(math.floor(Lq*RHO))+1          # s>0 clearance at Lq
    whi_all=Lq+1                               # w_s <= Lq (stay/up only)
    wmax=wy+2
    d=np.zeros(wmax+2)
    for ws in range(wlo_all,whi_all+1):
        s=ws-Lq*RHO
        if wy-ws<0 or wy-ws>q: continue        # #up=wy-ws must be in [0,q]
        d[ws]=math.exp(-s*LN3)
    for p in range(1,q+1):
        t=Lq+p
        wmin=int(math.floor(t*RHO))+1
        nd=np.zeros(wmax+2)
        hi=min(t,wmax)
        for w in range(max(wmin,wlo_all),hi+1):
            v=0.0
            if w<=t-1: v+=d[w]                  # stay
            if w-1>=0: v+=d[w-1]                # up
            nd[w]=v
        d=nd
    return d[wy]/(MU**q)

@njit(cache=True)
def kappa_q(Lq,q,s,y):
    # single bridge s->y for decay check
    L=Lq+q
    ws=int(round(Lq*RHO+s)); wy=int(round(L*RHO+y))
    wlo=ws; whi=wy+2
    d=np.zeros(whi+2); d[ws]=1.0
    for p in range(1,q+1):
        t=Lq+p; wmin=int(math.floor(t*RHO))+1
        nd=np.zeros(whi+2)
        for w in range(max(wmin,wlo),min(t,whi)+1):
            v=0.0
            if w<=t-1 and w<=whi: v+=d[w]
            if w-1>=0: v+=d[w-1]
            nd[w]=v
        d=nd
    return d[wy]/(MU**q)

if __name__=='__main__':
    for Lq in [2000,2001,2002]:
        print('Lq=%d  kappa_q(1->1):'%Lq)
        for q in [5,10,15,20,30,40,50]:
            k=kappa_q(Lq,q,1.0,1.0)
            print('  q=%2d  kappa=%.3e  *q^1.5=%.4f  *q=%.4f'%(q,k,k*q**1.5,k*q))
    print()
    print('B_q (y=1, Lq=2000): q, B_q, B_q*q^1.5')
    Lq=2000
    for q in [1,2,3,5,8,10,15,20,30,40,50]:
        b=Bq(Lq,q,1.0)
        print('  q=%2d  B_q=%.4e  *q^1.5=%.4f'%(q,b,b*q**1.5))
