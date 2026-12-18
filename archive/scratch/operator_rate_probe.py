"""operator_rate_probe.py — verify structure of count-weighted P_v and probe convergence.

Objects:
  P_v : count-weighted dist, P_{v+1}[sp] = S_v[sp-g_v+1]/Z_v, Z_v=g_v+mu_v,
        mu_v = sum sigma P_v[sigma] = sum_{t>=1} S_v(t).
  Q_v : uniform-successor Markov chain marginal, Q_{v+1}[sp] = sum_{s>=sp-g_v+1} Q_v[s]/(s+g_v).
        (bona fide Markov chain in QP env; Q_1 = delta_0)

Checks:
  1. P_v monotone nonincreasing for v>=2.
  2. P_v vs Q_v means mu_v vs nu_v — how different? rates?
  3. survival-function W1 distance between P_v at nearby times / convergence.
  4. affine pgf recursion spot-check.
"""
import math, numpy as np
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)

def gword(m):
    """g_v = 2 iff {alpha(v-1)} >= 2-alpha, v=1..m-1 -> array len m-1."""
    v = np.arange(1, m+1, dtype=np.float64)
    phi = (ALPHA*(v-1.0)) % 1.0
    return (phi >= 2.0-ALPHA).astype(np.int64) + 1  # g in {1,2}

@njit(cache=True)
def dp_both(m, g, H):
    """Simultaneously evolve P_v (count-weighted) and Q_v (uniform-successor)."""
    P = np.zeros(H+1); P[0] = 1.0
    Q = np.zeros(H+1); Q[0] = 1.0
    out_muP = np.zeros(m+1); out_muQ = np.zeros(m+1)
    out_S = np.zeros((m+1, H+1))   # survival S_v(t)=P_v(sigma>=t), store every chk? too big; store sparse
    mono_viol = np.zeros(m+1)
    for v in range(1, m):
        gv = int(g[v-1])
        # means
        muP = 0.0; muQ = 0.0
        for i in range(H+1):
            muP += i*P[i]; muQ += i*Q[i]
        out_muP[v] = muP; out_muQ[v] = muQ
        # monotonicity check of P (v>=2)
        if v >= 2:
            for i in range(1, H+1):
                if P[i] > P[i-1] + 1e-15:
                    mono_viol[v] += 1.0
        Z = gv + muP
        # suffix sums of P
        SP = np.zeros(H+2)
        acc = 0.0
        for i in range(H, -1, -1):
            acc += P[i]; SP[i] = acc
        # new P
        for sp in range(H+1):
            lo = sp - gv + 1
            if lo < 0: lo = 0
            if lo > H: Pn = 0.0
            else: Pn = SP[lo]/Z
            P[sp] = Pn
        # Q update: Q_{v+1}[sp] = sum_{s>=sp-gv+1} Q[s]/(s+gv)
        # need weighted suffix: T[i]=sum_{s>=i} Q[s]/(s+gv)
        T = np.zeros(H+2)
        acc = 0.0
        for i in range(H, -1, -1):
            acc += Q[i]/(i+gv); T[i] = acc
        for sp in range(H+1):
            lo = sp - gv + 1
            if lo < 0: lo = 0
            if lo > H: Q[sp] = 0.0
            else: Q[sp] = T[lo]
    # final means
    muP = 0.0; muQ = 0.0
    for i in range(H+1):
        muP += i*P[i]; muQ += i*Q[i]
    out_muP[m] = muP; out_muQ[m] = muQ
    return out_muP, out_muQ, mono_viol, P.copy(), Q.copy()

if __name__ == '__main__':
    m = 40000
    H = int(4*math.sqrt(m*math.log(m)) + 150)
    g = gword(m)
    print("g counts:", np.bincount(g))
    muP, muQ, mono, Pf, Qf = dp_both(m, g, H)
    print("mono violations (count of steps with any violation):", int(mono.sum()), "max per step:", mono.max())
    # compare means in second half
    seg = slice(m//2, m)
    print("muP range:", muP[seg].min(), muP[seg].max(), "mean", muP[seg].mean())
    print("muQ range:", muQ[seg].min(), muQ[seg].max(), "mean", muQ[seg].mean())
    print("muP-muQ stats: mean", (muP[seg]-muQ[seg]).mean(), "std", (muP[seg]-muQ[seg]).std(),
          "max", np.abs(muP[seg]-muQ[seg]).max())
    # save
    np.save("op_muP.npy", muP); np.save("op_muQ.npy", muQ); np.save("op_g.npy", g)
    # rate of muP convergence: |mu_v - running median| decay? Fit log-log of |muP - smooth|
    # Use a local regression proxy: compare muP[v] to muP at phase-matched later times is hard;
    # instead measure |muP[v]-muP[v+Delta]| averaged -> effective oscillation amplitude.
    # Simpler: detrend by window mean and look at residual decay vs v.
    v = np.arange(1, m+1)
    # windowed mean with window ~ local period estimate; use rolling mean width W
    W = 2000
    kern = np.ones(W)/W
    trend = np.convolve(muP, kern, mode='same')
    resid = muP - trend
    # resid should ~ quasi-periodic oscillation, not decay. Instead measure approach:
    # muP[v] - M(phi_v): need M. Estimate M by averaging muP over a full "phase cycle".
    # phi_v = {alpha(v-1)}; bin by phi.
    phi = (ALPHA*(v-1.0)) % 1.0
    NB = 400
    idx = np.minimum((phi*NB).astype(int), NB-1)
    Mbin = np.zeros(NB); cnt = np.zeros(NB)
    for i in range(m//2, m):
        Mbin[idx[i]] += muP[i+1]; cnt[idx[i]] += 1   # muP[1:] aligns with v=1..m
    Mbin = np.where(cnt>0, Mbin/np.maximum(cnt,1), np.nan)
    # fill nan by interp
    good = ~np.isnan(Mbin)
    Mbin = np.interp(np.arange(NB), np.where(good)[0], Mbin[good])
    Mv = Mbin[idx]
    delta = muP[1:] - Mv
    dd = np.abs(delta[m//2:])
    vv = v[m//2:]
    for a,b in [(m//2, int(0.6*m)), (int(0.6*m), int(0.8*m)), (int(0.8*m), m)]:
        segd = np.abs(delta[a:b]); segv = v[a:b]
        print(f"  v in [{a},{b}): median|delta|={np.median(segd):.3e}")
    # log-log slope estimate over whole second half using binned medians
    edges = np.geomspace(m//4, m, 12).astype(int)
    xs=[];ys=[]
    for a,b in zip(edges[:-1],edges[1:]):
        xs.append(math.sqrt(a*b)); ys.append(np.median(np.abs(delta[a:b])))
    xs=np.array(xs); ys=np.array(ys)
    A=np.polyfit(np.log(xs),np.log(ys),1)
    print("log-log slope of median|mu-M| vs v:", A[0])
    np.save("op_Mbin.npy", Mbin)
    print("final Pf[:12]", np.round(Pf[:12],4))
    print("final Qf[:12]", np.round(Qf[:12],4))
