"""pdet_logdp.py — log-space DP for the frozen-environment sigma chain.

Avoids the float drift of the normalized DP (pdet_dp.logC) at large m.
Stores lf = log f ; each step needs suffix logsumexp:
   lnf[sp] = logsumexp_{sigma >= lo(sp)} lf[sigma],  lo=max(0,sp-gv+1)
computed via np.logaddexp.accumulate on the reversed array (vectorized).

logC = logsumexp(lf_m)  (sum over final sigma_m, all reachable).
"""
import math
import numpy as np
from pdet_dp import compute_g, ALPHA, LOGLAM

NEG = -np.inf

def logC_logspace(m, L, H=None, g_override=None):
    if H is None:
        H = int(3.2*math.sqrt(m*math.log(max(m,3))) + 80)
    g = compute_g(m, L) if g_override is None else np.asarray(g_override, dtype=np.int64)
    assert len(g) == m-1, (len(g), m-1)
    lf = np.full(H+1, NEG)
    lf[0] = 0.0
    for gv in g:
        # suffix logsumexp S[i] = logsumexp_{sigma>=i} lf[sigma]
        S = np.logaddexp.accumulate(lf[::-1])[::-1]
        # lnf[sp] = S[lo(sp)], lo=max(0,sp-gv+1); S has length H+1, index H = empty? need guard
        # lo in [0,H]; S[H]=lf[H] (only sigma=H term). For lo=H it's fine.
        sp = np.arange(H+1)
        lo = np.maximum(0, sp - int(gv) + 1)
        lo = np.minimum(lo, H)
        lnf = S[lo]
        lf = lnf
        # safety: if all -inf -> dead
        if not np.isfinite(lf).any():
            return NEG, None
    # logC = logsumexp over all sigma_m
    mx = lf.max()
    logCval = mx + math.log(np.exp(lf - mx).sum())
    return logCval, lf

def resid(m, L, H=None):
    lc, _ = logC_logspace(m, L, H=H)
    return lc - m*LOGLAM + 1.5*math.log(m), lc

if __name__ == '__main__':
    import sys, time
    # Catalan check: all g=2 -> count = Catalan_{m-1}? verify vs pdet_dp.logC
    for m in [10, 50, 200]:
        H = 4*m + 50
        g = np.full(m-1, 2, dtype=np.int64)
        lc, _ = logC_logspace(m, 10**9, H=H, g_override=g)
        cat = math.lgamma(2*m+1)-math.lgamma(m+1)-math.lgamma(m+2)
        print(f"m={m}: logC_log={lc:.8f} logCat={cat:.8f} diff={lc-cat:.2e}")
    # timing / verify a record
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    k = int(sys.argv[2]) if len(sys.argv) > 2 else int(round(m*ALPHA))
    L = k - 4
    t = time.time()
    r, lc = resid(m, L)
    print(f"m={m} L={L}: resid={r:.6f} logC={lc:.4f} ({time.time()-t:.1f}s)")
