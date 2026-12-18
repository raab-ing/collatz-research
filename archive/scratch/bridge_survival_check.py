"""Bridge survival C(L,w0)/binom(L,w0) * L -> U_s (1/L law).
C(L,w0)=dp[w0]*mu^L ; binom via lgamma. Clearance x_L=w0-L*rho."""
import math, numpy as np
from numba import njit
from math import lgamma, log, exp, floor, sqrt, pi
RHO = math.log(2)/math.log(3)
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2
@njit(cache=True)
def pinned_dp_all(L, MU, RHO):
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
def logbinom(L,w):
    return lgamma(L+1)-lgamma(w+1)-lgamma(L-w+1)
# For fixed L, sweep w0 -> get U(x_L)=C/binom*L vs clearance x_L=w0-L*rho
for L in [2000, 4000]:
    dp=pinned_dp_all(L,MU,RHO); lr=L*RHO
    print('=== L=%d ==='%L)
    # choose w0 so x_L ~ target clearances; print U vs x_L
    seen={}
    for w0 in range(int(lr)+2, int(lr)+14):
        xL=w0-lr
        lb=logbinom(L,w0)
        # C/binom*L = exp(logCw - lb)*L ; logCw=log(dp[w0])+L*log(MU)
        val=exp(math.log(dp[w0])+L*math.log(MU)-lb)*L
        seen[round(xL,2)]=val
    for x in sorted(seen): print('  x_L=%.2f  U=%.4f'%(x,seen[x]))
