"""Verify the EXACT identity  C(L,w0) = mu^L * u_c^{-x_c} * q_L(0,x_c).

C(L,w0): number of positive paths (pinned count), computed by
pinned_profile_check.pinned_dp_all (counts scaled so that the returned
dp[w] equals C(L,w)/mu^L  --  we multiply back by mu^L).

q_L(0,y): killed pinned probability of the zero-mean walk
    S_t = j_t - t*rho,  j_t ~ Bin(t,rho) up-count,
steps {+(1-rho) w.p. rho, -rho w.p. 1-rho}, killed when S_t <= 0
(i.e. j_t <= t*rho), evaluated at endpoint clearance y = w0 - L*rho.
Computed by killed_pinned_dp.run_dp (real-arithmetic DP, n <= ~1050
because mu^L overflows float64 beyond that; q itself is fine).

Identity: every positive path to w0 has weight rho^{w0}(1-rho)^{L-w0}
under the rho-walk, and rho^{w0}(1-rho)^{L-w0} = mu^{-L} u_c^{x_c}
EXACTLY, so  C = mu^L u_c^{-x_c} q_L(0,x_c).
"""
import math, sys
import numpy as np
sys.path.insert(0, '.')
from pinned_profile_check import pinned_dp_all, MU, UC, RHO
from killed_pinned_dp import run_dp, V_asc


def main():
    print('rho=%.16f  mu=%.16f  u_c=%.16f' % (RHO, MU, UC))
    worst = 0.0
    for L in [200, 400, 600, 800, 1000, 1054]:
        dp = pinned_dp_all(L, MU, RHO)
        _, _, dist = run_dp(L, RHO, 0.0)
        base = L * RHO
        w_lo = int(math.ceil(base))
        print('L=%d  (mu^L=%.3e)' % (L, MU ** L))
        for w0 in range(w_lo, w_lo + 8):
            xc = w0 - base
            Cval = dp[w0] * (MU ** L)
            q = dist[w0]
            if q <= 0 or Cval <= 0:
                continue
            ident = Cval / ((MU ** L) * (UC ** (-xc)) * q)
            M = q * (L ** 1.5) / V_asc(xc)
            worst = max(worst, abs(ident - 1.0))
            print('  w0=%d xc=%8.4f  C=%.4e q=%.4e  C/(mu^L u_c^-x q)=%.10f  M_L=%.4f'
                  % (w0, xc, Cval, q, ident, M))
    print('worst |ident-1| = %.3e' % worst)


if __name__ == '__main__':
    main()
