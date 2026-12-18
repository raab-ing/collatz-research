"""Exact-y interpolation of pinned kernel + integer-power coefficient extraction.

For each record clearance ystar_s (s=3..15) and each t, we have q_t at the 5
lattice clearances y_k = ys[t] + off (off=-2..2).  Lagrange-interpolate to the
EXACT clearance ystar (delta = ystar - ys[t]) giving a clean sequence q_t(ystar)
with no dy-jitter.  Then fit

    q_t(ystar) * t^{3/2} = A0 + A1/t + A2/t^2 + A3/t^3 + ...   (integer powers)

and also test a fractional-power alternative to check which fits better.
"""
import numpy as np, math, sys

RHO = 1.0/math.log2(3.0)
OFFS = np.array([-2,-1,0,1,2])
# Lagrange denominators for nodes at integer offsets -2..2 (spacing 1)
DENOM = np.array([24.0, -6.0, 4.0, -6.0, 24.0])  # prod_{m!=k}(k-m)

def lag_weights(delta):
    """delta = ystar - ys (scalar or array). Returns (…,5) Lagrange weights."""
    delta = np.asarray(delta, dtype=float)
    # N_k(delta) = prod_{m in OFFS, m!=k} (delta - m)
    W = np.zeros(delta.shape + (5,))
    for ki,k in enumerate(OFFS):
        others = OFFS[OFFS!=k]
        Nk = np.ones(delta.shape)
        for m in others:
            Nk = Nk*(delta - m)
        W[...,ki] = Nk/DENOM[ki]
    return W

def interp_q(ys_t, qs5_t):
    """ys_t: (T,) center clearance; qs5_t: (T,5) values at ys_t+off.
    Returns q_interp at ystar=0-offset i.e. evaluate at delta=-dy.
    We pass delta = -dy already computed by caller via ys."""
    pass

def main(tag='big', t0=2000):
    d = np.load(f'scratch/wh_resolvent5_{tag}.npz')
    nmax = int(d['nmax']); ystars = d['ystars']
    qs5 = d['qs5']; ys = d['ys']
    print(f'=== {tag} nmax={nmax} t0={t0} ===')
    ns_ = np.arange(1, nmax+1)
    print(' s   A0        A1        A2        A3        rms_int   rms_frac')
    for j in range(len(ystars)):
        ystar = float(ystars[j])
        # for each t: nodes y_k = ys[t,j]+off ; target ystar ; delta_k relation:
        # Lagrange in terms of node index offset: value at position p (in units of
        # clearance) where nodes at ys+off.  delta = ystar - ys[t,j].
        dy = ys[1:nmax+1, j] - ystar          # achieved clearance minus target
        # nodes are at clearance ys+off = ystar + dy + off.  Evaluate at ystar:
        # relative to node-center c=ystar+dy, target offset = -dy.
        # Lagrange weights as function of delta = -dy (target minus center-node ys)
        delta = -dy                            # = ystar - ys[t,j]
        W = lag_weights(delta)                 # (T,5)
        Q = qs5[1:nmax+1, j, :]                # (T,5)
        valid = ~np.isnan(Q).any(axis=1)
        q_interp = np.full(nmax, np.nan)
        q_interp[valid] = np.sum(W[valid]*Q[valid], axis=1)
        # fit on t>=t0 with valid q
        m = (ns_>=t0) & valid & (q_interp>0)
        t = ns_[m].astype(float); z = q_interp[m]*t**1.5
        # integer-power fit: z = A0 + A1/t + A2/t^2 + A3/t^3
        A_int = np.vstack([np.ones_like(t), 1/t, 1/t**2, 1/t**3]).T
        ci,_,_,_ = np.linalg.lstsq(A_int, z, rcond=None)
        rms_int = np.sqrt(np.mean((z-A_int@ci)**2))
        # fractional alternative: z = A0 + B1 t^-0.5 + B2 t^-1 + B3 t^-1.5
        A_frac = np.vstack([np.ones_like(t), t**-0.5, 1/t, t**-1.5]).T
        cf,_,_,_ = np.linalg.lstsq(A_frac, z, rcond=None)
        rms_frac = np.sqrt(np.mean((z-A_frac@cf)**2))
        # also leading-only: z = A0 + A1/t  (I=1) for reference
        A1 = np.vstack([np.ones_like(t), 1/t]).T
        c1,_,_,_ = np.linalg.lstsq(A1, z, rcond=None)
        rms_1 = np.sqrt(np.mean((z-A1@c1)**2))
        print(' s=%2d %+.5f %+.5f %+.5f %+.5f  %.2e  %.2e  (I1 rms %.2e)'%(
            j+3, ci[0],ci[1],ci[2],ci[3], rms_int, rms_frac, rms_1))

if __name__=='__main__':
    tag = sys.argv[1] if len(sys.argv)>1 else 'big'
    t0 = int(sys.argv[2]) if len(sys.argv)>2 else 2000
    main(tag, t0)
