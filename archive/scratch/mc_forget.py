"""mc_forget.py — measure orbit-forgetting rate of truncated survival cocycle.

Two different initial survival vectors S,S' under the SAME Sturmian g-word.
Distance d_v = ||S_v - S'_v||_inf (or W1-ish).  Fit log d vs v (exponential?)
and log d vs log v (polynomial?).  Vary K.
"""
import numpy as np, math, sys
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)
@njit(cache=True)
def garr(m):
    out = np.empty(m, dtype=np.int64)
    for v in range(m):
        phi = (ALPHA*v) % 1.0   # g_{v+1} uses phi_v = {alpha v}
        out[v] = 2 if phi >= 2.0-ALPHA else 1
    return out

@njit(cache=True)
def stepS(S, gv, K):
    # S[0]=1 fixed; compute J suffix sums and next S
    J = np.zeros(K+2)
    J[0] = 1.0
    acc = 0.0
    for u in range(K, 0, -1):
        acc += S[u]
        J[u] = acc
    mu = acc  # sum_{u>=1} S(u)
    Z = gv + mu
    Sn = np.empty(K+1)
    Sn[0] = 1.0
    for t in range(1, K+1):
        a = t - gv + 1
        if a <= 0:
            Sn[t] = (1.0 + mu) / Z
        elif a > K:
            Sn[t] = 0.0
        else:
            Sn[t] = J[a] / Z
    return Sn

@njit(cache=True)
def run_pair(K, m, seed=0):
    g = garr(m)
    S1 = np.empty(K+1); S1[0]=1.0
    S2 = np.empty(K+1); S2[0]=1.0
    # init1: geometric-ish survival; init2: different
    for t in range(1, K+1):
        S1[t] = math.exp(-0.3*t)
        S2[t] = 1.0/(1.0+0.5*t)
    ds = np.empty(m//1000)
    idx = 0
    for v in range(m):
        gv = g[v]
        S1 = stepS(S1, gv, K)
        S2 = stepS(S2, gv, K)
        if (v+1) % 1000 == 0:
            d = 0.0
            for t in range(1, K+1):
                dd = abs(S1[t]-S2[t])
                if dd > d: d = dd
            ds[idx] = d; idx += 1
    return ds

if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv)>1 else 200000
    for K in (10, 20, 40, 60):
        ds = run_pair(K, m)
        vs = np.arange(1000, m+1, 1000)
        print(f"K={K} raw ds:", " ".join(f"{d:.1e}" for d in ds[::max(1,len(ds)//8)]))
        good = (ds > 0) & np.isfinite(ds)
        if good.sum() < 5:
            print(f"K={K}: underflowed/degenerate, good={good.sum()}")
            continue
        vsg = vs[good]; dsg = ds[good]
        pl = np.polyfit(np.log(vsg), np.log(dsg), 1)[0]
        el = np.polyfit(vsg, np.log(dsg), 1)[0]
        print(f"K={K}: d_first={ds[0]:.3e} d_end={ds[-1]:.3e}  "
              f"poly slope={pl:.3f}  exp slope={el:.3e}  (per-step rate {-el:.3e})")
