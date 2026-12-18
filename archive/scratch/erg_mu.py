"""erg_mu.py — numba DP tracking mu_v = mean sigma under count-weighted dist.

Recurrence (normalized): P_{v+1}[sp] = S_v[max(0,sp-g_v+1)] / Z_v,
  S_v[i] = sum_{k>=i} P_v[k],  Z_v = g_v + mu_v  (mu_v = sum sigma P_v[sigma]).
log C(m) = sum_{v=1}^{m-1} log Z_v   (C_1 = 1, f_1 = delta_0).

Grid truncated at H; tail is sub-Gaussian ~ exp(-c sigma^2/m) so
H ~ 4 sqrt(m log m) is ample.
"""
import math
import numpy as np
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)
RHO = 1.0/ALPHA
MU = 1.9318131065
LAM = MU**ALPHA
LOGLAM = math.log(LAM)


@njit(cache=True)
def dp_mu(m, g, H, want_mu=True):
    """g: int64 array length m-1 (g_v for v=1..m-1).
    Returns (logC, mu[1..m], f_final, mean_profile optional)."""
    f = np.zeros(H+1)
    f[0] = 1.0
    S = np.zeros(H+2)      # suffix sums; S[H+1]=0 sentinel
    mu = np.zeros(m+1)
    mu[1] = 0.0
    logC = 0.0
    sig = np.arange(H+1, dtype=np.float64)
    for v in range(1, m):
        gv = int(g[v-1])
        # suffix sums of f into S (S[i]=sum_{k>=i} f[k], i=0..H; S[H+1]=0)
        acc = 0.0
        for i in range(H, -1, -1):
            acc += f[i]
            S[i] = acc
        # mu_v = sum sigma f[sigma]
        muv = 0.0
        for i in range(H+1):
            muv += i * f[i]
        mu[v] = muv
        Z = gv + muv
        logC += math.log(Z)
        # raw[sp] = S[max(0, sp-gv+1)] ; for gv=0 -> S[sp+1] (S[H+1]=0 ok)
        # newf = raw / Z
        for sp in range(H+1):
            lo = sp - gv + 1
            if lo < 0:
                lo = 0
            if lo > H:
                f[sp] = 0.0
            else:
                f[sp] = S[lo] / Z
    # final mu_m
    muv = 0.0
    for i in range(H+1):
        muv += i * f[i]
    mu[m] = muv
    return logC, mu, f.copy()


def compute_g_word(m, L):
    """Exact g-word from pdet_dp.compute_g: g_v=E_{v+1}-E_v, E_v=min(bitlen(3^{v-1}),L)."""
    v = np.arange(1, m+1, dtype=np.float64)
    bl = np.floor(ALPHA*(v-1.0)) + 1.0
    E = np.minimum(bl, float(L))
    return np.diff(E).astype(np.int64)


def compute_g_mech(m):
    """Pure mechanical word g_v = floor(alpha v)-floor(alpha(v-1)), v=1..m-1."""
    v = np.arange(1, m+1, dtype=np.float64)
    return np.diff(np.floor(ALPHA*v)).astype(np.int64)


if __name__ == '__main__':
    import sys, time
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    s = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    # record-like L: use L = round(alpha*m)+const ; flat tail small for s=3 (F_3=0)
    k = int(round(m*ALPHA)) + 4   # so that L = k-1-s ~ alpha m
    L = k - 1 - s
    H = int(4.0*math.sqrt(m*math.log(max(m,3))) + 120)
    g = compute_g_word(m, L)
    t = time.time()
    logC, mu, f = dp_mu(m, g, H)
    print(f"m={m} L={L} H={H} time={time.time()-t:.1f}s")
    print(f"logC={logC:.6f}  resid={logC - m*LOGLAM + 1.5*math.log(m):.6f}")
    # mu stats over second half (skip transient)
    mhalf = m//2
    seg = mu[mhalf:]
    print(f"mu: min={seg.min():.5f} max={seg.max():.5f} mean={seg.mean():.5f}")
    print(f"mu first/last 10:", np.round(mu[max(1,m-10):], 4))
    # check convergence: |mu_v - mu_infty| proxy via running window means
    # autocorrelation / oscillation: std of mu in windows of size ~ m/10
    W = max(50, m//20)
    wins = [seg[i:i+W].mean() for i in range(0, len(seg)-W, W)]
    print("window means of mu:", np.round(wins, 4))
    np.save(f"mu_sturm_{m}_{s}.npy", mu)
    np.save(f"gword_{m}_{s}.npy", g)
