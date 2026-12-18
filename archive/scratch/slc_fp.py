"""First-passage quantities for theta_0, theta_1 (Denisov-Wachtel constants).
theta_0 = lim k^{3/2} P(tau=k);  theta_1 = lim k^{3/2} E[-S_tau; tau=k].
Walk S_t = j_t - t*rho, killed when S_t<=0. In j-coords (w=j):
  boundary at time t: w > t*rho  (i.e. w >= mw[t]).
  down/stay (j same, prob 1-rho): S -> S - rho ; dies iff new w < mw[t].
  up (j+1, prob rho): S -> S + (1-rho); never dies (S increases).
Death only via down-move from states with S_{t-1} in (0,rho], i.e. w in ((t-1)rho, t rho].
At death, S_t = w - t*rho, overshoot -S_t = t*rho - w.
We track, each step t, the mass M_t = sum_{w in strip} d_{t-1}[w] and
O_t = sum_{w in strip} d_{t-1}[w]*(t*rho - w).  Then
  P(tau=t) = (1-rho)*M_t ;  E[-S_tau;tau=t] = (1-rho)*O_t.
"""
import numpy as np, math, time
from numba import njit
RHO=math.log(2)/math.log(3)

@njit(cache=True)
def minw_arr(nmax):
    mw=np.zeros(nmax+1,np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw

@njit(cache=True)
def run(nmax):
    mw=minw_arr(nmax); W=nmax+2
    d=np.zeros(W); d[0]=1.0; nd=np.zeros(W)
    Pt=np.zeros(nmax+1); Ot=np.zeros(nmax+1)
    for t in range(1,nmax+1):
        mm=mw[t]
        # deaths at step t come from d (=d_{t-1}) states w in strip ((t-1)rho, t rho]
        # i.e. w >= mw[t-1] (alive) and w < mm (will fail new boundary on stay)
        mprev=mw[t-1] if t-1>=1 else 0
        # strip: w in [mprev, mm) intersect w>=(t-1)rho auto since w>=mprev> (t-1)rho? 
        # mw[t-1]=min w>(t-1)rho so w>=mprev => w>(t-1)rho. and w<mm => w<=t rho approx.
        M=0.0; O=0.0
        thr_lo=(t-1)*RHO; thr_hi=t*RHO
        for w in range(mprev, mm):
            cw=d[w]
            if cw==0.0: continue
            # down/stay move keeps j=w -> S_t = w - t*rho ; dies iff w < mm (w<=t rho)
            # overshoot -S_t = t*rho - w  (>=0 since w<=t rho; but w could be > t rho? w<mm<=ceil(t rho))
            ov=thr_hi - w
            if ov<0: ov=0.0
            M+=cw; O+=cw*ov
        Pt[t]=(1.0-RHO)*M
        Ot[t]=(1.0-RHO)*O
        # now do the DP step (only surviving transitions)
        for w in range(0,t+2): nd[w]=0.0
        for w in range(mprev,t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            if w+1>=mm and w+1<=t+1: nd[w+1]+=cw*RHO
        d,nd=nd,d
    return Pt,Ot

if __name__=='__main__':
    nmax=40000; t0=time.time()
    Pt,Ot=run(nmax)
    print('done %.1fs'%(time.time()-t0))
    np.savez('slc_fp.npz',Pt=Pt,Ot=Ot)
    # theta0 = k^{3/2} P(tau=k); theta1 = k^{3/2} E[-S_tau;tau=k]
    for k in [5000,10000,20000,30000,40000]:
        print('k=%6d  k^1.5 P(tau=k)=%.5f  k^1.5 E[-S_tau]=%.5f  ratio=%.4f'%(
            k, k**1.5*Pt[k], k**1.5*Ot[k], Ot[k]/Pt[k] if Pt[k]>0 else 0))
