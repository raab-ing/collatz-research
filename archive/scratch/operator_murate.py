"""operator_murate.py — carefully re-measure |mu_v - M(phi_v)| rate.

Also test |G_v(x)-G_{phi_v}(x)| convergence on |x|=rho<0.768 for rho=0.5,0.7,
to check whether pgf convergence is exponential or polynomial.
"""
import math, numpy as np
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)
def gword(m):
    v = np.arange(1, m+1, dtype=np.float64)
    phi = (ALPHA*(v-1.0)) % 1.0
    return (phi >= 2.0-ALPHA).astype(np.int64) + 1

@njit(cache=True)
def step(P, gv, H):
    S = np.zeros(H+2); acc=0.0
    for t in range(H+1,-1,-1):
        if t<=H: acc+=P[t]
        S[t]=acc
    mu=0.0
    for t in range(1,H+1): mu+=S[t]
    Z=gv+mu
    Pn=np.zeros(H+1)
    for n in range(H+1):
        u=n-gv+1
        if u<=0: val=1.0
        elif u>H+1: val=0.0
        else: val=S[u]
        Pn[n]=val/Z
    return Pn

if __name__=='__main__':
    m = 120000
    H = int(4*math.sqrt(m*math.log(m)) + 200)
    stride=250
    g = gword(m)
    P = np.zeros(H+1); P[0]=1.0
    mus=[]; phis=[]; vs=[]; Gs={0.5:[],0.7:[]}
    ngrid=np.arange(H+1)
    for v in range(1,m):
        gv=int(g[v-1]); P=step(P,gv,H)
        if v>=20000 and (v%stride==0):
            mu=float((ngrid*P).sum())
            mus.append(mu); phis.append((ALPHA*(v-1.0))%1.0); vs.append(v)
            for x in Gs: Gs[x].append(float((P*(x**ngrid)).sum()))
    mus=np.array(mus);phis=np.array(phis);vs=np.array(vs)
    # estimate M(phi) by fine phase-binning mu_v (v>=60000 to reduce transient)
    sel=vs>=60000
    NB=400
    bidx=np.minimum((phis[sel]*NB).astype(int),NB-1)
    Mbin=np.zeros(NB);cnt=np.zeros(NB)
    for i,b in enumerate(bidx):
        Mbin[b]+=mus[sel][i];cnt[b]+=1
    for b in range(NB):
        if cnt[b]>0:Mbin[b]/=cnt[b]
    good=cnt>0
    for b in range(NB):
        if not good[b]:
            d=np.abs(np.where(good)[0]-b);nb=np.where(good)[0][d.argmin()];Mbin[b]=Mbin[nb]
    # |mu_v - M(phi_v)| for all snapshots
    err=np.abs(mus-Mbin[np.minimum((phis*NB).astype(int),NB-1)])
    print("M(phi) range:",Mbin[good].min(),Mbin[good].max())
    # decay of median err in v-windows
    print(" v-range      median|mu-M|   max|mu-M|")
    for lo in range(20000,120000,10000):
        s=(vs>=lo)&(vs<lo+10000)
        if s.sum()>0:
            print(f"{lo:6d}-{lo+10000:6d}  {np.median(err[s]):.3e}   {err[s].max():.3e}")
    # log-log slope on median in windows
    meds=[];vc=[]
    for lo in range(30000,120000,5000):
        s=(vs>=lo)&(vs<lo+5000)
        if s.sum()>0:
            meds.append(np.median(err[s]));vc.append(lo+2500)
    meds=np.array(meds);vc=np.array(vc)
    A=np.polyfit(np.log(vc),np.log(meds),1)
    print("log-log slope (windows):",A[0])
    # test G convergence: |G_v(x)-G_{v'}(x)| for phase-matched pairs is hard;
    # instead measure fluctuation of G_v(x) around its phase-bin mean -> proxy for convergence
    for x in [0.5,0.7]:
        Garr=np.array(Gs[x])
        # bin by phase, compute std within bin / mean deviation
        bidx2=np.minimum((phis*NB).astype(int),NB-1)
        dev=np.zeros(len(vs))
        for i,b in enumerate(bidx2):
            # deviation from bin mean
            pass
        # simpler: |G_v - G_{v+stride}| autocorr not meaningful; report range of G
        print(f"x={x}: G_v range [{Garr.min():.4f},{Garr.max():.4f}] std={Garr.std():.4f}")
    np.save("op_mu_vs.npy",np.vstack([vs,mus,phis,err]))
