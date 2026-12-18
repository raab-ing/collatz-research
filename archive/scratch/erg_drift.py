"""erg_drift.py — detect a -C/v drift in mu_v (Sturmian) via block means.

The quasi-periodic oscillation averages out over blocks; fit block-mean(mu)
vs 1/v_center.  A nonzero slope = systematic drift -> source of -3/2 log m.
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)

def block_analysis(m, s=3, B=2000):
    mu = np.load(f"mu_sturm_{m}_{s}.npy")
    vv = np.arange(1, m+1)
    muv = mu[1:m+1]
    # blocks fully inside [m/8, m]
    starts = np.arange(m//8, m-B, B)
    centers = starts + B//2
    means = np.array([muv[a:a+B].mean() for a in starts])
    # fit mean = c0 + c1/v  (drift ~ 1/v) and c0 + c1*log(v)/v
    x = 1.0/centers
    A = np.vstack([np.ones_like(x), x]).T
    c0, c1 = np.linalg.lstsq(A, means, rcond=None)[0]
    pred = c0 + c1*x
    resid = means - pred
    print(f"m={m}: block means fit mu_bar + c/v : c0={c0:.6f} c1={c1:.4f} resid_std={resid.std():.2e}")
    # also fit vs log(v)/v
    x2 = np.log(centers)/centers
    A2 = np.vstack([np.ones_like(x2), x2]).T
    d0, d1 = np.linalg.lstsq(A2, means, rcond=None)[0]
    resid2 = means - (d0+d1*x2)
    print(f"          fit mu_bar + c*log(v)/v : c0={d0:.6f} c1={d1:.4f} resid_std={resid2.std():.2e}")
    # print first/last few block means
    print("  first block means:", np.round(means[:5],6))
    print("  last block means :", np.round(means[-5:],6))
    print("  centers range:", centers[0], centers[-1])
    return centers, means

if __name__=='__main__':
    for m in [20000, 100000]:
        try:
            block_analysis(m,3)
        except FileNotFoundError as e:
            print("missing", e)
