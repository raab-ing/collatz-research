"""Numba fast p_k = P(Bin(k,rho) > k*rho) for k up to K."""
import math, numpy as np, time
from numba import njit

ALPHA=math.log2(3.0); rho=1.0/ALPHA

@njit(cache=True)
def binom_dp_p_numba(K):
    p=np.empty(K+1)
    dist=np.zeros(K+1)
    dist[0]=1.0
    for t in range(1,K+1):
        # nd[j] = rho*dist[j-1] + (1-rho)*dist[j], j=0..t
        # do in place carefully: iterate j from t down? need old dist.
        # use separate nd array
        nd=np.zeros(t+1)
        nd[0]=(1-rho)*dist[0]
        for j in range(1,t):
            nd[j]=rho*dist[j-1]+(1-rho)*dist[j]
        nd[t]=rho*dist[t-1]
        m=int(math.floor(t*rho))+1
        s=0.0
        for j in range(m,t+1):
            s+=nd[j]
        p[t]=s
        dist[:t+1]=nd
    return p

if __name__=='__main__':
    import sys
    K=int(sys.argv[1]) if len(sys.argv)>1 else 300000
    out=sys.argv[2] if len(sys.argv)>2 else 'scratch/pk_data_ext.npz'
    t0=time.time()
    # warmup small
    _=binom_dp_p_numba(10)
    p=binom_dp_p_numba(K)
    print(f'K={K} done {time.time()-t0:.1f}s')
    np.savez(out,p=p,rho=np.array([rho]))
    # sanity vs existing pk_data for k<=100000
    d=np.load('scratch/pk_data.npz'); p0=d['p']
    err=np.max(np.abs(p[1:100001]-p0[1:100001]))
    print('max diff vs pk_data k<=1e5:',err)
