"""Series uniformity probe: q15_L and z15_L expansion coefficients per record.
One-pass DP outputs pinned count + twisted mass at EVERY step (normalized DP)."""
import numpy as np, math, time, sys
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = math.pi/18.0
LN3 = math.log(3.0); LN2 = math.log(2.0)
V_CUT = 30.0
MU = 2.0**(-RHO*math.log2(RHO) - (1-RHO)*math.log2(1-RHO))

@njit(cache=True)
def series_dp(k, d, s):
    L = k-1-s; w0 = d-2
    W = w0+2
    c = np.zeros(W); mr = np.zeros(W); mi = np.zeros(W)
    nc = np.zeros(W); nmr = np.zeros(W); nmi = np.zeros(W)
    c[0]=1.0; mr[0]=1.0
    logscale = 0.0
    outq = np.zeros(L+1)  # log of count c_p(w0) incl scale
    outzr = np.zeros(L+1); outzi = np.zeros(L+1)
    for p in range(1, L+1):
        mm = int(math.floor(p*d*1.0/k))+1
        pm1rho = (p-1)*RHO
        p1 = p-1
        wm = min(p, w0+1)
        for w in range(wm+1):
            nc[w]=0.0; nmr[w]=0.0; nmi[w]=0.0
        for w in range(0, min(p-1,w0)+1):
            cw = c[w]
            if cw==0.0: continue
            V = w - pm1rho
            if V >= V_CUT:
                fr=1.0; fi=0.0
            else:
                ang = -TW*math.exp(p1*LN2 - w*LN3)
                fr=math.cos(ang); fi=math.sin(ang)
            re_w=mr[w]; im_w=mi[w]
            if w>=mm:
                nc[w]+=cw; nmr[w]+=re_w*fr-im_w*fi; nmi[w]+=re_w*fi+im_w*fr
            if w+1<=w0+1 and w+1>=mm:
                nc[w+1]+=cw; nmr[w+1]+=re_w*fr-im_w*fi; nmi[w+1]+=re_w*fi+im_w*fr
        tot=0.0
        for w in range(wm+1): tot+=nc[w]
        if tot<=0.0: break
        inv=1.0/tot; logscale+=math.log(tot)
        for w in range(wm+1):
            c[w]=nc[w]*inv; mr[w]=nmr[w]*inv; mi[w]=nmi[w]*inv
        outq[p]=math.log(c[w0])+logscale if c[w0]>0 else float('-inf')
        outzr[p]=mr[w0]/c[w0] if c[w0]>0 else 0.0
        outzi[p]=mi[w0]/c[w0] if c[w0]>0 else 0.0
    return outq, outzr, outzi, L, w0

def analyze(k,d,s=3):
    t0=time.time()
    logC, zr, zi, L, w0 = series_dp(k,d,s)
    # q15_L = C(L,w0) L^{3/2} / mu^L ; work in logs then extract at large L window
    ls = np.arange(L+1)
    with np.errstate(divide='ignore'):
        logq15 = logC + 1.5*np.log(np.maximum(ls,1)) - ls*math.log(MU)
    # fit over top third: q15 = a0 + a1/L + a2/L^2
    lo = max(L//2, L-400)
    xs = 1.0/ls[lo:L+1]; ys = np.exp(logq15[lo:L+1])
    A = np.vstack([np.ones_like(xs), xs, xs**2]).T
    coef, res, *_ = np.linalg.lstsq(A, ys, rcond=None)
    pred = A@coef
    rms = math.sqrt(np.mean((ys-pred)**2))
    print(f'k={k} L={L}: a0={coef[0]:.5f} a1={coef[1]:.3f} a2={coef[2]:.2f} rms={rms:.2e} a1/a0={coef[1]/coef[0]:.2f} ({time.time()-t0:.0f}s)')
    return coef

print('--- untwisted kernel expansion coefficients per record (s=3) ---')
for (k,d) in [(149,94),(401,253),(485,306),(1539,971),(2593,1636)]:
    try:
        analyze(k,d)
    except Exception as e:
        print(f'k={k}: err {e}')
