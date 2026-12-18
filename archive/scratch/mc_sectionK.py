"""mc_sectionK.py — measure how the quasi-stationary SECTION depends on K.

For each K: run cocycle m steps, phase-bin mu_v (and S_v) over late window
-> M_K(phi) on NB bins.  Compare M_K across K -> extract |M_K - M_inf| ~ e^{-aK}.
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
    return Sn, mu

@njit(cache=True)
def run(K, m, stride, burn):
    g = garr(m)
    S = np.empty(K+1); S[0]=1.0
    for t in range(1,K+1): S[t]=math.exp(-0.4*t)
    J = np.empty(K+2)
    nmax = (m-burn)//stride + 2
    phis = np.empty(nmax); mus=np.empty(nmax); Ss=np.zeros((nmax,K+1))
    n=0
    for v in range(m):
        gv=g[v]
        S,mu = stepS(S,gv,K,J)
        if v>=burn and (v-burn)%stride==0:
            phis[n]=(ALPHA*v)%1.0; mus[n]=mu
            for t in range(K+1): Ss[n,t]=S[t]
            n+=1
    return phis[:n], mus[:n], Ss[:n]

def section(phis, vals, NB):
    bidx = np.minimum((phis*NB).astype(int), NB-1)
    ssum=np.zeros(NB); cnt=np.zeros(NB)
    for i,b in enumerate(bidx):
        ssum[b]+=vals[i]; cnt[b]+=1
    out=np.zeros(NB); good=cnt>0
    for b in range(NB):
        if good[b]: out[b]=ssum[b]/cnt[b]
        else:
            d=np.abs(np.where(good)[0]-b); nb=np.where(good)[0][d.argmin()]; out[b]=out[nb]
    return out, good

if __name__=='__main__':
    m = int(sys.argv[1]) if len(sys.argv)>1 else 200000
    burn = int(sys.argv[2]) if len(sys.argv)>2 else 80000
    stride = int(sys.argv[3]) if len(sys.argv)>3 else 20
    Ks = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [40,80,160,320]
    NB = 1200
    secs = {}
    for K in Ks:
        phis,mus,Ss = run(K,m,stride,burn)
        Msec,good = section(phis,mus,NB)
        secs[K]=(Msec,good)
        print(f"K={K}: M range [{Msec[good].min():.4f},{Msec[good].max():.4f}] mean={Msec[good].mean():.4f} n={len(mus)}")
        np.savez(f"mc_secK_{K}.npz", M=Msec, good=good, K=K)
    # compare consecutive K on common good bins
    Ks_sorted = sorted(secs)
    for i in range(1,len(Ks_sorted)):
        K0,K1 = Ks_sorted[i-1], Ks_sorted[i]
        M0,g0 = secs[K0]; M1,g1 = secs[K1]
        both = g0 & g1
        d = np.abs(M0[both]-M1[both])
        print(f"|M_{K0}-M_{K1}|: max={d.max():.3e} mean={d.mean():.3e} (bins={both.sum()})")
    # compare largest K to others -> estimate convergence in K
    Kl = Ks_sorted[-1]; Ml,gl = secs[Kl]
    for K in Ks_sorted[:-1]:
        M0,g0=secs[K]; both=gl&g0
        d=np.abs(M0[both]-Ml[both])
        print(f"|M_{K}-M_{Kl}|: max={d.max():.3e} mean={d.mean():.3e}")
