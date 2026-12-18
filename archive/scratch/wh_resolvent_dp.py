"""Pinned-kernel resolvent DP with clearance truncation + twist, all record clearances.

Killed pinned walk: w_t = up-count, steps {0,+1} w.p. {1-rho, rho}, killed below
minw[t] = floor(t rho)+1  <=>  V_t = w_t - t rho <= 0.

We track, at each time t, the killed pinned probability distribution d[w] over the
up-count lattice, TRUNCATED at clearance V > H_CAP(t) = C0*sqrt(t*ln(t+2)) + C1
(mass above is ~t^{-C0^2/(2 sig^2)} ~ t^{-50}, negligible; verified vs untruncated).

Simultaneously track the twist-weighted mass tm[w] (complex) with vertex factor
a(V) = exp(-i (pi/18) 3^{-V}) applied at SOURCE clearance V = w-(t-1)rho for the
t-1 -> t transition (positions q = 0..L-1 as in fk_dp.py), truncated at V>=V_CUT.

For each target clearance ystar_j = rho*(s+1)-2  (s=3..15, the record endpoint
clearances x_s*), record at every t the endpoint J_j(t) = argmin_J |J - t*rho - ystar_j|
(valid J >= minw[t], J <= w_cap) and store q_t = d[J], z_t = tm[J].

Outputs scratch/wh_resolvent_data.npz:
  qs,tmre,tmim : (nmax+1, J)  killed pinned prob / twist mass at endpoints
  ys, Js       : actual clearance / endpoint index per (t,j)
  surv         : survival prob P_0(tau>t)
"""
import numpy as np, math, sys, time
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = math.pi/18.0
LN3 = math.log(3.0)
LN2 = math.log(2.0)
V_CUT = 30.0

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
    # max tracked w at time t: clearance V = w - t*rho <= hcap(t)
    wc = int(t*RHO + hcap(t, C0, C1)) + 1
    if wc > nmax: wc = nmax
    return wc

@njit(cache=True)
def dp_resolvent(nmax, ystars, C0, C1):
    mw = minw_arr(nmax)
    J = len(ystars)
    W = nmax + 16
    d   = np.zeros(W); mr = np.zeros(W); mi = np.zeros(W)
    nd  = np.zeros(W); nmr = np.zeros(W); nmi = np.zeros(W)
    d[0]=1.0; mr[0]=1.0
    qs   = np.zeros((nmax+1, J))
    tmre = np.zeros((nmax+1, J)); tmim = np.zeros((nmax+1, J))
    ys   = np.zeros((nmax+1, J))
    Js   = np.zeros((nmax+1, J), np.int64)
    surv = np.zeros(nmax+1)
    for t in range(1, nmax+1):
        mm = mw[t]
        wc  = wcap_at(t,   C0, C1, nmax)
        wcp = wcap_at(t-1, C0, C1, nmax) if t>1 else 0
        # source states alive at t-1: w in [mw[t-1], min(t-1, wcap(t-1))]; t=1: w=0
        lo = mw[t-1] if t-1>=1 else 0
        hi = min(t-1, wcp)
        # zero next arrays over [nz_lo, nz_hi] covering write range [lo,hi+1] + margin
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
            # stay -> w  (prob 1-rho; survives iff w >= mm and tracked)
            if w >= mm and w <= wc:
                nd[w] += cw*(1.0-RHO)
                nmr[w] += (re_w*fr - im_w*fi)*(1.0-RHO)
                nmi[w] += (re_w*fi + im_w*fr)*(1.0-RHO)
            # up -> w+1  (prob rho)
            w1 = w+1
            if w1 >= mm and w1 <= wc:
                nd[w1] += cw*RHO
                nmr[w1] += (re_w*fr - im_w*fi)*RHO
                nmi[w1] += (re_w*fi + im_w*fr)*RHO
        # swap
        d,nd = nd,d; mr,nmr = nmr,mr; mi,nmi = nmi,mi
        # survival
        tot = 0.0
        hiw = wc if wc < W else W-1
        for w in range(mm, hiw+1):
            tot += d[w]
        surv[t] = tot
        # record endpoints
        for j in range(J):
            target = t*RHO + ystars[j]
            JJ = int(math.floor(target + 0.5))
            if JJ < mm: JJ = mm
            if JJ > wc: JJ = wc
            best = JJ; bd = abs(JJ - target)
            for JJ2 in (JJ-1, JJ+1):
                if JJ2 >= mm and JJ2 <= wc and abs(JJ2-target) < bd:
                    bd = abs(JJ2-target); best = JJ2
            JJ = best
            Js[t,j] = JJ
            qs[t,j] = d[JJ]
            tmre[t,j] = mr[JJ]; tmim[t,j] = mi[JJ]
            ys[t,j] = JJ - t*RHO
    return qs, tmre, tmim, ys, Js, surv

if __name__=='__main__':
    nmax = int(sys.argv[1]) if len(sys.argv)>1 else 100000
    C0 = float(sys.argv[2]) if len(sys.argv)>2 else 5.0
    C1 = float(sys.argv[3]) if len(sys.argv)>3 else 50.0
    tag = sys.argv[4] if len(sys.argv)>4 else 'a'
    ystars = np.array([RHO*(s+1)-2.0 for s in range(3,16)])
    t0=time.time()
    qs,tmre,tmim,ys,Js,surv = dp_resolvent(nmax, ystars, C0, C1)
    dt=time.time()-t0
    print(f'nmax={nmax} C0={C0} C1={C1} took {dt:.1f}s')
    np.savez(f'scratch/wh_resolvent_data_{tag}.npz',
             qs=qs, tmre=tmre, tmim=tmim, ys=ys, Js=Js, surv=surv,
             ystars=ystars, nmax=nmax, C0=C0, C1=C1)
    j=0
    print('s=3 ystar=%.4f  q*t^1.5:'%ystars[j])
    for t in [1000,5000,10000,20000,50000,100000,nmax]:
        if t<=nmax: print('  t=%6d y=%+.4f q=%.4e q*t^1.5=%.5f'%(t,ys[t,j],qs[t,j],qs[t,j]*t**1.5))
    print('surv*sqrt(t) (pred 0.6674):')
    for t in [1000,10000,100000,nmax]:
        if t<=nmax: print('  t=%6d surv=%.4e surv*sqrt=%.5f'%(t,surv[t],surv[t]*math.sqrt(t)))
