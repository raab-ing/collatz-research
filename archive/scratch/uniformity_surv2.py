"""Survival P_x^sigma(tau>n) at n ~ k (the certificate regime) for sigma_k vs rho.
Measures the genuine slope-uniformity rate of the UNCONDITIONED survival —
the real content behind Route A's fluctuation theory. (Bridge survival is
sigma-free; see uniformity_probe.py.)
"""
import numpy as np, math, csv
from numba import njit, prange
rho = 1.0/math.log2(3.0); ALPHA=math.log2(3.0)

@njit(cache=True)
def surv(sigma, x, N):
    """P_x(tau>N): j~Bin(t,sigma), survive iff j_t - t*sigma > -x."""
    dist=np.zeros(N+2); dist[0]=1.0
    for t in range(1,N+1):
        nd=np.zeros(N+2)
        nd[0]=(1.0-sigma)*dist[0]
        for j in range(1,t+1):
            nd[j]=(1.0-sigma)*dist[j]+sigma*dist[j-1]
        b=int(math.floor(t*sigma-x))+1
        if b>0:
            for j in range(0,min(b,N+2)): nd[j]=0.0
        dist=nd
    return dist.sum()

@njit(parallel=True,cache=True)
def sweep(sigmas,xs,Ns):
    # Ns[i] survival horizon for sigmas[i] (n ~ k_i)
    out=np.empty((len(sigmas),len(xs)))
    for i in prange(len(sigmas)):
        for j in range(len(xs)):
            out[i,j]=surv(sigmas[i],xs[j],Ns[i])*math.sqrt(Ns[i])
    return out

records=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),(1539,971),(2593,1636),(3647,2301),(4701,2966),(5755,3631)]
if __name__=='__main__':
    xs=np.array([0.5,1.0,2.0])
    ks=np.array([k for k,d in records])
    sig_k=np.array([d/k for k,d in records])
    # n = k for each record (its own horizon); rho gets max horizon too
    Ns=ks.copy()
    sigmas=np.concatenate([sig_k,[rho]])
    Nsall=np.concatenate([Ns,[Ns.max()]])
    res=sweep(sigmas,xs,Nsall)
    # rho base evaluated at each k's horizon: need separate sweep at Ns=ks for rho
    rho_at_k=np.empty((len(records),len(xs)))
    for i,k in enumerate(ks):
        for j,x in enumerate(xs):
            rho_at_k[i,j]=surv(rho,x,int(k))*math.sqrt(k)
    print('k      |ds|        dP_x0.5    dP_x1     dP_x2    dP*sqrt(k)(x1) dP*k^0.5  dP*k')
    for i,(k,d) in enumerate(records):
        ds=abs(sig_k[i]-rho)
        diffs=np.abs(res[i]-rho_at_k[i])
        print(f'{k:>6} {ds:>9.2e} {diffs[0]:.3e} {diffs[1]:.3e} {diffs[2]:.3e}   {diffs[1]*math.sqrt(k):.3e}      {diffs[1]*k**0.5:.3e} {diffs[1]*k:.3e}')
