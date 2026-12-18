"""mc_forget2.py — forgetting with operator_contract inits, sweep K.
Init A: delta_0  -> S=[1,0,0,...]
Init B: uniform{0..4} -> S(1..4)=0.8,0.6,0.4,0.2 ; S(5+)=0
Track dW1 = sum_t |S-S'| AND the t-profile of the difference (which coords carry it).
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
def run(K, m, chk):
    g = garr(m)
    SA = np.zeros(K+1); SA[0]=1.0
    SB = np.zeros(K+1); SB[0]=1.0
    SB[1]=0.8; SB[2]=0.6; SB[3]=0.4; SB[4]=0.2
    J = np.empty(K+2)
    out = np.zeros((len(chk), 4))  # dW1, dmu, dsup, t_argmax
    ci=0
    for v in range(m):
        gv=g[v]
        SA = stepS(SA, gv, K, J)
        SB = stepS(SB, gv, K, J)
        if ci<len(chk) and (v+1)==chk[ci]:
            d1=0.0; dmx=0.0; tm=0; mua=0.0;mub=0.0
            for t in range(1,K+1):
                dd=abs(SA[t]-SB[t]); d1+=dd
                if dd>dmx: dmx=dd; tm=t
                mua+=SA[t]; mub+=SB[t]
            out[ci,0]=d1; out[ci,1]=abs(mua-mub); out[ci,2]=dmx; out[ci,3]=tm
            ci+=1
            if ci>=len(chk): break
    return out

if __name__=='__main__':
    m = int(sys.argv[1]) if len(sys.argv)>1 else 100000
    chk = np.array(sorted(set(int(x) for x in np.geomspace(50, m-1, 40))))
    for K in (40, 60, 100, 200):
        out = run(K, m, chk)
        vv = chk
        print(f"=== K={K} ===")
        for i in range(0,len(vv),5):
            print(f"  v={vv[i]:6d} dW1={out[i,0]:.3e} dmu={out[i,1]:.3e} dsup={out[i,2]:.2e}@t={int(out[i,3])}")
        # log-log slope over latter half
        s = vv > m//4
        good = out[s,0]>0
        if good.sum()>3:
            A=np.polyfit(np.log(vv[s][good]), np.log(out[s,0][good]),1)
            print(f"  log-log slope dW1: {A[0]:.3f}")
