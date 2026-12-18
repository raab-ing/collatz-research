"""mc_tail.py — examine survival-function tail S_v(t) at large v: is it e^{-t}?
Compute full P_v (H large) at checkpoints, print log S(t) vs t, look for
slow/heavy component beyond t~60.
"""
import numpy as np, math, sys
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)
@njit(cache=True)
def garr(m):
    out = np.empty(m, dtype=np.int64)
    for v in range(m):
        phi = (ALPHA*v) % 1.0
        out[v] = 2 if phi >= 2.0-ALPHA else 1
    return out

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
    m = int(sys.argv[1]) if len(sys.argv)>1 else 100000
    H = int(4*math.sqrt(m*math.log(m)) + 200)
    g = garr(m)
    P = np.zeros(H+1); P[0]=1.0
    chk = {20000,50000,100000}
    for v in range(1,m+1):
        gv=int(g[v-1]); P=step(P,gv,H)
        if v in chk:
            # survival
            S=np.zeros(H+2);acc=0.0
            for t in range(H+1,-1,-1):
                if t<=H:acc+=P[t]
                S[t]=acc
            print(f"=== v={v} H={H} ===")
            # print log S(t) for t = 1..H in selected ranges
            for t0,t1,stepn in [(1,20,1),(20,60,4),(60,120,8),(120,200,16),(200,400,32),(400,800,64),(800,H,128)]:
                row=[]
                for t in range(t0,min(t1,H)+1,stepn):
                    row.append(f"{t}:{S[t]:.2e}")
                print("  "+" ".join(row))
            # local log-slope between successive sampled t
            print("  log-slope estimates (per unit t):")
            ts=[1,2,3,5,8,12,20,30,50,80,120,200,300,500,800,1200]
            prev=None
            for t in ts:
                if t<=H and S[t]>0 and prev is not None:
                    pt,pv=prev
                    slope=(math.log(S[t])-math.log(S[pt]))/(t-pt)
                    print(f"    t {pt}->{t}: slope {slope:.3f}  S={S[t]:.2e}")
                if t<=H and S[t]>0: prev=(t,S[t])
