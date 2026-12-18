"""Larger killed pinned DP to m=100000 for SL-C beta extraction (dense checkpoints)."""
import numpy as np, math, os, time
from numba import njit
RHO=math.log(2)/math.log(3)
SCR=os.path.dirname(os.path.abspath(__file__))
@njit(cache=True)
def minw_arr(nmax):
    mw=np.zeros(nmax+1,np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw
@njit(cache=True)
def dp_rows(nmax, checkpoints):
    mw=minw_arr(nmax); W=nmax+2
    d=np.zeros(W); d[0]=1.0; nd=np.zeros(W)
    nc=len(checkpoints); out=np.zeros((nc,W)); ci=0
    for t in range(1,nmax+1):
        mm=mw[t]
        for w in range(0,t+2): nd[w]=0.0
        lo=mw[t-1] if t-1>=1 else 0
        for w in range(lo,t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            if w+1>=mm and w+1<=t+1: nd[w+1]+=cw*RHO
        d,nd=nd,d
        if ci<nc and t==checkpoints[ci]:
            out[ci]=d.copy(); ci+=1
    return out
if __name__=='__main__':
    nmax=100000
    chk=list(range(20000,nmax+1,2000))+[nmax]
    chk=sorted(set(c for c in chk if c<=nmax))
    t0=time.time()
    rows=dp_rows(nmax,np.array(chk,np.int64))
    print('DP %.1fs %d checkpoints'%(time.time()-t0,len(chk)))
    np.savez(os.path.join(SCR,'slc_rows_100k.npz'),ts=np.array(chk),rows=rows)
