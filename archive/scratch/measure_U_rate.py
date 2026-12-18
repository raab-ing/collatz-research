"""Measure bridge-survival convergence rate U(L) -> U_s.
U(L) = C(L,w0)/binom(L,w0) * L, with w0 chosen so clearance x_L = w0 - L*rho ~ x_s^*.
C(L,w0) = dp[w0]*mu^L from pinned_row (irrational boundary, = rational by Lemma BC).
binom(L,w0) = exact binomial coefficient.
Fit U(L) - U_s ~ L^{-beta} to get the Route-A rate gamma.
"""
import math, numpy as np
from numba import njit
from math import comb, lgamma, exp, log

RHO = math.log(2)/math.log(3)
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2

@njit(cache=True)
def pinned_row(L, MU, RHO):
    dp = np.zeros(L+2)
    dp[0] = 1.0
    for t in range(1, L+1):
        nd = np.zeros(L+2)
        thr = int(math.floor(t*RHO)) + 1
        for wp in range(thr, t+1):
            s = 0.0
            if wp <= t-1: s += dp[wp]
            if wp-1 >= 0:   s += dp[wp-1]
            nd[wp] = s / MU
        dp = nd
    return dp

def logC(L,w0):
    # log binom(L,w0)
    return lgamma(L+1)-lgamma(w0+1)-lgamma(L-w0+1)

def Uval(L, xstar):
    # choose w0 = round(L*rho + xstar)
    w0 = int(round(L*RHO + xstar))
    if w0 < 1 or w0 > L: return None
    dp = pinned_row(L, MU, RHO)
    Cscaled = dp[w0]              # C(L,w0)/mu^L
    # U = C/binom * L = (Cscaled*mu^L)/binom * L
    logU = math.log(Cscaled) + L*math.log(MU) + math.log(L) - logC(L,w0)
    return w0, math.exp(logU), w0 - L*RHO   # returns w0, U, actual x_L

if __name__ == '__main__':
    for s in [3, 5, 8]:
        xs = RHO*(s+1) - 2.0
        print(f'=== s={s}  x_s*={xs:.4f} ===')
        prev=None
        for L in [500, 1000, 2000, 4000, 8000]:
            r = Uval(L, xs)
            if r is None: continue
            w0,U,xL = r
            print(f'  L={L:6d} w0={w0} xL={xL:.4f}  U={U:.6f}')
