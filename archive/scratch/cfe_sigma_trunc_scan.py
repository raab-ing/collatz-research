"""cfe_sigma_trunc_scan.py — measure the sigma-truncation threshold H_needed(m)
and the relative error C_H/C vs H.  Establishes the sub-Gaussian tail
exp(-c H^2/m) for the count-weighted running max of the sigma chain.

Usage: python cfe_sigma_trunc_scan.py
"""
import math
import numpy as np


def E_list(k, d, L, m):
    E = []
    for v in range(1, m + 1):
        num = k * (v - 1)
        Dv = (num + d - 1) // d
        if v == 1:
            Dv = max(Dv, 1)
        E.append(min(Dv, L))
    return E


def logC_trunc(k, d, L, m, H):
    """log of # sigma-paths staying in [0,H]; exact up to rescaling."""
    E = E_list(k, d, L, m)
    f = np.zeros(H + 1)
    f[0] = 1.0
    ls = 0.0
    for v in range(1, m):
        gv = E[v] - E[v - 1]
        suff = np.concatenate([[0.0], np.cumsum(f[::-1])[::-1]])
        nf = np.zeros(H + 1)
        for sp in range(H + 1):
            lo = sp - gv + 1
            if lo < 0:
                lo = 0
            if lo <= H:
                nf[sp] = suff[lo]
        f = nf
        mx = f.max()
        if mx > 1e250:
            f /= mx
            ls += math.log(mx)
    return ls + math.log(f.sum())


if __name__ == "__main__":
    for k, d, s in [(401, 253, 3), (149, 94, 3), (5755, 3631, 3), (7863, 4961, 3)]:
        L = k - 1 - s
        m = d - 2
        Hbig = min(int(0.25 * m) + 100, 1500)
        cbig = logC_trunc(k, d, L, m, Hbig)
        conv = None
        for H in [50, 100, 150, 200, 300, 400, 600, 800]:
            if H > Hbig:
                break
            c = logC_trunc(k, d, L, m, H)
            rel = math.exp(c - cbig) - 1
            print(f"k={k:5d} m={m:5d} H={H:4d}: logC={c:.2f} C_H/C-1={rel:+.2e}")
            if abs(rel) < 1e-6 and conv is None:
                conv = H
        print(f"  -> converged(1e-6) at H~{conv}, "
              f"sqrt(m log m)={math.sqrt(m * math.log(m)):.0f}\n")
