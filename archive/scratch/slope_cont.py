import numpy as np, math, json
from numba import njit, prange
rho = 1.0/math.log2(3.0)

@njit(cache=True)
def surv_scaled(sigma, x, N):
    dist = np.zeros(N+2)
    dist[0]=1.0
    t=0
    # we track j=0..t ; allocate N+2
    for t in range(1,N+1):
        nd = np.zeros(N+2)
        # nd[j] = (1-sigma)*dist[j] + sigma*dist[j-1]
        # j ranges 0..t
        nd[0]=(1.0-sigma)*dist[0]
        for j in range(1,t+1):
            nd[j]=(1.0-sigma)*dist[j]+sigma*dist[j-1]
        # boundary kill: survive iff j > t*sigma - x  => j >= floor(t*sigma-x)+1
        b = int(math.floor(t*sigma - x))+1
        if b>0:
            for j in range(0,min(b,N+2)):
                nd[j]=0.0
        dist=nd
    return dist.sum()*math.sqrt(N)

@njit(parallel=True,cache=True)
def sweep(sigmas, xs, N):
    out=np.empty((len(sigmas),len(xs)))
    for i in prange(len(sigmas)):
        for j in range(len(xs)):
            out[i,j]=surv_scaled(sigmas[i],xs[j],N)
    return out

if __name__=='__main__':
    N=20000
    xs=np.array([0.5,1.0,2.0,3.0,5.0])
    dss=np.array([3e-2,1e-2,3e-3,1e-3,3e-4,1e-4])
    sigmas=np.concatenate([[rho], rho+dss, rho-dss])
    res=sweep(sigmas,xs,N)
    base=res[0]
    print('x   base(rho)')
    for j,x in enumerate(xs): print(f'{x}: {base[j]:.4f}')
    print('\nlog-log modulus: |P^sig-P^rho|*sqrt(N) vs |dsigma|')
    for i in range(1,len(sigmas)):
        ds=abs(sigmas[i]-rho)
        for j,x in enumerate(xs):
            d=abs(res[i,j]-base[j])
            print(f'  x={x} ds={ds:.1e} sgn={"+" if sigmas[i]>rho else "-"}: diff={d:.3e} diff/sqrt(ds)={d/math.sqrt(ds):.3f} diff/ds={d/ds:.3f}')
