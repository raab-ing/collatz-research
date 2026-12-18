"""Fast numba DP for the killed pinned walk: count C(L,w0), twisted mass Z(L,w0).

State w_p (up-count) at time p, positivity w_p >= minw[p] (= floor(p*rho)+1).
Twist: at step p (transition p-1 -> p), position-local factor at SOURCE (p-1,w):
    f = exp(-i (pi/18) * 2^{p-1} / 3^w) = exp(-i(pi/18) 3^{-V_{p-1}}),
    V_{p-1} = w - (p-1)*rho   (>0 for alive states).
applied to BOTH stay and up transitions  =>  prod_{q=0}^{L-1} f(V_q).

Speed: 3^{-V} < 3^{-V_CUT} makes f=1 to ~1e-13; only w < (p-1)rho+V_CUT need
transcendentals (~V_CUT states/step). Others get f=1 (cheap carry).

Carries float count c[w] and complex twisted mass (mr=real, mi=imag); normalizes
by total count mass each step (shared scale), accumulates log(scale).
"""
import numpy as np, math
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = math.pi/18.0
LN3 = math.log(3.0)
LN2 = math.log(2.0)
V_CUT = 30.0   # 3^{-30} ~ 5e-14 -> per-step twist error <1e-13, over L~3e4 <4e-9

@njit(cache=True)
def minw_arr(L):
    mw = np.zeros(L+1, np.int64)
    w = 0
    for p in range(1, L+1):
        thr = p*RHO
        while not (w > thr):
            w += 1
        mw[p] = w
    return mw

@njit(cache=True)
def dp_tilted(L, w0):
    """Forward DP. Returns (logC, Zre_over_C, Zim_over_C, logscale)."""
    mw = minw_arr(L)
    W = w0+2
    c  = np.zeros(W); mr = np.zeros(W); mi = np.zeros(W)
    c[0] = 1.0; mr[0] = 1.0
    nc  = np.zeros(W); nmr = np.zeros(W); nmi = np.zeros(W)
    logscale = 0.0
    wmax = w0+1
    for p in range(1, L+1):
        mm = mw[p]
        # clear new arrays (only need up to wmax)
        for w in range(wmax+1):
            nc[w]=0.0; nmr[w]=0.0; nmi[w]=0.0
        pm1rho = (p-1)*RHO
        p1 = p-1
        for w in range(0, w0+1):
            cw = c[w]
            if cw == 0.0:
                continue
            # twist factor for source (p-1,w): V = w - (p-1)rho
            V = w - pm1rho
            if V >= V_CUT:
                fr = 1.0; fi = 0.0
            else:
                ang = -TW * math.exp(p1*LN2 - w*LN3)
                fr = math.cos(ang); fi = math.sin(ang)
            re_w = mr[w]; im_w = mi[w]
            # stay -> w
            if w >= mm:
                nc[w] += cw
                nmr[w] += re_w*fr - im_w*fi
                nmi[w] += re_w*fi + im_w*fr
            # up -> w+1
            if w+1 <= w0+1 and (w+1) >= mm:
                nc[w+1] += cw
                nmr[w+1] += re_w*fr - im_w*fi
                nmi[w+1] += re_w*fi + im_w*fr
        # normalize by total count
        tot = 0.0
        for w in range(wmax+1):
            tot += nc[w]
        if tot <= 0.0:
            return (float('-inf'), 0.0, 0.0, logscale)
        inv = 1.0/tot
        logscale += math.log(tot)
        for w in range(wmax+1):
            c[w] = nc[w]*inv; mr[w] = nmr[w]*inv; mi[w] = nmi[w]*inv
    cw0 = c[w0]
    logC = math.log(cw0) + logscale if cw0 > 0 else float('-inf')
    zre = mr[w0]/cw0 if cw0 > 0 else 0.0
    zim = mi[w0]/cw0 if cw0 > 0 else 0.0
    return (logC, zre, zim, logscale)

def phi_from_dp(L, w0):
    logC, zre, zim, logscale = dp_tilted(L, w0)
    C = math.exp(logC)
    Z = complex(zre, zim)*C
    return logC, complex(zre,zim), Z

if __name__ == '__main__':
    import sys, cmath, time
    sys.path.insert(0, 'scratch/cocycle_route')
    from char_coboundary import dps
    for (L,w0) in [(4,3),(23,15),(42,27),(10,7)]:
        t0=time.time(); logC,zr,zi,ls = dp_tilted(L,w0); dt=time.time()-t0
        Phi,ET = dps(L,w0)
        print(f'L={L} w0={w0}: ET_dp={zr+1j*zi:.6f} ET_ref={ET:.6f} logC={logC:.3f} ({dt*1000:.0f}ms)')
