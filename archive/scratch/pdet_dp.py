"""pdet_dp.py — fast normalized DP for the FROZEN-environment sigma chain.

C(m,L) = #{ sigma_1=0 ; sigma_{v+1} in {0,...,sigma_v+g_v-1}, v=1..m-1 },
  g_v = E_{v+1}-E_v,  E_v = min(bitlen(3^{v-1}), L) = min(floor(alpha*(v-1))+1, L),
  sigma_m summed freely.

DP: f_{v+1}[sp] = suffix_v[max(0, sp-g_v+1)]  where suffix_v[i]=sum_{k>=i} f_v[k].
   (sigma'=sp reachable from sigma iff sp <= sigma+gv-1  <=>  sigma >= sp-gv+1.)
Normalized per step (divide by max) -> track log C.
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)   # log2 3 = 1.5849625007...
RHO = 1.0/ALPHA
MU = 1.9318131065
LAM = MU**ALPHA
LOGLAM = math.log(LAM)

def compute_g(m, L):
    """g[0..m-2] = g_1..g_{m-1} (0-based): g_v = E_{v+1}-E_v."""
    v = np.arange(1, m+1, dtype=np.float64)   # v-1 = 0..m-1
    bl = np.floor(ALPHA*(v-1.0)) + 1.0        # bitlen(3^{v-1})
    E = np.minimum(bl, float(L))              # E[i] = E_{i+1}, i=0..m-1
    return np.diff(E).astype(np.int64)        # length m-1: g_v = E_{v+1}-E_v

def step(f, gv, H):
    """one transition with gap gv. f on grid 0..H. returns nf on 0..H."""
    # suffix sums S_true[i] = sum_{k>=i} f[k], i=0..H ; extend S_true[H+1]=0
    rev = np.cumsum(f[::-1])[::-1]            # length H+1, rev[i]=S_true[i]
    S = np.empty(H+2); S[:H+1] = rev; S[H+1] = 0.0
    sp = np.arange(H+1)
    lo = np.maximum(0, sp - gv + 1)           # in 0..H+1
    nf = S[lo]
    return nf

def logC(m, L, H=None, g_override=None, ret_dist=False):
    if H is None:
        H = int(3.0*math.sqrt(m*math.log(max(m,3))) + 80)
    g = compute_g(m, L) if g_override is None else np.asarray(g_override, dtype=np.int64)
    assert len(g) == m-1, (len(g), m-1)
    f = np.zeros(H+1); f[0] = 1.0
    logn = 0.0
    for gv in g:
        nf = step(f, int(gv), H)
        mx = nf.max()
        if mx == 0.0:
            return -math.inf, None
        nf /= mx
        logn += math.log(mx)
        f = nf
    logCval = logn + math.log(f.sum())
    if ret_dist:
        return logCval, f
    return logCval, None

if __name__ == '__main__':
    # Catalan check: all g=2, m states -> count should be Catalan_m
    for m in [5, 10, 20, 50]:
        H = 4*m + 50
        g = np.full(m-1, 2, dtype=np.int64)
        lc, _ = logC(m, 10**9, H=H, g_override=g)   # L huge -> no clamp
        cat = math.lgamma(2*m+1)-math.lgamma(m+1)-math.lgamma(m+2)
        print(f"m={m}: logC={lc:.6f} logCat_m={cat:.6f} diff={lc-cat:.2e}")
