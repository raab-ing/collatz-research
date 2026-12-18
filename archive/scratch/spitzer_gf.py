"""Spitzer GF investigation for the two-valued walk.

Walk: S_t = j_t - t*rho, j_t ~ Bin(t,rho), rho = 1/log2(3).
Increments X = +(1-rho) w.p. rho, -rho w.p. (1-rho). Zero mean.
S_k > 0  <=>  j_k > k*rho  <=>  j_k >= m_k, m_k = floor(k*rho)+1 (k*rho never integer).

p_k := P(S_k > 0).  Spitzer candidate:
    Q(z) = sum_{n>=0} q_n z^n = exp( sum_{k>=1} z^k p_k / k ),   q_n = P_0(tau>n).

This script:
  (a) computes p_k EXACTLY for k=1..K via the free binomial DP (no killing),
      saving a_k = p_k - 1/2 to scratch/pk_data.npz;
  (b) verifies the Spitzer identity numerically: killed DP gives q_n for n<=N,
      series recurrence gives [z^n] exp(sum p_k z^k/k); compare;
  (c) computes h_0 = sum (p_k-1/2)/k partial sums + Berry-Esseen tail bound.
"""
import math, numpy as np, sys, time

ALPHA=math.log2(3.0); rho=1.0/ALPHA
sig2=rho*(1-rho); sig=math.sqrt(sig2)

def binom_dp_p(K):
    """Return array p[1..K] = P(Bin(k,rho) > k*rho) via free DP."""
    p=np.empty(K+1)
    dist=np.array([1.0])
    for t in range(1,K+1):
        nd=np.empty(t+1)
        nd[0]=(1-rho)*dist[0]
        nd[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
        nd[t]=rho*dist[t-1]
        dist=nd
        m=int(math.floor(t*rho))+1
        p[t]=dist[m:].sum() if m<=t else 0.0
    return p

def killed_q(N):
    """q_n = P_0(tau>n) for n=0..N via killed DP (x=0 boundary)."""
    q=np.empty(N+1); q[0]=1.0
    dist=np.array([1.0])
    for t in range(1,N+1):
        nd=np.empty(t+1)
        nd[0]=(1-rho)*dist[0]
        nd[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
        nd[t]=rho*dist[t-1]
        b=int(math.floor(t*rho))+1   # x=0: kill j_t <= floor(t*rho)
        if b>0: nd[:b]=0.0
        dist=nd
        q[t]=dist.sum()
    return q

def series_coeffs(p, N):
    """[z^n] exp( sum_{k>=1} p_k z^k/k ) for n=0..N via exp-series recurrence."""
    e=np.array([0.0]+[p[k]/k for k in range(1,N+1)])
    q=np.empty(N+1); q[0]=1.0
    # q_n = (1/n) sum_{k=1}^n k e_k q_{n-k}
    for n in range(1,N+1):
        s=0.0
        for k in range(1,n+1):
            s+=k*e[k]*q[n-k]
        q[n]=s/n
    return q

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    if mode in ('pk','all'):
        K=int(sys.argv[2]) if len(sys.argv)>2 else 100000
        t0=time.time()
        p=binom_dp_p(K)
        np.savez('scratch/pk_data.npz', p=p, rho=rho)
        a=p-0.5
        h=np.cumsum(a[1:]/np.arange(1,K+1))
        print(f'p_k computed K={K} in {time.time()-t0:.0f}s')
        print('h_0 partial sums:', [(k,round(h[k-1],8)) for k in (10,100,1000,10000,K)])
        # Berry-Esseen constant for our walk
        EX3=rho*(1-rho)**3+(1-rho)*rho**3
        beta3=EX3/sig**3
        print(f'sigma={sig:.6f} E|X|^3={EX3:.6f} beta3={beta3:.6f}')
        print(f'|a_k| <= C_BE*beta3/sqrt(k); C_BE=0.56 -> {0.56*beta3:.4f}/sqrt(k)')
        # check a_k sqrt(k) vs -(delta-1/2)/(sig*sqrt(2pi)), delta=m_k-k*rho
        ks=np.array([100,500,1000,5000,20000,99999])
        print('k, a_k*sqrt(k), -(d-0.5)/(sig sqrt(2pi)) pred, d=frac:')
        for k in ks:
            m=math.floor(k*rho)+1; d=m-k*rho
            pred=-(d-0.5)/(sig*math.sqrt(2*math.pi))
            print(f'  {k}: {a[k]*math.sqrt(k):+.6f}  pred {pred:+.6f}  d={d:.4f} {{k rho}}={k*rho%1:.4f}')
    if mode in ('verify','all'):
        N=int(sys.argv[3]) if len(sys.argv)>3 else 3000
        t0=time.time()
        q=killed_q(N)
        print(f'q_n DP done N={N} in {time.time()-t0:.0f}s')
        # load p up to N (compute fresh small if needed)
        p=np.empty(N+1); p[0]=0.5
        dist=np.array([1.0])
        for t in range(1,N+1):
            nd=np.empty(t+1)
            nd[0]=(1-rho)*dist[0]
            nd[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
            nd[t]=rho*dist[t-1]
            dist=nd
            m=int(math.floor(t*rho))+1
            p[t]=dist[m:].sum() if m<=t else 0.0
        qs=series_coeffs(p,N)
        err=np.max(np.abs(q-qs))
        rel=err/max(q[N],1e-300)
        print(f'Spitzer check: max|q_n - series| = {err:.3e}, q_N={q[N]:.3e}, rel={rel:.3e}')
        for n in (1,2,5,10,50,100,500,1000,N):
            print(f'  n={n}: q={q[n]:.10e} series={qs[n]:.10e} diff={q[n]-qs[n]:+.2e}')
        np.savez('scratch/spitzer_verify.npz', q=q, qs=qs, p=p)
