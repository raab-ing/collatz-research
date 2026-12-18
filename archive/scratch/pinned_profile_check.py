"""Pinned-count profile check: C(L,w0) vs mu^L L^{-3/2} u_c^{-x} V_asc(x).

C(L,w0) = ballotPosWeight(L,w0): # binary words length L, prefix up-count
w_t >= floor(t*rho)+1 (survival), total w_L = w0.  (At CF records this equals
the rational-boundary count; here we use the irrational boundary directly —
the profile is k-independent in the limit.)

DP: dp[w] = C(t,w)/mu^t  (normalized each step by mu)  -> dp_L[w0]*L^1.5 ~ profile.
Actually pinned_count_dp2 normalizes by MU each step: dp[w]=C(t,w)/mu^t.
Then C*L^1.5/mu^L = dp[w0]*L^1.5.

We tabulate y = dp[w0]*L^1.5 against clearance x_L = w0 - floor(L*rho)
(integer) and continuous clearance xc = w0 - L*rho, and compare to
profile P(x) = u_c^{-x} * V_asc(x).
"""
import math, numpy as np, sys, os
from numba import njit

RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU=2.0**H2
UC=RHO/(1-RHO)   # u_c = 1.7095112914
_SCR=os.path.dirname(os.path.abspath(__file__))
def V_asc(x):
    v=np.load(os.path.join(_SCR,'V_renewal_grid.npy')); return float(np.interp(x,v[0],v[1]))

@njit(cache=True)
def pinned_dp_all(L,MU,RHO):
    dp=np.zeros(L+2); dp[0]=1.0
    for t in range(1,L+1):
        nd=np.zeros(L+2); thr=int(math.floor(t*RHO))+1
        for wp in range(thr,t+1):
            s=0.0
            if wp<=t-1: s+=dp[wp]
            s+=dp[wp-1]
            nd[wp]=s/MU
        dp=nd
    return dp

if __name__=='__main__':
    for L in [800,1600,3200]:
        dp=pinned_dp_all(L,MU,RHO); lr=L*RHO
        print('=== L=%d  mu=%.6f  u_c=%.6f ==='%(L,MU,UC))
        print('  x_L(int)  xc(w0-Lrho)  C*L^1.5/mu^L   /[u_c^-x V_asc(xc)]')
        for w0 in range(int(lr)+1,int(lr)+14):
            xL=w0-int(math.floor(lr)); xc=w0-lr
            val=dp[w0]*(L**1.5)
            prof=(UC**(-xc))*V_asc(xc)
            print('   %3d   %7.3f   %10.5f        %8.4f'%(xL,xc,val,val/prof if prof>0 else float('nan')))
