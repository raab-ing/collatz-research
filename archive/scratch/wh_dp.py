"""Wiener-Hopf / fluctuation factors for the two-valued killed walk.

Walk V_t = w_t - t*rho, increments {+a w.p. rho, -b w.p. 1-rho}, a=1-rho, b=rho.
Equivalently w_t (up-count) on Z_{\ge0}, steps {0,+1} w.p. {1-rho, rho},
killed below minw[t] = floor(t rho)+1  <=>  V_t <= 0.

We compute, by exact DP over the up-count lattice:
  surv[n]   = P_0(V_1,...,V_n > 0)              (meander survival, first step forced up)
  qpin[n,J] = P_0(V_1..V_n>0, w_n = J)          (killed pinned kernel; clearance y=J-n rho)
  fplus[n]  = P(tau+ = n)  strict ascending ladder epoch of V (stay <=0 until >0)
  fminus[n] = P(tau- = n)  strict descending ladder epoch of V (stay >=0 until <0)
  and the running-max survival P(M_n <= 0) for the ladder tail.

All probabilities are wrt the rho-walk (P(+1 step)=rho).
"""
import numpy as np, math, sys, json, os
from numba import njit

RHO = 1.0/math.log2(3.0)
A   = 1.0 - RHO      # up increment of V
B   = RHO           # down increment magnitude of V

@njit(cache=True)
def minw_arr(nmax):
    mw = np.zeros(nmax+1, np.int64)
    w = 0
    for t in range(1, nmax+1):
        thr = t*RHO
        while not (w > thr):
            w += 1
        mw[t] = w
    return mw

@njit(cache=True)
def dp_all(nmax):
    """One DP pass computing several killed distributions simultaneously.

    State index = w (up-count). We track FOUR distributions over w at each t:
      dS : survival V_t>0 for all t'<=t   (killed below minw[t])
      dP : strict ascending ladder: V stays <=0 for t'<=t-1 ... handled separately
    For ladder epochs we instead run separate simpler DPs below.
    Here we just need survival + pinned, stored sparsely.
    Returns surv[t] and the pinned row at checkpoints + full pinned at final.
    """
    mw = minw_arr(nmax)
    W = nmax+2
    d  = np.zeros(W); d[0]=1.0
    nd = np.zeros(W)
    surv = np.zeros(nmax+1)
    # store pinned rows at a set of checkpoints (sparse dict via list)
    chk = [500,1000,2000,4000,8000,16000,32000]
    chk = [c for c in chk if c<=nmax]
    rows = {}
    ci = 0
    for t in range(1, nmax+1):
        mm = mw[t]
        # clear nd up to t (w<=t)
        for w in range(0, t+2):
            nd[w]=0.0
        # transitions: stay (w->w, prob 1-rho) and up (w->w+1, prob rho)
        # source w must satisfy survival at t-1: w>=mw[t-1] (for t-1>=1)
        pm = mw[t-1] if t-1>=1 else 0
        for w in range(pm, t):   # source states alive at t-1 (w in [pm, t-1])
            cw = d[w]
            if cw==0.0: continue
            # stay -> w  (alive at t iff w>=mm)
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            # up -> w+1 (alive iff w+1>=mm, i.e. w+1> t rho)
            if w+1<=t+1 and w+1>=mm: nd[w+1]+=cw*RHO
        # note: for t=1, source w=0 (V_0=0 boundary); up->1 allowed (1>=mw[1]=1)
        tot=0.0
        for w in range(mm, t+2):
            tot+=nd[w]
        d,nd = nd,d
        surv[t]=tot
        if ci<len(chk) and t==chk[ci]:
            rows[t]=d.copy(); ci+=1
    return surv, rows, d, mw

@njit(cache=True)
def dp_ladder(nmax):
    """Strict ascending ladder epoch distribution P(tau+ = n) for the V-walk.

    tau+ = first n>=1 with V_n > 0.  Walk stays V<=0 for n<tau+.
    In w-coords: w_n <= floor(n rho)  <=>  w_n <= n rho (never equal).
    Absorption: w_n >= floor(n rho)+1.
    BUT careful: the 'stay <=0' condition uses boundary floor(n rho) which
    is the SAME minw boundary shifted: w_n <= floor(n rho) means w_n < minw[n].
    So the killed-below set is complement of survival.  We track the
    distribution of w_n among paths that have NOT yet exceeded 0.

    Start w_0=0 (V_0=0). At each step, from alive states w (those with
    w_{t'} <= floor(t' rho) for all t'<=t), transition stay/up; a transition
    landing at w' >= floor(t rho)+1 = minw[t] is ABSORBED (contributes to
    P(tau+ = t) at the landing w').  States landing <= floor(t rho) stay alive.

    We accumulate mass absorbed at each t => P(tau+=t).  (Height H+ = V_{tau+}
    = w' - t rho, quasi-periodic; we only need epoch GF here.)
    """
    mw = minw_arr(nmax)
    W = nmax+2
    d  = np.zeros(W); d[0]=1.0   # w_0 = 0 alive (V_0=0, not yet >0)
    nd = np.zeros(W)
    fplus = np.zeros(nmax+1)
    # descending ladder: first n with V_n < 0 i.e. w_n <= floor(n rho) ... wait
    # V_n<0 <=> w_n < n rho <=> w_n <= floor(n rho).  But V_n<=0 same.  For the
    # DESCENDING ladder of V started at 0 we want first V_n<0 = first w_n<=floor(n rho).
    # However V_1: up->w=1 (V=1-rho>0 not <0), stay->w=0 (V=-rho<0). So tau-=1 w.p.1-rho.
    # We track states with V_t >= 0 i.e. w_t >= minw[t] (survival set) until absorption.
    d2  = np.zeros(W); d2[0]=1.0
    nd2 = np.zeros(W)
    fminus = np.zeros(nmax+1)
    for t in range(1, nmax+1):
        mm = mw[t]          # minw[t]=floor(t rho)+1 : survival threshold
        # ---- ascending ladder (stay <=0 => w <= floor(t rho) = mm-1) ----
        for w in range(0, t+2): nd[w]=0.0
        # alive at t-1: w <= floor((t-1)rho)=mw[t-1]-1 ; at t-1=0, w_0=0 (V_0=0<=0)
        pm = (mw[t-1]-1) if t-1>=1 else 0
        hi = min(pm, t-1)
        for w in range(0, hi+1):
            cw=d[w]
            if cw==0.0: continue
            # stay -> w : absorbed iff w>=mm ; else stays alive
            if w>=mm: fplus[t]+=cw*(1.0-RHO)
            else: nd[w]+=cw*(1.0-RHO)
            # up -> w+1 : absorbed iff w+1>=mm
            if w+1>=mm: fplus[t]+=cw*RHO
            else: nd[w+1]+=cw*RHO
        d,nd=nd,d
        # ---- descending ladder (stay >=0 => w>=minw; absorb when w<minw) ----
        for w in range(0, t+2): nd2[w]=0.0
        pm2 = mw[t-1] if t-1>=1 else 0    # alive at t-1: w>=mw[t-1] (V>=0). t=1: w0=0 boundary
        # source w in [pm2, t-1] plus w=0 at t=1 handled: at t=1 source is w=0 (V_0=0)
        lo = pm2 if t>1 else 0
        for w in range(lo, t):
            cw=d2[w]
            if cw==0.0: continue
            # stay -> w : absorbed iff w<mm  (V_t<0)
            if w<mm: fminus[t]+=cw*(1.0-RHO)
            else: nd2[w]+=cw*(1.0-RHO)
            # up -> w+1 : absorbed iff w+1<mm
            if w+1<mm: fminus[t]+=cw*RHO
            else: nd2[w+1]+=cw*RHO
        d2,nd2=nd2,d2
    return fplus, fminus, mw

if __name__=='__main__':
    nmax = int(sys.argv[1]) if len(sys.argv)>1 else 4000
    print('nmax',nmax,'rho',RHO)
    surv, rows, dfinal, mw = dp_all(nmax)
    # survival asymptotic check: surv[n]*sqrt(n) -> c = e^{h0}/sqrt(pi), h0=0.16802
    c_pred = math.exp(0.16802)/math.sqrt(math.pi)
    print('c_pred surv const =',c_pred)
    for t in [500,1000,2000,4000,8000,16000,32000]:
        if t<=nmax: print('  surv[%d]*sqrt=%0.5f'%(t,surv[t]*math.sqrt(t)))
    # ladder epochs
    fp, fm, _ = dp_ladder(nmax)
    print('sum fplus=',fp.sum(),' sum fminus=',fm.sum())
    # tail P(tau+>n) ~ ? ; 1-f_+(z) ~ c(1-z)^{1/2}
    # check fplus tail: P(tau+=n) ~ C n^{-3/2}
    import numpy as np
    ns=np.arange(1,nmax+1)
    # print a few fplus values
    for t in [100,500,1000,2000,4000]:
        if t<=nmax: print('  fplus[%d]=%.3e  *n^1.5=%.4f  fm[%d]=%.3e *n^1.5=%.4f'%(t,fp[t],fp[t]*t**1.5,t,fm[t],fm[t]*t**1.5))
    np.savez('scratch/wh_factors.npz', surv=surv, fplus=fp, fminus=fm, nmax=nmax)
    # save last pinned row
    np.save('scratch/wh_pinned_last.npy', dfinal)
