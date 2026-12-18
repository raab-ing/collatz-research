"""operator_W1.py — measure W1(P_v, nu_hat_{phi_v}) convergence rate.

nu_hat_phi = phase-binned average of P_v over the run (P_v ~ nu_{phi_v}+err).
W1 for integer dists = sum_t |S_P(t)-S_nu(t)|  (survival-function L1).
Store P_v every `stride` steps, bin by phi_v={alpha(v-1)}.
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
    # S(t)=P(sigma>=t)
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
    m = 60000
    H = int(4*math.sqrt(m*math.log(m)) + 150)
    stride = 200
    g = gword(m)
    P = np.zeros(H+1); P[0]=1.0
    snaps=[]; phis=[]; vs=[]
    NB=120
    for v in range(1,m):
        gv=int(g[v-1]); P=step(P,gv,H)
        if v>=20000 and (v%stride==0):
            snaps.append(P.copy()); phis.append((ALPHA*(v-1.0))%1.0); vs.append(v)
    snaps=np.array(snaps); phis=np.array(phis); vs=np.array(vs)
    print("snapshots:",len(snaps),"H:",H)
    # survival functions
    def surv(P):
        S=np.zeros(H+2);acc=0.0
        for t in range(H+1,-1,-1):
            if t<=H:acc+=P[t]
            S[t]=acc
        return S
    Ss=np.array([surv(p) for p in snaps])  # (nsnap,H+2)
    bidx=np.minimum((phis*NB).astype(int),NB-1)
    nu=np.zeros((NB,H+2)); cnt=np.zeros(NB)
    for i,b in enumerate(bidx):
        nu[b]+=Ss[i];cnt[b]+=1
    for b in range(NB):
        if cnt[b]>0: nu[b]/=cnt[b]
    # fill empty bins by nearest
    good=cnt>0
    for b in range(NB):
        if not good[b]:
            # nearest good
            d=np.abs(np.where(good)[0]-b); nb=np.where(good)[0][d.argmin()];nu[b]=nu[nb]
    # W1(P_v, nu_{phi_v}) = sum_t |S_v(t)-nu_bin(t)|
    W1=np.zeros(len(vs)); W1sup=np.zeros(len(vs)); dmu=np.zeros(len(vs))
    for i in range(len(vs)):
        d=np.abs(Ss[i]-nu[bidx[i]])
        W1[i]=d.sum(); W1sup[i]=d.max()
        dmu[i]=abs(Ss[i,1:].sum()-nu[bidx[i],1:].sum())
    # report decay vs v (second half only to avoid transient)
    print(" v       W1          W1sup      |dmu|")
    for i in range(0,len(vs),8):
        print(f"{vs[i]:7d} {W1[i]:.3e} {W1sup[i]:.3e} {dmu[i]:.3e}")
    vv=vs[vs>40000]; ww=W1[vs>40000]
    A=np.polyfit(np.log(vv),np.log(ww),1)
    print("log-log slope W1 vs v (v>40000):",A[0])
    np.save("op_W1.npy",np.vstack([vs,W1,W1sup,dmu]))
