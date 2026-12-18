"""operator_tail.py — where does the v^{-1.15} rate of mu_v live?

P_v[n] -> nu_phi[n] should be EXPONENTIAL for fixed n (Cauchy on |x|<0.768).
Measure |P_v[n] - nu_hat[n]| for n=0..30 and survival S_v(t) for t=0..30,
using phase-binned nu_hat as reference. Also dump P_v tail shape.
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
    m = 80000
    H = int(4*math.sqrt(m*math.log(m)) + 200)
    stride = 400
    g = gword(m)
    P = np.zeros(H+1); P[0]=1.0
    snaps=[]; phis=[]; vs=[]
    for v in range(1,m):
        gv=int(g[v-1]); P=step(P,gv,H)
        if v>=40000 and (v%stride==0):
            snaps.append(P.copy()); phis.append((ALPHA*(v-1.0))%1.0); vs.append(v)
    snaps=np.array(snaps); phis=np.array(phis); vs=np.array(vs)
    NB=200
    bidx=np.minimum((phis*NB).astype(int),NB-1)
    # reference: mean P_v over ALL snapshots (rough nu) and phase-binned
    nu_all = snaps.mean(axis=0)
    nu_bin = np.zeros((NB,H+1)); cnt=np.zeros(NB)
    for i,b in enumerate(bidx):
        nu_bin[b]+=snaps[i];cnt[b]+=1
    for b in range(NB):
        if cnt[b]>0: nu_bin[b]/=cnt[b]
    good=cnt>0
    for b in range(NB):
        if not good[b]:
            d=np.abs(np.where(good)[0]-b);nb=np.where(good)[0][d.argmin()];nu_bin[b]=nu_bin[nb]
    NMAX=40
    print("convergence |P_v[n]-nu_bin[n]| for n=0..%d (median over snaps v>50000)"%NMAX)
    # group snapshots by v-range
    for lo,hi in [(40000,55000),(55000,80000)]:
        sel=(vs>=lo)&(vs<hi)
        errs=[]
        for n in range(NMAX+1):
            e=np.abs(snaps[sel,n]-nu_bin[bidx[sel],n]).mean()
            errs.append(e)
        print(f"v in [{lo},{hi}):")
        print("  n:  "+" ".join(f"{n:8d}" for n in range(0,NMAX+1,4)))
        print("  err:"+" ".join(f"{errs[n]:8.1e}" for n in range(0,NMAX+1,4)))
    # tail shape of P_v: print P_v[n] for n=0..40 at last snapshot, and survival
    print("\nlast snapshot P_v[n], n=0..30:")
    print(np.array2string(snaps[-1,:31],precision=3,suppress_small=False,max_line_width=200))
    print("nu_all[n], n=0..30:")
    print(np.array2string(nu_all[:31],precision=3,max_line_width=200))
    # survival S_v(t) decay: log S vs t for a mid snapshot
    i=len(vs)//2
    S=np.zeros(H+2);acc=0
    for t in range(H+1,-1,-1):
        if t<=H:acc+=snaps[i,t]
        S[t]=acc
    print("\nS_v(t) for t=0..40 (v=%d):"%vs[i])
    print(np.array2string(S[:41],precision=4,max_line_width=200))
    # estimate tail rate: log S(t)/t slope for t=5..30
    tt=np.arange(5,31); sl=np.polyfit(tt,np.log(S[tt]),1)
    print("log S(t) slope t=5..30:",sl[0])
    np.save("op_tail_snaps.npy",snaps);np.save("op_tail_vs.npy",vs);np.save("op_tail_phis.npy",phis)
