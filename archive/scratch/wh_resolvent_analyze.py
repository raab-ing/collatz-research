"""Analyze pinned-kernel resolvent data: y-controlled integer-power expansion.

Model per clearance j (record endpoint x_s*):
    q_t(y) = t^{-3/2} * sum_{i=0}^{I} t^{-i} * P_i(y - ystar)
where P_i are polynomials in the clearance deviation dy = y - ystar (the achieved
clearance jitters in ystar +/- 0.5 as the lattice endpoint J(t) changes).

Fit by least squares on t in [t0, nmax].  Report P_i(0) = c_{i0}: the integer-power
coefficients of q_t*t^{3/2} evaluated AT the record clearance ystar.
If residuals demand fractional powers of t, the fit will show it.
"""
import numpy as np, math, sys

RHO = 1.0/math.log2(3.0)

def load(tag):
    d = np.load(f'scratch/wh_resolvent_data_{tag}.npz')
    return d

def fit_clearance(ns_, ys_, qs_, ystar, t0, I, K):
    """Fit q*t^1.5 = sum_i t^-i P_i(dy).  Returns coef matrix C[i,k], rms."""
    m = ns_ >= t0
    t = ns_[m].astype(float); y = ys_[m]; q = qs_[m]
    dy = y - ystar
    z = q * t**1.5
    # design matrix columns: t^-i * dy^k  for i=0..I, k=0..K
    cols = []
    for i in range(I+1):
        ti = t**(-i)
        for k in range(K+1):
            cols.append(ti * dy**k)
    A = np.vstack(cols).T
    coef, res, rank, sv = np.linalg.lstsq(A, z, rcond=None)
    pred = A@coef
    rms = np.sqrt(np.mean((z-pred)**2))
    # reorganize: C[i,k]
    C = np.zeros((I+1, K+1))
    idx=0
    for i in range(I+1):
        for k in range(K+1):
            C[i,k]=coef[idx]; idx+=1
    return C, rms, len(t)

def main(tag='b', t0=2000):
    d = load(tag)
    nmax = int(d['nmax']); ystars = d['ystars']
    ns_ = np.arange(1, nmax+1)
    print(f'=== {tag}: nmax={nmax} ===')
    print('ystar_s   a0(=P0(0))    a1(=P1(0))    a2(=P2(0))    rms')
    for j in range(len(ystars)):
        ys_ = d['ys'][1:nmax+1, j]; qs_ = d['qs'][1:nmax+1, j]
        ystar = float(ystars[j])
        C, rms, nn = fit_clearance(ns_, ys_, qs_, ystar, t0, I=3, K=3)
        print(f' s={j+3:2d} y*={ystar:+.4f}  {C[0,0]:+.6f} {C[1,0]:+.6f} {C[2,0]:+.6f}  rms={rms:.3e} (n={nn})')
        # also report dy-slope of P0 (sensitivity)
        # print('    P0 dy-coefs:', C[0,:3])

if __name__=='__main__':
    tag = sys.argv[1] if len(sys.argv)>1 else 'b'
    t0 = int(sys.argv[2]) if len(sys.argv)>2 else 2000
    main(tag, t0)
