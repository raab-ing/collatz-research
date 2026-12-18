"""Measure convergence rate of sigma-DEPENDENT quantities: survival P_x^sigma(tau>n)
and the unconditioned pinned killed prob, sigma_k (records) vs rho.

The killed-BRIDGE survival P(positive | w_L=w0) is sigma-free (proved).
Here we measure the objects that DO depend on sigma, to locate the real
uniformity content for Route A's fluctuation theory.
"""
import numpy as np, math, json
from numba import njit, prange

rho = 1.0/math.log2(3.0)
ALPHA = math.log2(3.0)

@njit(cache=True)
def surv_scaled(sigma, x, N):
    """P_x(tau>n)*sqrt(n): walk S_t = j_t - t*sigma - x? Use j~Bin(t,sigma),
    survive iff j_t > t*sigma - x  <=>  j_t - t*sigma > -x. Start j_0=0."""
    dist = np.zeros(N+2); dist[0]=1.0
    for t in range(1,N+1):
        nd = np.zeros(N+2)
        nd[0]=(1.0-sigma)*dist[0]
        for j in range(1,t+1):
            nd[j]=(1.0-sigma)*dist[j]+sigma*dist[j-1]
        b = int(math.floor(t*sigma - x))+1
        if b>0:
            for j in range(0,min(b,N+2)): nd[j]=0.0
        dist=nd
    return dist.sum()*math.sqrt(N)

@njit(parallel=True,cache=True)
def sweep(sigmas, xs, N):
    out=np.empty((len(sigmas),len(xs)))
    for i in prange(len(sigmas)):
        for j in range(len(xs)):
            out[i,j]=surv_scaled(sigmas[i],xs[j],N)
    return out

# record sigmas d/k for the first ~11 records + deeper ones
records=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306)]
# add deeper records from ext2 scan (length=k): parse csv
import csv
deep=[]
for r in csv.DictReader(open('data/cst-memory-family-scan-ext2.csv')):
    try:
        k=int(r['length']); 
        # need d: recover from prefix_weight? w0=d-2 -> d=w0+2; but w0 varies by s.
        # use prefix_length/prefix_weight columns: they are L and w0 for that row.
    except: pass
# simpler: regenerate records to weight 4000
rows=[];best=None
for weight in range(1,4000):
    length=math.ceil(weight*ALPHA)
    if length<=weight*ALPHA: length+=1
    eps=length-weight*ALPHA
    if best is None or eps<best:
        best=eps; rows.append((length,weight))
big=[r for r in rows if r[0]>485]
print('records>485:',big[:8])
allrec=records+big[:8]
sig_k=np.array([d/k for k,d in allrec])
ks=np.array([k for k,d in allrec])

if __name__=='__main__':
    N=30000
    xs=np.array([0.5,1.0,2.0,3.0])
    sigmas=np.concatenate([sig_k,[rho]])
    res=sweep(sigmas,xs,N)
    base=res[-1]  # rho
    print(f'N={N}  x={list(xs)}')
    print('k      sigma_k-rho      |dP|_x0.5   |dP|_x1    |dP|_x2    |dP|_x3    |dP|*k (x1)')
    for i in range(len(allrec)):
        k,d=allrec[i]
        ds=sig_k[i]-rho
        diffs=np.abs(res[i]-base)
        print(f'{k:>6} {ds:>+.3e}   {diffs[0]:.3e} {diffs[1]:.3e} {diffs[2]:.3e} {diffs[3]:.3e}   {diffs[1]*k:.3e}')
