"""Pinned kernel q_n(0,J) extraction + resolvent edge study.

q_n(0,J) = P_0(V_1..V_n>0, w_n=J) = C(n,J) rho^J (1-rho)^{n-J}
         = killed pinned prob; clearance y = J - n rho.

We run the survival DP and, at each n, record q_n at the endpoint J_n that
puts clearance y_n = J_n - n rho closest to a target y* (or at record w0).
Also record the FULL pinned row at checkpoints for profile analysis.

Outputs: arrays n, J_n, q_n (probability, may underflow -> use log later if needed).
For large n the pinned prob ~ n^{-3/2} * a ~ 1e-7 at n=2e4 -- fine in float64.
"""
import numpy as np, math, sys, json
from numba import njit

RHO = 1.0/math.log2(3.0)

@njit(cache=True)
def minw_arr(nmax):
    mw = np.zeros(nmax+1, np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw

@njit(cache=True)
def dp_pinned_track(nmax, ystar):
    """Track q_n at J_n = argmin_J |J - n rho - ystar| (clearance ~ ystar)."""
    mw = minw_arr(nmax)
    W = nmax+2
    d = np.zeros(W); d[0]=1.0   # w_0=0 (V_0=0 boundary; first step forced up)
    nd = np.zeros(W)
    ns = np.zeros(nmax+1); qs = np.zeros(nmax+1); ys = np.zeros(nmax+1)
    Js = np.zeros(nmax+1, np.int64)
    for t in range(1,nmax+1):
        mm = mw[t]
        for w in range(0,t+2): nd[w]=0.0
        # source alive at t-1: w>=mw[t-1] (for t-1>=1); at t=1 source w=0
        lo = mw[t-1] if t-1>=1 else 0
        for w in range(lo, t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm:   nd[w]   += cw*(1.0-RHO)   # stay
            if w+1>=mm and w+1<=t+1: nd[w+1]+= cw*RHO  # up
        # swap
        d,nd = nd,d
        # endpoint: J nearest to t*rho + ystar, must be >= mm and <= t
        target = t*RHO + ystar
        J = int(round(target))
        if J < mm: J = mm
        if J > t:  J = t
        # adjust to nearest valid (J and J+-1) minimizing |J-target|
        best=J; bd=abs(J-target)
        for JJ in (J-1,J+1):
            if JJ>=mm and JJ<=t and abs(JJ-target)<bd:
                bd=abs(JJ-target); best=JJ
        J=best
        Js[t]=J; qs[t]=d[J]; ys[t]=J - t*RHO; ns[t]=t
    return ns, Js, qs, ys

@njit(cache=True)
def dp_pinned_rows(nmax, checkpoints):
    """Return full pinned distribution rows at checkpoints (list)."""
    mw = minw_arr(nmax)
    W=nmax+2; d=np.zeros(W); d[0]=1.0; nd=np.zeros(W)
    rows={}
    ci=0; nchk=len(checkpoints)
    for t in range(1,nmax+1):
        mm=mw[t]
        for w in range(0,t+2): nd[w]=0.0
        lo = mw[t-1] if t-1>=1 else 0
        for w in range(lo,t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            if w+1>=mm and w+1<=t+1: nd[w+1]+=cw*RHO
        d,nd=nd,d
        if ci<nchk and t==checkpoints[ci]:
            rows[t]=d.copy(); ci+=1
    return rows, mw

if __name__=='__main__':
    nmax = int(sys.argv[1]) if len(sys.argv)>1 else 20000
    ystar = float(sys.argv[2]) if len(sys.argv)>2 else 0.5237  # x_3* = rho*4-2
    ns,Js,qs,ys = dp_pinned_track(nmax, ystar)
    np.savez('scratch/wh_pinned_track.npz', ns=ns,Js=Js,qs=qs,ys=ys,ystar=ystar,nmax=nmax)
    # quick look: q_n * n^{3/2} vs 1/n
    print('ystar',ystar,'nmax',nmax)
    for t in [500,1000,2000,5000,10000,20000]:
        if t<=nmax:
            i=t
            print('  n=%6d J=%6d y=%+.4f q=%.4e  q*n^1.5=%.5f'%(t,Js[i],ys[i],qs[i],qs[i]*t**1.5))
