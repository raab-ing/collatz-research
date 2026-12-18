"""mc_rhoK.py — measure forgetting exponential rate rho(K) across K; find
exponential->polynomial transition.  Also measure section-convergence rate.
Uses delta0 vs uniform{0..4} inits (survival form).  Long runs for large K.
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

@njit(cache=True)
def run(K, m, stride):
    g = garr(m)
    SA = np.zeros(K+1); SA[0]=1.0
    SB = np.zeros(K+1); SB[0]=1.0; SB[1]=0.8; SB[2]=0.6; SB[3]=0.4; SB[4]=0.2
    J = np.empty(K+2)
    n = m//stride
    out = np.zeros((n,3))
    idx=0
    for v in range(m):
        gv=g[v]
        SA = stepS(SA, gv, K, J)
        SB = stepS(SB, gv, K, J)
        if (v+1)%stride==0:
            d1=0.0;mua=0.0;mub=0.0
            for t in range(1,K+1):
                d1+=abs(SA[t]-SB[t]); mua+=SA[t]; mub+=SB[t]
            out[idx,0]=(v+1); out[idx,1]=d1; out[idx,2]=abs(mua-mub); idx+=1
    return out[:idx]

if __name__=='__main__':
    m = int(sys.argv[1]) if len(sys.argv)>1 else 200000
    stride = int(sys.argv[2]) if len(sys.argv)>2 else 2000
    Ks = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [100,200,400,800]
    for K in Ks:
        out = run(K, m, stride)
        v=out[:,0]; d=out[:,1]
        good = d>0
        # exponential fit over windows where d in [1e-16, 1e-4]
        # print decay profile
        sel = (v>=2000)
        # estimate local exponential rate between consecutive checkpoints
        rates=[]
        for i in range(1,len(v)):
            if d[i]>0 and d[i-1]>0 and d[i]<d[i-1]:
                rates.append((v[i], math.log(d[i-1]/d[i])/(v[i]-v[i-1])))
        rates=np.array(rates) if rates else np.zeros((0,2))
        # median rate over last part
        if len(rates)>5:
            r_med = np.median(rates[len(rates)//2:,1])
            r_first = np.median(rates[:len(rates)//2,1])
        else:
            r_med=r_first=float('nan')
        # polynomial slope on log-log for d>0
        gg = good & (v>2000)
        pl = np.polyfit(np.log(v[gg]), np.log(d[gg]),1)[0] if gg.sum()>3 else float('nan')
        print(f"K={K}: dW1 end={d[-1]:.2e}  exp-rate(first)={r_first:.2e} exp-rate(late)={r_med:.2e}  poly-slope={pl:.2f}")
        # sample decay
        idxs = np.linspace(0,len(v)-1,8).astype(int)
        print("   "+" ".join(f"{int(v[i])}:{d[i]:.1e}" for i in idxs))
