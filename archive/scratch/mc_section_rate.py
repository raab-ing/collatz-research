"""mc_section_rate.py — measure |S_v - section(phi_v)| for truncated cocycle.

Run cocycle, store S_v checkpoints + phi_v.  Estimate section by phase-binning
over late window.  Measure approach rate of mu_v and full S_v.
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
    # suffix sums into J[1..K], J[0]=1+mu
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
    return Sn, mu, Z

@njit(cache=True)
def run(K, m, stride, out_S, out_phi, out_mu):
    g = garr(m)
    S = np.empty(K+1); S[0]=1.0
    for t in range(1,K+1): S[t]=math.exp(-0.4*t)
    J = np.empty(K+2)
    n = 0
    for v in range(m):
        gv = g[v]
        S, mu, Z = stepS(S, gv, K, J)
        if (v+1) % stride == 0:
            for t in range(K+1):
                out_S[n, t] = S[t]
            out_phi[n] = (ALPHA*v) % 1.0
            out_mu[n] = mu
            n += 1
    return n

if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv)>1 else 60
    m = int(sys.argv[2]) if len(sys.argv)>2 else 300000
    stride = 50
    nmax = m//stride + 2
    out_S = np.zeros((nmax, K+1))
    out_phi = np.zeros(nmax)
    out_mu = np.zeros(nmax)
    n = run(K, m, stride, out_S, out_phi, out_mu)
    out_S = out_S[:n]; out_phi = out_phi[:n]; out_mu = out_mu[:n]
    vs = (np.arange(n)+1)*stride
    np.savez(f"mc_sec_K{K}.npz", S=out_S, phi=out_phi, mu=out_mu, vs=vs, K=K)
    # phase-bin section estimate over late window
    NB = 1500
    late = vs >= m*0.6
    bidx = np.minimum((out_phi[late]*NB).astype(int), NB-1)
    Ssum = np.zeros((NB, K+1)); cnt = np.zeros(NB)
    musum = np.zeros(NB)
    for i,b in enumerate(bidx):
        Ssum[b] += out_S[late][i]; musum[b] += out_mu[late][i]; cnt[b]+=1
    good = cnt>0
    Ssec = np.zeros((NB,K+1)); Msec=np.zeros(NB)
    for b in range(NB):
        if good[b]:
            Ssec[b]=Ssum[b]/cnt[b]; Msec[b]=musum[b]/cnt[b]
        else:
            d=np.abs(np.where(good)[0]-b); nb=np.where(good)[0][d.argmin()]
            Ssec[b]=Ssec[nb]; Msec[b]=Msec[nb]
    # deviation |mu_v - M(phi_v)| for all checkpoints
    bidx_all = np.minimum((out_phi*NB).astype(int), NB-1)
    err = np.abs(out_mu - Msec[bidx_all])
    Serr = np.abs(out_S - Ssec[bidx_all]).max(axis=1)
    print(f"K={K} m={m}: |mu-M| med in windows:")
    for lo in range(5000, m, 50000):
        s = (vs>=lo)&(vs<lo+50000)
        if s.sum()>0:
            print(f"  v {lo}-{lo+50000}: med|mu-M|={np.median(err[s]):.3e} med|S-sec|={np.median(Serr[s]):.3e}")
    # log-log slope on median in windows
    meds=[];vc=[]
    for lo in range(10000, m, 10000):
        s=(vs>=lo)&(vs<lo+10000)
        if s.sum()>0 and np.median(err[s])>0:
            meds.append(np.median(err[s])); vc.append(lo+5000)
    if len(meds)>3:
        meds=np.array(meds);vc=np.array(vc)
        A=np.polyfit(np.log(vc),np.log(meds),1)
        print(f"  log-log slope of med|mu-M|: {A[0]:.3f}")
        # exponential fit
        Ae=np.polyfit(vc,np.log(meds),1)
        print(f"  exp slope of med|mu-M|: {Ae[0]:.3e}")
