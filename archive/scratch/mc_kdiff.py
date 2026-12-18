"""mc_kdiff.py — do K=60 and K=200 truncated orbits differ on t<=60?
Run both with same init/word; compare S(t) for t<=55 and the difference profile.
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
def stepS(S, gv, K, J):
    acc = 0.0
    for u in range(K, 0, -1):
        acc += S[u]
        J[u] = acc
    mu = acc
    J[0] = 1.0 + mu
    Z = gv + mu
    Sn = np.empty(K+1)
    Sn[0] = 1.0
    for t in range(1, K+1):
        a = t - gv + 1
        if a <= 0:
            Sn[t] = J[0] / Z
        elif a > K:
            Sn[t] = 0.0
        else:
            Sn[t] = J[a] / Z
    return Sn

if __name__=='__main__':
    m=20000
    g=garr(m)
    # init: delta_0-like -> but give a generic survival to avoid trivial
    for K in (60, 200):
        pass
    SA=np.zeros(201);SA[0]=1.0
    SB=np.zeros(201);SB[0]=1.0;SB[1]=0.8;SB[2]=0.6;SB[3]=0.4;SB[4]=0.2
    JA=np.empty(202);JB=np.empty(202)
    # run K=200 pair (full), and also K=60 pair separately
    # First: K=200 pair
    chk=[1000,5000,10000,20000]
    ci=0
    print("K=200 pair:")
    for v in range(m):
        gv=g[v]
        SA=stepS(SA,gv,200,JA); SB=stepS(SB,gv,200,JB)
        if ci<len(chk) and (v+1)==chk[ci]:
            # difference profile
            diffs=[abs(SA[t]-SB[t]) for t in range(1,201)]
            tm=int(np.argmax(diffs)); td=max(diffs)
            dW1=sum(diffs)
            # bulk vs tail split
            bulk=sum(diffs[:55]); tail=sum(diffs[55:])
            print(f"  v={chk[ci]}: dW1={dW1:.3e} bulk(t<=55)={bulk:.3e} tail={tail:.3e} max@{tm}={td:.2e}")
            # print S profile of SA at selected t
            ci+=1
    # Now K=60 pair
    SA=np.zeros(61);SA[0]=1.0
    SB=np.zeros(61);SB[0]=1.0;SB[1]=0.8;SB[2]=0.6;SB[3]=0.4;SB[4]=0.2
    JA=np.empty(62);JB=np.empty(62)
    ci=0
    print("K=60 pair:")
    for v in range(m):
        gv=g[v]
        SA=stepS(SA,gv,60,JA); SB=stepS(SB,gv,60,JB)
        if ci<len(chk) and (v+1)==chk[ci]:
            diffs=[abs(SA[t]-SB[t]) for t in range(1,61)]
            tm=int(np.argmax(diffs)); td=max(diffs)
            dW1=sum(diffs)
            print(f"  v={chk[ci]}: dW1={dW1:.3e} max@{tm}={td:.2e}")
            ci+=1
    # compare single orbits K=60 vs K=200 (same init A=delta0->use uniform init)
    # init uniform
    S60=np.zeros(61);S60[0]=1.0;S60[1]=0.8;S60[2]=0.6;S60[3]=0.4;S60[4]=0.2
    S200=np.zeros(201);S200[0]=1.0;S200[1]=0.8;S200[2]=0.6;S200[3]=0.4;S200[4]=0.2
    J60=np.empty(62);J200=np.empty(202)
    for v in range(10000):
        gv=g[v]
        S60=stepS(S60,gv,60,J60)
        S200=stepS(S200,gv,200,J200)
    # compare on t<=55
    dmax=max(abs(S60[t]-S200[t]) for t in range(1,56))
    print(f"single orbit K=60 vs K=200 at v=10000: max diff on t<=55 = {dmax:.3e}")
    print("  S60[1:8] =", S60[1:8])
    print("  S200[1:8]=", S200[1:8])
    print("  mu60 =", S60[1:].sum(), " mu200 =", S200[1:200].sum())
