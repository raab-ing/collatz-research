"""Pinned-kernel DP storing q at J-offsets around each record clearance -> exact-y interp.

Same killed pinned walk as wh_resolvent_dp.py, but for each of the 13 record
clearances ystar_s = rho*(s+1)-2 (s=3..15) we store the killed pinned prob d[w]
at the 5 lattice endpoints Jc+off, off=-2..2, where Jc = argmin_J |J - t*rho - ystar|.
Clearance of offset off is exactly y_center + off  (since y = J - t*rho, J->J+off).

This lets analysis interpolate q_t(y) to the EXACT clearance ystar at every t,
removing the dy-jitter that contaminates single-endpoint fits.

Also stores twist-weighted mass tm (complex) at center Jc for ET analysis.

Output scratch/wh_resolvent5_{tag}.npz:
  qs5  : (nmax+1, J, 5)  d[Jc+off]   (NaN if out of bounds)
  tmre,tmim : (nmax+1, J) twist mass at Jc
  ys   : (nmax+1, J) center clearance Jc - t*rho
  surv : (nmax+1,) survival prob
"""
import numpy as np, math, sys, time
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = math.pi/18.0
LN3 = math.log(3.0); LN2 = math.log(2.0)
V_CUT = 30.0
NOFF = 5

@njit(cache=True)
def minw_arr(nmax):
    mw = np.zeros(nmax+1, np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw

@njit(cache=True)
def hcap(t, C0, C1):
    return C0*math.sqrt(t*math.log(t+2.0)) + C1

@njit(cache=True)
def wcap_at(t, C0, C1, nmax):
    wc = int(t*RHO + hcap(t, C0, C1)) + 1
    if wc > nmax: wc = nmax
    return wc

@njit(cache=True)
def dp5(nmax, ystars, C0, C1):
    mw = minw_arr(nmax)
    J = len(ystars)
    W = nmax + 16
    d   = np.zeros(W); mr = np.zeros(W); mi = np.zeros(W)
    nd  = np.zeros(W); nmr = np.zeros(W); nmi = np.zeros(W)
    d[0]=1.0; mr[0]=1.0
    qs5   = np.full((nmax+1, J, NOFF), np.nan)
    tmre  = np.zeros((nmax+1, J)); tmim = np.zeros((nmax+1, J))
    ys    = np.zeros((nmax+1, J))
    surv  = np.zeros(nmax+1)
    for t in range(1, nmax+1):
        mm = mw[t]
        wc  = wcap_at(t,   C0, C1, nmax)
        wcp = wcap_at(t-1, C0, C1, nmax) if t>1 else 0
        lo = mw[t-1] if t-1>=1 else 0
        hi = min(t-1, wcp)
        nz_lo = lo-1
        if nz_lo < 0: nz_lo = 0
        nz_hi = hi+3
        if nz_hi > wc+1: nz_hi = wc+1
        if nz_hi >= W: nz_hi = W-1
        for w in range(nz_lo, nz_hi+1):
            nd[w]=0.0; nmr[w]=0.0; nmi[w]=0.0
        pm1rho = (t-1)*RHO
        for w in range(lo, hi+1):
            cw = d[w]
            if cw == 0.0 and mr[w]==0.0 and mi[w]==0.0:
                continue
            V = w - pm1rho
            if V >= V_CUT:
                fr = 1.0; fi = 0.0
            else:
                ang = -TW * math.exp((t-1)*LN2 - w*LN3)
                fr = math.cos(ang); fi = math.sin(ang)
            re_w = mr[w]; im_w = mi[w]
            if w >= mm and w <= wc:
                nd[w] += cw*(1.0-RHO)
                nmr[w] += (re_w*fr - im_w*fi)*(1.0-RHO)
                nmi[w] += (re_w*fi + im_w*fr)*(1.0-RHO)
            w1 = w+1
            if w1 >= mm and w1 <= wc:
                nd[w1] += cw*RHO
                nmr[w1] += (re_w*fr - im_w*fi)*RHO
                nmi[w1] += (re_w*fi + im_w*fr)*RHO
        d,nd = nd,d; mr,nmr = nmr,mr; mi,nmi = nmi,mi
        tot = 0.0
        hiw = wc if wc < W else W-1
        for w in range(mm, hiw+1):
            tot += d[w]
        surv[t] = tot
        for j in range(J):
            target = t*RHO + ystars[j]
            Jc = int(math.floor(target + 0.5))
            if Jc < mm: Jc = mm
            if Jc > wc: Jc = wc
            best = Jc; bd = abs(Jc - target)
            for J2 in (Jc-1, Jc+1):
                if J2 >= mm and J2 <= wc and abs(J2-target) < bd:
                    bd = abs(J2-target); best = J2
            Jc = best
            ys[t,j] = Jc - t*RHO
            tmre[t,j] = mr[Jc]; tmim[t,j] = mi[Jc]
            for off in range(-2,3):
                JJ = Jc + off
                if JJ >= mm and JJ <= wc:
                    qs5[t,j,off+2] = d[JJ]
                else:
                    qs5[t,j,off+2] = np.nan
    return qs5, tmre, tmim, ys, surv

if __name__=='__main__':
    nmax = int(sys.argv[1]) if len(sys.argv)>1 else 100000
    C0 = float(sys.argv[2]) if len(sys.argv)>2 else 5.0
    C1 = float(sys.argv[3]) if len(sys.argv)>3 else 50.0
    tag = sys.argv[4] if len(sys.argv)>4 else 'x'
    ystars = np.array([RHO*(s+1)-2.0 for s in range(3,16)])
    t0=time.time()
    qs5,tmre,tmim,ys,surv = dp5(nmax, ystars, C0, C1)
    dt=time.time()-t0
    print(f'nmax={nmax} took {dt:.1f}s')
    np.savez(f'scratch/wh_resolvent5_{tag}.npz',
             qs5=qs5, tmre=tmre, tmim=tmim, ys=ys, surv=surv,
             ystars=ystars, nmax=nmax, C0=C0, C1=C1)
    print('saved', f'scratch/wh_resolvent5_{tag}.npz')
