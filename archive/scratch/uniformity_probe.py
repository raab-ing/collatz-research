"""Uniformity probe: per-record expansion coefficients of q15_L = q_L L^{3/2}
at s=3 across records k = 27,46,65,149,233,485,1054. Does a1/a0 stay bounded in k?
Reuses numba DP logic from fk_dp.py (untwisted only -> fast)."""
import numpy as np, math, time
from numba import njit

RHO = 1.0/math.log2(3.0)

@njit(cache=True)
def count_series(k, d, s):
    """pinned counts C(L, w0) for L=1..k-1-s, w0=d-2, boundary floor(t d/k)+1.
    Returns arrays of q15 = C L^{3/2} (normalized by mu^L to keep in range)."""
    L = k-1-s
    w0 = d-2
    W = w0+2
    c = np.zeros(W); c[0]=1.0
    nc = np.zeros(W)
    out = np.zeros(L+1)
    mu = 2.0**( -RHO*math.log2(RHO) - (1-RHO)*math.log2(1-RHO) )  # entropy growth rate... careful sign
    mw = np.zeros(L+1, np.int64)
    w=0
    for p in range(1,L+1):
        thr = p*d*1.0/k
        ww = int(math.floor(thr))+1
        mw[p]=ww
    for p in range(1,L+1):
        mm = mw[p]
        for ww in range(W):
            nc[ww]=0.0
        for w in range(W):
            cv = c[w]
            if cv==0.0: continue
            # stay
            if w>=mm: nc[w]+=cv
            # up
            if w+1>=mm and w+1<W: nc[w+1]+=cv
        # copy back + rescale by /2 to control magnitude (track scale)
        sc=0.0
        for ww in range(W):
            c[ww]=nc[ww]
            if nc[ww]>sc: sc=nc[ww]
        out[p]=c[w0]
    return out, w0

def analyze(k,d,s=3):
    arr,w0 = count_series(k,d,s)
    L=len(arr)-1
    # raw counts are astronomically large at big k; arr holds c[w0] rescaled? NO - unscaled, will overflow.
    # for small k it works; check
    return arr,w0,L

# NOTE: counts overflow doubles around L~1000+. For uniformity test use small-medium records.
t0=time.time()
print('record  L      q15_end      note')
for (k,d) in [(27,17),(46,29),(65,41),(149,94),(233,147)]:
    arr,w0,L = analyze(k,d)
    print(f'k={k} L={L} w0={w0}: C(L,w0)={arr[L]:.6e}  time={time.time()-t0:.1f}s')
