"""Pinned positive-path count C(L,w)/mu^L via scaled DP.
Constraint w_t > t*rho (rho=log_3 2). dp tracks C(t,w)/mu^t.
dp_{t+1}[w'] = (dp_t[w'] + dp_t[w'-1]) / mu  (bit0 keeps w, bit1 raises w).
Then zero states with w' <= (t+1)*rho."""
import math, numpy as np, sys
from numba import njit

RHO = math.log(2)/math.log(3)
MU  = 2.0**(-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)))  # 2^{H2(rho)}
# careful: H2 in bits -> mu=2^{H2}. compute directly:
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2

@njit(cache=True)
def pinned_row(L, MU, RHO):
    dp = np.zeros(L+2)
    dp[0] = 1.0
    for t in range(1, L+1):
        nd = np.zeros(L+2)
        thr = int(math.floor(t*RHO)) + 1   # smallest w with w > t*rho
        # w' ranges thr..t (at most t ones in t steps)
        for wp in range(thr, t+1):
            s = 0.0
            if wp <= t-1: s += dp[wp]      # bit 0: w stays wp (need wp<=t-1 prev max)
            if wp-1 >= 0:   s += dp[wp-1]  # bit 1: w was wp-1
            nd[wp] = s / MU
        dp = nd
    return dp

if __name__ == '__main__':
    print('rho=%.10f  H2=%.8f  mu=%.10f'%(RHO,H2,MU))
    for L in [500, 1000, 2000, 4000]:
        dp = pinned_row(L, MU, RHO)
        # endpoint w0 near rho*L : try w0 = round(rho*L)+offsets, and the "record" w0=d-2 style
        # central endpoint: w0 = floor(L*rho)+c for small clearance c
        base = int(math.floor(L*RHO))
        # print C(L,w0)/mu^L * L^{3/2} for a few clearances
        out=[]
        for c in range(2, 9):
            w0 = base + c
            if w0 < len(dp):
                val = dp[w0] * (L**1.5)
                out.append('c=%d:%.4f'%(c,val))
        print('L=%d  '%L + '  '.join(out))
