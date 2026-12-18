"""Measure U(L)=C(L,w0)/binom(L,w0)*L along ACTUAL records (k,d), fixed s.
L=k-1-s, w0=d-2. Rational boundary k*w>t*d. DP scaled by mu^t.
Fit U(L)-U_s ~ L^{-beta} -> Route A rate gamma.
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
    # dp[w] = C(t,w)/mu^t ; constraint k*w > t*d i.e. w > t*d/k
    dp = np.zeros(L+2)
    dp[0] = 1.0
    for t in range(1, L+1):
        nd = np.zeros(L+2)
        # smallest w with k*w > t*d  -> w > t*d/k
        thr = int(math.floor(t*d/k)) + 1
        # w' in [thr, t]  (at most t up-steps in t steps -> w'<=t)
        hi = t if t < L+1 else L+1
        for wp in range(thr, hi+1):
            s = 0.0
            # predecessor w-1 (up-step) and w (stay), from time t-1 states
            if wp-1 >= 0 and wp-1 <= t-1: s += dp[wp-1]
            if wp <= t-1:              s += dp[wp]
            nd[wp] = s / MU
        dp = nd
    return dp

def logbinom(L,w0):
    return lgamma(L+1)-lgamma(w0+1)-lgamma(L-w0+1)

def U_for(k,d,s):
    L = k-1-s
    w0 = d-2
    if L<=0 or w0<=0 or w0>L: return None
    dp = rat_row(L,k,d,MU)
    Csc = dp[w0]                 # C(L,w0)/mu^L
    if Csc<=0: return (L,w0,0.0,None)
    logU = math.log(Csc) + L*LOGMU + math.log(L) - logbinom(L,w0)
    U = math.exp(logU)
    # actual clearance x_L = w0 - L*rho
    xL = w0 - L*RHO
    return (L,w0,U,xL)

RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),(1539,971),(2593,1636),(3647,2301),(4701,2966),(5755,3631),(6809,4296),(7863,4961),(8917,5626)]

if __name__=='__main__':
    for s in [3,5,8,12]:
        xs = RHO*(s+1)-2.0
        print(f'=== s={s}  x_s*={xs:.4f} ===')
        for k,d in RECS:
            r=U_for(k,d,s)
            if r is None: continue
            L,w0,U,xL=r
            if L<50: continue
            print(f'  k={k:6d} L={L:6d} w0={w0} xL={xL:+.4f}  U={U:.6f}')
