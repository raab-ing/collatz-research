"""Numba-JIT survival DP: P_x(tau>n) for a grid of x, large n, PARALLEL over x.

P_x(tau>n)=P(j_t > t*rho - x for all t<=n), j_t~Bin(t,rho).
boundary b_t(x)=floor(t*rho-x)+1. Two-buffer rolling DP, frontier zeroed.
"""
import numpy as np, math, time
from numba import njit, prange

ALPHA=math.log2(3.0); RHO=1.0/ALPHA

@njit(cache=True)
def surv_x_run(x, N, checkpoints):
    d0=np.zeros(N+2); d1=np.zeros(N+2)
    d0[0]=1.0
    out=np.zeros(len(checkpoints)); ci=0
    omr=1.0-RHO
    for t in range(1,N+1):
        b=int(math.floor(t*RHO-x))+1
        d1[0]=omr*d0[0] if 0>=b else 0.0
        for u in range(1,t+1):
            vv=omr*d0[u]+RHO*d0[u-1]
            d1[u]=vv if u>=b else 0.0
        if t+1<N+2: d1[t+1]=0.0
        d0,d1=d1,d0
        if ci<len(checkpoints) and t==checkpoints[ci]:
            s=0.0
            for u in range(0,t+1): s+=d0[u]
            out[ci]=s; ci+=1
    return out

@njit(parallel=True, cache=True)
def surv_all(XS, N, checkpoints):
    res=np.zeros((len(XS),len(checkpoints)))
    for i in prange(len(XS)):
        res[i]=surv_x_run(XS[i],N,checkpoints)
    return res

if __name__=='__main__':
    import sys
    N=int(sys.argv[1]) if len(sys.argv)>1 else 150000
    checkpoints=np.array([5000,10000,20000,40000,80000,120000,150000])
    checkpoints=checkpoints[checkpoints<=N]
    XS=np.array([0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.25,1.5,1.75,2.0,2.5,3.0,3.5,4.0,5.0,6.0,8.0,10.0,12.0])
    t0=time.time()
    surv_x_run(1.0,200,checkpoints[:1]); surv_all(XS[:2],200,checkpoints[:1])
    print('compiled',round(time.time()-t0,1),'s',flush=True)
    res=surv_all(XS,N,checkpoints)
    print('done',round(time.time()-t0,1),'s',flush=True)
    np.savez('data/surv_numba.npz',x=XS,checkpoints=checkpoints,P=res)
    print('saved data/surv_numba.npz')
