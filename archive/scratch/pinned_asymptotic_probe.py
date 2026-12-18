"""Test pinned-count asymptotic C(L,w0) ~ mu^L L^{-3/2} [G0(x_L)+G1(x_L)/L].
Compute Q(L)=C(L,w0)*L^{3/2}/mu^L = dp[w0]*L^{3/2} for record endpoints.
Also binom(L,w0)*L^{1/2}/mu^L (the unconstrained local factor).
See whether Q ~ G0(x_L) + G1(x_L)/L with clean 1/L correction.
"""
import math, numpy as np
from numba import njit
from math import lgamma, exp, log

RHO = math.log(2)/math.log(3)
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2
LOGMU = math.log(MU)

@njit(cache=True)
def rat_row(L, k, d, MU):
    dp = np.zeros(L+2); dp[0]=1.0
    for t in range(1,L+1):
        nd=np.zeros(L+2)
        thr=int(math.floor(t*d/k))+1
        hi=t if t<L+1 else L+1
        for wp in range(thr,hi+1):
            s=0.0
            if wp-1>=0 and wp-1<=t-1: s+=dp[wp-1]
            if wp<=t-1: s+=dp[wp]
            nd[wp]=s/MU
        dp=nd
    return dp

def logbinom(L,w0):
    return lgamma(L+1)-lgamma(w0+1)-lgamma(L-w0+1)

RECS=[(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),(1539,971),(2593,1636),(3647,2301),(4701,2966),(5755,3631),(6809,4296),(7863,4961),(8917,5626)]

if __name__=='__main__':
    for s in [3,5,8]:
        xs=RHO*(s+1)-2.0
        print(f'=== s={s} x_s*={xs:.4f} ===')
        print('   L      w0     xL      Q=C*L^1.5/mu^L   B=binom*L^.5/mu^L   U=C/binom*L')
        for k,d in RECS:
            L=k-1-s; w0=d-2
            if L<50: continue
            dp=rat_row(L,k,d,MU); Csc=dp[w0]
            Q=Csc*(L**1.5)
            # binom scaled: binom*L^0.5/mu^L = exp(logbinom - L*logmu + 0.5 log L)
            B=exp(logbinom(L,w0)-L*LOGMU+0.5*log(L))
            U=Csc*exp(L*LOGMU)/exp(logbinom(L,w0))*L
            xL=w0-L*RHO
            print(f'  {L:6d} {w0:5d} {xL:+.4f}   {Q:10.5f}        {B:10.5f}        {U:.5f}')
