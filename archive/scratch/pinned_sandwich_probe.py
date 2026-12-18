"""Probe (iii): pinned ratio band.  U(x_L)=C(L,w0)/binom(L,w0)*L vs clearance.
Check U is ~linear in x_L (V-profile) and estimate the two-sided band.
Also (i) q_n*sqrt(n) crude bounds sanity."""
import math, numpy as np
from math import lgamma, log, exp, floor, sqrt, pi
RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU=2.0**H2
from numba import njit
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
def logbinom(L,w): return lgamma(L+1)-lgamma(w+1)-lgamma(L-w+1)
# E[H+] ~ 0.2894 -> V(x)~x/0.2894 ~3.456x ; U~V/E[H+]?? measure slope
# Sweep clearances densely at large L, fit U = a + b*x_L
L=6000
dp=pinned_dp_all(L,MU,RHO); lr=L*RHO
xs=[];Us=[]
for w0 in range(int(lr)+2,int(lr)+30):
    xL=w0-lr
    if xL<0.2: continue
    val=exp(math.log(dp[w0])+L*math.log(MU)-logbinom(L,w0))*L
    xs.append(xL); Us.append(val)
xs=np.array(xs); Us=np.array(Us)
# linear fit U ~ a + b x
A=np.vstack([np.ones_like(xs),xs]).T
coef,res,_,_=np.linalg.lstsq(A,Us,rcond=None)
print('L=%d  U ~ %.4f + %.4f*x_L   (resid rms=%.4f)'%(L,coef[0],coef[1],np.sqrt(res[0]/len(xs)) if len(res) else 0))
print('slope b=%.4f  vs 1/E[H+]=%.4f  vs doc U_s slope ~2.18/s'%(coef[1],1/0.2894))
print('x_L range %.2f..%.2f, U range %.3f..%.3f'%(xs.min(),xs.max(),Us.min(),Us.max()))
# ratio U/V(x) using V~x/E[H+] -> check constancy of U/(x_L)
print('U/x_L stats: mean=%.4f std=%.4f (should be ~const if pure linear)'%(np.mean(Us/xs),np.std(Us/xs)))
