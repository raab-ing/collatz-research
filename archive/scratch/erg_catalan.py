"""erg_catalan.py — mu_v for constant g=2 (Catalan) and g=1 benchmarks."""
import math
import numpy as np
from erg_mu import dp_mu

def run(name, g, m, H=None):
    if H is None:
        H = int(4.0*math.sqrt(m*math.log(max(m,3))) + 120)
    logC, mu, f = dp_mu(m, g, H)
    print(f"=== {name} m={m} H={H} ===")
    print(f"logC={logC:.6f}")
    if name=='g2':
        cat = math.lgamma(2*m+1)-math.lgamma(m+1)-math.lgamma(m+2)
        print(f"logCatalan_m={cat:.6f} diff={logC-cat:.3e}")
    seg = mu[m//2:]
    print(f"mu: min={seg.min():.6f} max={seg.max():.6f} mean={seg.mean():.6f} last={mu[m]:.6f}")
    vv = np.arange(0,m+1)
    target = mu[m]
    d = np.abs(mu - target)
    x = vv[m//2:].astype(float); y = d[m//2:]
    ly = np.log(np.maximum(y,1e-13)); lx=np.log(x)
    A = np.vstack([lx, np.ones_like(lx)]).T
    slope, intercept = np.linalg.lstsq(A, ly, rcond=None)[0]
    print(f"  |mu_v - mu_m| ~ v^{slope:.3f} * exp({intercept:.2f})")
    # also 1/v and 1/sqrt(v) fits
    for p in [0.5, 1.0]:
        # fit d ~ c v^{-p}: log d = log c - p log v -> check residual
        pred = -p*lx
        # estimate c as median of d*v^p
        c = np.median(y * x**p)
        print(f"    p={p}: median c={c:.4g}, rel spread={(y*x**p).std()/c:.3f}")
    np.save(f"mu_{name}_{m}.npy", mu)
    return mu, logC

if __name__=='__main__':
    m = 50000
    g2 = np.full(m-1, 2, dtype=np.int64)
    run('g2', g2, m)
    g1 = np.full(m-1, 1, dtype=np.int64)
    run('g1', g1, m)
